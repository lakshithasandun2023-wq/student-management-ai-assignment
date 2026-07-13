"""
Student Management System - VERSION B (AI-Assisted Approach)

Developed with the assistance of an AI coding tool (Claude / ChatGPT-style
assistant). The overall architecture, input validation strategy, custom
exceptions, logging, and docstrings were suggested by the AI after being
prompted with the requirements from Version A. The developer reviewed,
tested, and adjusted the AI's suggestions rather than accepting them
blindly (see 'AI_PROMPTS.md' for the exact prompts used).

Storage: JSON file persistence with defensive error handling.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, asdict, field
from pathlib import Path
from typing import Optional

# --- AI-suggested: centralized logging instead of scattered print() calls ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("StudentManagementSystem")

DATA_FILE = Path("students_data.json")


# --- AI-suggested: custom exceptions instead of print()-and-return ---
class StudentError(Exception):
    """Base exception for student-related operations."""


class DuplicateStudentError(StudentError):
    """Raised when attempting to add a student ID that already exists."""


class StudentNotFoundError(StudentError):
    """Raised when a requested student ID does not exist."""


class InvalidStudentDataError(StudentError):
    """Raised when supplied student data fails validation."""


@dataclass
class Student:
    """Represents a single student record."""
    student_id: str
    name: str
    age: int
    course: str
    marks: float = field(default=0.0)

    def __post_init__(self) -> None:
        # AI-suggested validation, kept and adjusted by the developer
        if not self.student_id.strip():
            raise InvalidStudentDataError("Student ID cannot be empty.")
        if not self.name.strip():
            raise InvalidStudentDataError("Student name cannot be empty.")
        if self.age <= 0 or self.age > 120:
            raise InvalidStudentDataError(f"Invalid age: {self.age}")
        if not (0 <= self.marks <= 100):
            raise InvalidStudentDataError(f"Marks must be between 0-100, got {self.marks}")

    def to_dict(self) -> dict:
        return asdict(self)

    def __str__(self) -> str:
        return (f"{self.student_id:<8} | {self.name:<20} | {self.age:<3} | "
                f"{self.course:<15} | {self.marks:>6.2f}")


class StudentManager:
    """Manages CRUD operations for Student records with persistence."""

    def __init__(self, data_file: Path = DATA_FILE) -> None:
        self.data_file = data_file
        self.students: dict[str, Student] = {}
        self._load_data()

    # ---------- persistence ----------
    def _load_data(self) -> None:
        if not self.data_file.exists():
            logger.info("No existing data file found. Starting fresh.")
            return
        try:
            with self.data_file.open("r", encoding="utf-8") as f:
                raw = json.load(f)
            for item in raw:
                student = Student(**item)
                self.students[student.student_id] = student
            logger.info("Loaded %d student record(s).", len(self.students))
        except (json.JSONDecodeError, TypeError, KeyError) as exc:
            # AI-suggested: fail safe rather than crash on corrupted data
            logger.error("Failed to load data file (%s). Starting with empty dataset.", exc)

    def _save_data(self) -> None:
        try:
            with self.data_file.open("w", encoding="utf-8") as f:
                json.dump([s.to_dict() for s in self.students.values()], f, indent=2)
        except OSError as exc:
            logger.error("Could not save data: %s", exc)

    # ---------- CRUD operations ----------
    def add_student(self, student_id: str, name: str, age: int, course: str, marks: float) -> Student:
        if student_id in self.students:
            raise DuplicateStudentError(f"Student ID '{student_id}' already exists.")
        student = Student(student_id, name, age, course, marks)
        self.students[student_id] = student
        self._save_data()
        logger.info("Added student %s", student_id)
        return student

    def view_all(self) -> list[Student]:
        return list(self.students.values())

    def search_student(self, student_id: str) -> Student:
        student = self.students.get(student_id)
        if student is None:
            raise StudentNotFoundError(f"Student ID '{student_id}' not found.")
        return student

    def update_student(self, student_id: str, name: Optional[str] = None,
                        age: Optional[int] = None, course: Optional[str] = None,
                        marks: Optional[float] = None) -> Student:
        student = self.search_student(student_id)  # raises StudentNotFoundError
        updated = Student(
            student_id=student_id,
            name=name if name is not None else student.name,
            age=age if age is not None else student.age,
            course=course if course is not None else student.course,
            marks=marks if marks is not None else student.marks,
        )
        self.students[student_id] = updated
        self._save_data()
        logger.info("Updated student %s", student_id)
        return updated

    def delete_student(self, student_id: str) -> None:
        if student_id not in self.students:
            raise StudentNotFoundError(f"Student ID '{student_id}' not found.")
        del self.students[student_id]
        self._save_data()
        logger.info("Deleted student %s", student_id)

    def average_marks(self) -> float:
        if not self.students:
            raise StudentError("No students available to compute an average.")
        return sum(s.marks for s in self.students.values()) / len(self.students)


# ---------------------------------------------------------------------------
# CLI layer (kept thin; all logic lives in StudentManager for testability)
# ---------------------------------------------------------------------------
def _prompt_student_input() -> tuple:
    sid = input("ID: ").strip()
    name = input("Name: ").strip()
    age = int(input("Age: ").strip())
    course = input("Course: ").strip()
    marks = float(input("Marks: ").strip())
    return sid, name, age, course, marks


def menu() -> None:
    manager = StudentManager()
    actions = {
        "1": "Add Student", "2": "View All Students", "3": "Update Student",
        "4": "Delete Student", "5": "Search Student", "6": "Average Marks",
        "7": "Exit",
    }

    while True:
        print("\n--- Student Management System (AI-Assisted) ---")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                sid, name, age, course, marks = _prompt_student_input()
                manager.add_student(sid, name, age, course, marks)
                print("Student added successfully.")
            elif choice == "2":
                students = manager.view_all()
                if not students:
                    print("No students found.")
                for s in students:
                    print(s)
            elif choice == "3":
                sid = input("ID to update: ").strip()
                name = input("New Name (blank to keep): ").strip() or None
                age_in = input("New Age (blank to keep): ").strip()
                course = input("New Course (blank to keep): ").strip() or None
                marks_in = input("New Marks (blank to keep): ").strip()
                manager.update_student(
                    sid, name=name,
                    age=int(age_in) if age_in else None,
                    course=course,
                    marks=float(marks_in) if marks_in else None,
                )
                print("Student updated.")
            elif choice == "4":
                sid = input("ID to delete: ").strip()
                manager.delete_student(sid)
                print("Student deleted.")
            elif choice == "5":
                sid = input("ID to search: ").strip()
                print(manager.search_student(sid))
            elif choice == "6":
                print(f"Average marks: {manager.average_marks():.2f}")
            elif choice == "7":
                print("Goodbye.")
                break
            else:
                print("Invalid choice, please select 1-7.")
        except StudentError as exc:
            # AI-suggested: one place to catch all domain errors gracefully
            logger.warning(str(exc))
            print(f"Error: {exc}")
        except ValueError:
            print("Error: please enter valid numeric values for age/marks.")


if __name__ == "__main__":
    menu()
