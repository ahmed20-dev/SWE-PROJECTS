# Sales & Expense Management System

A Python-based command-line application for managing business sales, expenses, transactions, and financial reports.

This project is part of my **Month 1 — Python Programming Foundations** learning roadmap. Its purpose is to strengthen my Python programming skills through building a practical business application.

## Project Objectives

Build a modular and maintainable application while practising:

- Python functions and collections
- Object-Oriented Programming (OOP)
- Exception handling and input validation
- JSON data persistence
- Modular project architecture
- Unit testing and debugging
- Git and GitHub version control
- Code refactoring and documentation

---

## Core Features & Requirements

### 1. Transaction Management
- [ ] Add sales transactions.
- [ ] Add expense transactions.
- [ ] View all transactions.
- [ ] Update existing transactions.
- [ ] Delete transactions.
- [ ] Search transactions by ID or description.
- [ ] Filter sales and expenses.
- [ ] Generate unique transaction IDs.

### 2. Financial Calculations
- [ ] Calculate total sales.
- [ ] Calculate total expenses.
- [ ] Calculate profit or loss.
- [ ] Calculate individual sales totals (quantity × unit price).
- [ ] Generate expense summaries by category.
- [ ] Handle empty transaction records.

### 3. Data Persistence (JSON)
- [ ] Save transactions to JSON.
- [ ] Load transactions when the application starts.
- [ ] Handle missing JSON files.
- [ ] Handle invalid or corrupted JSON data.
- [ ] Preserve unique IDs after restarting the application.
- [ ] Automatically save updates and deletions.

### 4. Input Validation & Error Handling
- [ ] Validate transaction IDs.
- [ ] Validate quantities and prices.
- [ ] Reject negative or zero values where inappropriate.
- [ ] Handle invalid menu choices.
- [ ] Handle missing transactions.
- [ ] Use appropriate exception handling.
- [ ] Prevent invalid operations from corrupting data.

### 5. Unit Testing
- [ ] Test transaction creation.
- [ ] Test transaction updates.
- [ ] Test transaction deletion.
- [ ] Test invalid transaction IDs.
- [ ] Test input validation.
- [ ] Test financial calculations.
- [ ] Test JSON saving and loading.
- [ ] Test error-handling scenarios.

---

## Project Structure

```text
sales-expense-manager/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── manager.py
│   ├── validators.py
│   ├── storage.py
│   └── reports.py
│
├── data/
│   └── transactions.json
│
├── tests/
│   ├── test_manager.py
│   ├── test_validators.py
│   ├── test_storage.py
│   └── test_reports.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| JSON | Data persistence |
| OOP | Application architecture |
| unittest | Automated testing |
| Git | Version control |
| GitHub | Project hosting and documentation |

---

# Learning Roadmap & Progress Tracker

## Week 1 — Python Foundations

**Topics:** Functions, collections, loops, conditions, and exceptions.

- [ ] Create the application menu.
- [ ] Implement transaction creation.
- [ ] Implement transaction listing.
- [ ] Implement transaction updating.
- [ ] Implement transaction deletion.
- [ ] Use lists and dictionaries to manage data.
- [ ] Write reusable functions.
- [ ] Implement basic input validation.
- [ ] Handle common exceptions.

**Milestone:** A working transaction management application using in-memory data.

## Week 2 — Object-Oriented Programming

**Topics:** Classes, objects, methods, encapsulation, and modular programming.

- [ ] Create a Transaction class.
- [ ] Define transaction attributes and methods.
- [ ] Implement a transaction manager.
- [ ] Separate application responsibilities into modules.
- [ ] Refactor duplicated code.
- [ ] Implement unique transaction IDs.
- [ ] Improve application organization.

**Milestone:** A modular application built using OOP principles.

## Week 3 — JSON Persistence & Testing

**Topics:** JSON, file handling, unittest, debugging, and exceptions.

- [ ] Implement JSON saving.
- [ ] Implement JSON loading.
- [ ] Handle missing files.
- [ ] Handle corrupted JSON data.
- [ ] Create automated unit tests.
- [ ] Test CRUD operations.
- [ ] Test invalid inputs and IDs.
- [ ] Debug and fix discovered problems.

**Milestone:** An application that reliably saves data and has automated tests.

## Week 4 — Financial Reports & GitHub

**Topics:** Calculations, refactoring, Git, GitHub, and documentation.

- [ ] Implement sales calculations.
- [ ] Implement expense calculations.
- [ ] Implement profit/loss calculations.
- [ ] Generate financial summaries.
- [ ] Refactor and improve code quality.
- [ ] Run the complete test suite.
- [ ] Create a `.gitignore` file.
- [ ] Commit project changes using Git.
- [ ] Push the project to GitHub.
- [ ] Complete project documentation.

**Milestone:** A documented, tested, and functional Python application published on GitHub.

---

# Acceptance Criteria

The project is considered complete when:

- [ ] All core transaction operations work correctly.
- [ ] Financial calculations produce correct results.
- [ ] Data persists after restarting the application.
- [ ] Invalid inputs are handled safely.
- [ ] Automated tests pass.
- [ ] Code is separated into logical modules.
- [ ] No major duplicated code remains.
- [ ] Git history demonstrates development progress.
- [ ] README documents setup, features, and usage.
- [ ] I can explain the entire application without relying on a tutorial.

---

# Development Log

Use this section to record what you learn and the problems you solve.

| Week | Work completed | Challenges / Lessons |
|---|---|---|
| Week 1 | Not started | |
| Week 2 | Not started | |
| Week 3 | Not started | |
| Week 4 | Not started | |

## Important Bugs & Lessons Learned

Record problems instead of simply fixing them.

| Problem | Cause | Solution |
|---|---|---|
| | | |
| | | |
| | | |

## Git Commit History

Track important development milestones:

- [ ] Initial project structure.
- [ ] Transaction management.
- [ ] OOP implementation.
- [ ] JSON persistence.
- [ ] Unit testing.
- [ ] Financial reporting.
- [ ] Refactoring and documentation.

---

# Final Learning Outcomes

After completing this project, I should be able to:

1. Write reusable Python functions independently.
2. Work confidently with lists, dictionaries, and other collections.
3. Design classes and objects using OOP principles.
4. Handle exceptions and validate user input.
5. Read and write JSON files.
6. Organize Python applications into modules.
7. Write unit tests and debug application problems.
8. Refactor existing code without breaking functionality.
9. Use Git and GitHub to manage software projects.
10. Build a practical Python application independently.

## Next Learning Stage

After completing this project, my next learning stage will be:

1. Advanced Python.
2. SQL and PostgreSQL.
3. Database design and relationships.
4. Python database integration.
5. REST APIs with FastAPI.

---

**Project Type:** Personal Learning Project  
**Learning Phase:** Month 1 — Programming Foundations  
**Primary Language:** Python  
**Status:** In Progress