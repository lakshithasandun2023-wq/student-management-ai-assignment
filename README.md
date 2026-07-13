# Analyzing the Role of AI-Assisted Programming in Modern Software Development

This repository contains the practical implementation component of the
Advanced Programming Concepts assignment on AI-assisted programming.

## Problem chosen
**Student Management System** — a console-based CRUD application for
managing student records (add, view, update, delete, search, and average
marks calculation), with JSON file persistence.

## Structure

```
.
├── version_a_traditional/      # Manually written, no AI assistance
│   └── student_management.py
├── version_b_ai_assisted/      # Developed with AI coding assistant support
│   ├── student_management.py
│   └── test_student_management.py
├── diagrams/                   # UML diagrams (use case, class, activity, sequence)
├── screenshots/                # Terminal output captures of both versions running
└── docs/
    └── AI_PROMPTS.md            # Full log of prompts used to build Version B
```

## Running

```bash
# Version A
cd version_a_traditional
python3 student_management.py

# Version B
cd version_b_ai_assisted
python3 student_management.py

# Version B unit tests
cd version_b_ai_assisted
python3 -m unittest test_student_management.py -v
```

## Report

The full report (conceptual analysis, UML diagrams, comparison, critical
analysis, and conclusion) is submitted separately as a PDF/Word document per
the assignment's formatting requirements.
