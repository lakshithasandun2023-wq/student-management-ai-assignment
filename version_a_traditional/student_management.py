"""
Student Management System - VERSION A (Traditional Approach)
Written entirely manually, without any AI code-generation assistance.
Author: Student (manual implementation)

Storage: simple in-memory list persisted to a local JSON file.
"""

import json
import os

DATA_FILE = "students_data.json"


class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            f = open(DATA_FILE, "r")
            data = json.load(f)
            f.close()
            for d in data:
                s = Student(d["id"], d["name"], d["age"], d["course"], d["marks"])
                self.students.append(s)

    def save_data(self):
        data = []
        for s in self.students:
            data.append(s.to_dict())
        f = open(DATA_FILE, "w")
        json.dump(data, f)
        f.close()

    def add_student(self, student_id, name, age, course, marks):
        for s in self.students:
            if s.student_id == student_id:
                print("Error: Student ID already exists.")
                return
        new_student = Student(student_id, name, age, course, marks)
        self.students.append(new_student)
        self.save_data()
        print("Student added successfully.")

    def view_students(self):
        if len(self.students) == 0:
            print("No students found.")
            return
        for s in self.students:
            print(str(s.student_id) + " | " + s.name + " | " + str(s.age) + " | " + s.course + " | " + str(s.marks))

    def update_student(self, student_id, name, age, course, marks):
        found = False
        for s in self.students:
            if s.student_id == student_id:
                s.name = name
                s.age = age
                s.course = course
                s.marks = marks
                found = True
        if found:
            self.save_data()
            print("Student updated.")
        else:
            print("Student not found.")

    def delete_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_data()
                print("Student deleted.")
                return
        print("Student not found.")

    def search_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                print(str(s.student_id) + " | " + s.name + " | " + str(s.age) + " | " + s.course + " | " + str(s.marks))
                return
        print("Student not found.")

    def average_marks(self):
        if len(self.students) == 0:
            print("No students to calculate average.")
            return
        total = 0
        for s in self.students:
            total = total + s.marks
        avg = total / len(self.students)
        print("Average marks: " + str(avg))


def menu():
    manager = StudentManager()
    while True:
        print("\n--- Student Management System (Traditional) ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Average Marks")
        print("7. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("ID: ")
            name = input("Name: ")
            age = input("Age: ")
            course = input("Course: ")
            marks = input("Marks: ")
            manager.add_student(sid, name, int(age), course, float(marks))
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            sid = input("ID to update: ")
            name = input("New Name: ")
            age = input("New Age: ")
            course = input("New Course: ")
            marks = input("New Marks: ")
            manager.update_student(sid, name, int(age), course, float(marks))
        elif choice == "4":
            sid = input("ID to delete: ")
            manager.delete_student(sid)
        elif choice == "5":
            sid = input("ID to search: ")
            manager.search_student(sid)
        elif choice == "6":
            manager.average_marks()
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
