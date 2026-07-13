"""
Unit tests for Version B (AI-Assisted).
Test cases were drafted by the AI tool from a prompt describing the class
behaviour, then reviewed and run by the developer.
"""

import unittest
import tempfile
from pathlib import Path

from student_management import (
    StudentManager, DuplicateStudentError, StudentNotFoundError, InvalidStudentDataError
)


class TestStudentManager(unittest.TestCase):
    def setUp(self):
        tmp_dir = tempfile.mkdtemp()
        self.data_file = Path(tmp_dir) / "test_data.json"
        self.manager = StudentManager(data_file=self.data_file)

    def test_add_student(self):
        s = self.manager.add_student("S1", "Alice", 20, "CS", 85.5)
        self.assertEqual(s.name, "Alice")
        self.assertIn("S1", self.manager.students)

    def test_duplicate_student_raises(self):
        self.manager.add_student("S1", "Alice", 20, "CS", 85.5)
        with self.assertRaises(DuplicateStudentError):
            self.manager.add_student("S1", "Bob", 22, "IT", 70)

    def test_invalid_marks_raises(self):
        with self.assertRaises(InvalidStudentDataError):
            self.manager.add_student("S2", "Bob", 22, "IT", 150)

    def test_search_not_found_raises(self):
        with self.assertRaises(StudentNotFoundError):
            self.manager.search_student("does-not-exist")

    def test_update_student(self):
        self.manager.add_student("S1", "Alice", 20, "CS", 85.5)
        updated = self.manager.update_student("S1", marks=90)
        self.assertEqual(updated.marks, 90)

    def test_delete_student(self):
        self.manager.add_student("S1", "Alice", 20, "CS", 85.5)
        self.manager.delete_student("S1")
        self.assertNotIn("S1", self.manager.students)

    def test_average_marks(self):
        self.manager.add_student("S1", "Alice", 20, "CS", 80)
        self.manager.add_student("S2", "Bob", 21, "IT", 100)
        self.assertEqual(self.manager.average_marks(), 90)


if __name__ == "__main__":
    unittest.main()
