import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from uuid import uuid4

from auth_store import (
    DuplicateEmailError,
    authenticate_user,
    register_user,
)


class AuthStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "users.db"
        self.email = f"student-{uuid4().hex}@example.test"

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_registration_rejects_duplicate_email_case_insensitively(self) -> None:
        register_user("Student", self.email, "ValidPassword1!", self.database_path)

        with self.assertRaises(DuplicateEmailError):
            register_user(
                "Another student",
                self.email.upper(),
                "AnotherPassword2$",
                self.database_path,
            )

    def test_registration_requires_each_password_character_type(self) -> None:
        invalid_passwords = (
            "Short1!",
            "UPPERCASE1!",
            "lowercase1!",
            "NoDigits!!",
            "NoSymbols123",
        )
        for password in invalid_passwords:
            with self.subTest(password=password):
                with self.assertRaises(ValueError):
                    register_user("Student", self.email, password, self.database_path)

    def test_authentication_verifies_password_hash(self) -> None:
        password = "ValidPassword1!"
        register_user("Student", self.email, password, self.database_path)

        self.assertEqual(
            authenticate_user(self.email, password, self.database_path),
            "Student",
        )
        self.assertIsNone(
            authenticate_user(self.email, "IncorrectPassword2!", self.database_path)
        )

        with closing(sqlite3.connect(self.database_path)) as connection:
            stored_password = connection.execute(
                "SELECT password_hash FROM users WHERE email = ?",
                (self.email.casefold(),),
            ).fetchone()[0]
        self.assertNotEqual(stored_password, password.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
