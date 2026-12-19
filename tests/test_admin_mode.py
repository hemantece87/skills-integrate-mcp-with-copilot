import json
import tempfile
import unittest
from pathlib import Path

from fastapi import HTTPException

from src import app as app_module


class AdminModeTests(unittest.TestCase):
    def setUp(self):
        self.original_teachers_file = app_module.teachers_file
        self.original_activities = json.loads(
            json.dumps(app_module.activities)
        )
        app_module.auth_tokens.clear()

        self.temp_directory = tempfile.TemporaryDirectory()
        app_module.teachers_file = Path(
            self.temp_directory.name
        ) / "teachers.json"
        app_module.teachers_file.write_text(
            json.dumps([
                {"username": "teacher", "password": "strong-password"}
            ]),
            encoding="utf-8",
        )

    def tearDown(self):
        app_module.teachers_file = self.original_teachers_file
        app_module.activities.clear()
        app_module.activities.update(self.original_activities)
        app_module.auth_tokens.clear()
        self.temp_directory.cleanup()

    def login(self):
        result = app_module.login(
            app_module.TeacherLogin(
                username="teacher",
                password="strong-password",
            )
        )
        return result["token"]

    def test_login_rejects_invalid_credentials(self):
        with self.assertRaises(HTTPException) as context:
            app_module.login(
                app_module.TeacherLogin(
                    username="teacher",
                    password="wrong-password",
                )
            )
        self.assertEqual(context.exception.status_code, 401)

    def test_signup_requires_teacher_login(self):
        with self.assertRaises(HTTPException) as context:
            app_module.signup_for_activity(
                "Chess Club",
                "student@example.com",
                authorization=None,
            )
        self.assertEqual(context.exception.status_code, 401)

    def test_teacher_can_signup_and_unregister(self):
        token = self.login()
        authorization = f"Bearer {token}"

        app_module.signup_for_activity(
            "Chess Club",
            "student@example.com",
            authorization,
        )
        self.assertIn(
            "student@example.com",
            app_module.activities["Chess Club"]["participants"],
        )

        app_module.unregister_from_activity(
            "Chess Club",
            "student@example.com",
            authorization,
        )
        self.assertNotIn(
            "student@example.com",
            app_module.activities["Chess Club"]["participants"],
        )


if __name__ == "__main__":
    unittest.main()
