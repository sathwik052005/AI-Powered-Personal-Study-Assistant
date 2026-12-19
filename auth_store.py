import hashlib
import hmac
import os
import re
import sqlite3
import string
from contextlib import closing
from pathlib import Path


DATABASE_PATH = Path(__file__).with_name("studyflow.db")
PASSWORD_ITERATIONS = 600_000
EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
PASSWORD_REQUIREMENTS_TEXT = (
    "8-128 characters, including an uppercase letter, a lowercase letter, "
    "a number, and a special character."
)


class DuplicateEmailError(ValueError):
    """Raised when an account already exists for an email address."""


def _initialize_database(database_path: Path) -> None:
    with closing(sqlite3.connect(database_path, timeout=10)) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()


def _normalize_email(email: str) -> str:
    return email.strip().casefold()


def _hash_password(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PASSWORD_ITERATIONS,
    )


def _password_requirement_failures(password: str) -> list[str]:
    checks = [
        (8 <= len(password) <= 128, "8-128 characters"),
        (any(character.isupper() for character in password), "an uppercase letter"),
        (any(character.islower() for character in password), "a lowercase letter"),
        (any(character.isdigit() for character in password), "a number"),
        (any(character in string.punctuation for character in password), "a special character"),
    ]
    return [requirement for passed, requirement in checks if not passed]


def register_user(
    name: str,
    email: str,
    password: str,
    database_path: Path = DATABASE_PATH,
) -> None:
    clean_name = name.strip()
    normalized_email = _normalize_email(email)

    if not clean_name:
        raise ValueError("Enter your name.")
    if len(clean_name) > 100:
        raise ValueError("Name must be 100 characters or fewer.")
    if len(normalized_email) > 254 or not EMAIL_PATTERN.fullmatch(normalized_email):
        raise ValueError("Enter a valid email address.")
    password_failures = _password_requirement_failures(password)
    if password_failures:
        raise ValueError(
            "Password must meet these requirements: "
            + ", ".join(password_failures)
            + "."
        )

    _initialize_database(database_path)
    salt = os.urandom(16)
    password_hash = _hash_password(password, salt)

    try:
        with closing(sqlite3.connect(database_path, timeout=10)) as connection:
            with connection:
                connection.execute("BEGIN IMMEDIATE")
                existing_user = connection.execute(
                    "SELECT 1 FROM users WHERE email = ?",
                    (normalized_email,),
                ).fetchone()
                if existing_user:
                    raise DuplicateEmailError(
                        "An account already exists for this email. Sign in instead."
                    )

                connection.execute(
                    """
                    INSERT INTO users (name, email, password_salt, password_hash)
                    VALUES (?, ?, ?, ?)
                    """,
                    (clean_name, normalized_email, salt, password_hash),
                )
    except sqlite3.IntegrityError as exc:
        raise DuplicateEmailError(
            "An account already exists for this email. Sign in instead."
        ) from exc


def authenticate_user(
    email: str,
    password: str,
    database_path: Path = DATABASE_PATH,
) -> str | None:
    normalized_email = _normalize_email(email)
    if (
        len(normalized_email) > 254
        or not EMAIL_PATTERN.fullmatch(normalized_email)
        or not 8 <= len(password) <= 128
    ):
        return None

    _initialize_database(database_path)
    with closing(sqlite3.connect(database_path, timeout=10)) as connection:
        user = connection.execute(
            "SELECT name, password_salt, password_hash FROM users WHERE email = ?",
            (normalized_email,),
        ).fetchone()

    if user is None:
        return None

    name, salt, stored_hash = user
    candidate_hash = _hash_password(password, salt)
    if not hmac.compare_digest(candidate_hash, stored_hash):
        return None
    return str(name)
