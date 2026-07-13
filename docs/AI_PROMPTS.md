# AI Prompts Used During Development (Version B)

Below are the prompts used with the AI coding assistant while developing the
AI-assisted version of the Student Management System, in the order they were
used, along with a short note on how the AI's suggestion was used.

1. **Prompt:** "Here is a simple traditional Student Management System in
   Python (menu-driven, list-based, print statements for errors). Suggest a
   more professional architecture: better data modelling, validation, and
   error handling, while keeping the same six features (add, view, update,
   delete, search, average)."
   **Outcome:** AI proposed using a `dataclass` for `Student`, a
   dictionary keyed by ID inside `StudentManager` for O(1) lookup, and custom
   exception classes instead of `print()`-and-return. Adopted with minor
   naming changes.

2. **Prompt:** "Add input validation so invalid ages or marks outside 0-100
   are rejected with a clear error instead of silently accepted."
   **Outcome:** AI suggested validation inside `__post_init__` of the
   dataclass, raising `InvalidStudentDataError`. Adopted as-is.

3. **Prompt:** "Replace the print-based error messages with proper logging,
   and make sure corrupted JSON data doesn't crash the whole program on
   startup."
   **Outcome:** AI suggested the `logging` module configuration and a
   try/except around `json.load` in `_load_data`. Adopted, with log format
   adjusted to include timestamps.

4. **Prompt:** "Write unit tests for this StudentManager class covering
   add, duplicate handling, invalid data, not-found errors, update and
   average calculation."
   **Outcome:** AI generated a first draft of `test_student_management.py`
   using `unittest` and a temporary file for isolated test data. Reviewed,
   adjusted the temp-file setup, and confirmed all 7 tests pass.

5. **Prompt:** "Review this code for readability and type-hinting gaps."
   **Outcome:** AI recommended adding `from __future__ import annotations`,
   `Optional` types on the update method, and docstrings for public
   methods. Adopted.

## Notes on AI usage discipline

- Every AI suggestion was read, tested, and — where necessary — modified
  before being accepted; nothing was pasted in blindly.
- The AI did not choose the feature set or the overall problem domain; those
  were fixed in advance from Version A so the two versions remain
  comparable.
- Naming conventions, comments marking AI-suggested sections, and the final
  CLI wording were adjusted manually by the developer for consistency with
  Version A.
