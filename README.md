# CodSoft Python Programming Internship: Tasks

This repository contains my solutions for the CodSoft Python Programming internship.

| # | Task | File |
|---|------|------|
| 1 | To-Do List | `task1_todo_list.py` |
| 2 | Calculator | `task2_calculator.py` |
| 3 | Password Generator | `task3_password_generator.py` |
| 4 | Rock-Paper-Scissors Game | `task4_rock_paper_scissors.py` |
| 5 | Contact Book | `task5_contact_book.py` |

## Requirements

- Python 3.8 or newer
- No external libraries are needed. Every task uses the standard library only.

## How to run

Run any task from the terminal inside this folder:

```bash
python task1_todo_list.py
python task2_calculator.py
python task3_password_generator.py
python task4_rock_paper_scissors.py
python task5_contact_book.py
```

Tasks 1 and 5 save their data to `todo_tasks.json` and `contacts.json` in the same folder.

## Notes

- **Task 3** uses Python's `secrets` module, which is designed for security-sensitive randomness, rather than `random`.
- **Task 2** handles division by zero and invalid number input.
- **Task 4** keeps a running score across multiple rounds.
