# Student Management System

A command-line Student Management System built with Python and SQLite. It supports full CRUD (Create, Read, Update, Delete) functionality, allowing users to add, view, update, and delete student records through raw SQL queries.

## Features

- Add a new student
- View all students
- Update a student's marks
- Delete a student record
- Search for a student by roll number
- Duplicate roll numbers are automatically prevented (enforced via a `UNIQUE` SQL constraint)

## Tech Stack

- **Language:** Python 3
- **Database:** SQLite (via Python's built-in `sqlite3` module — no external installation required)

## Getting Started

### Prerequisites

- Python 3.x installed on your machine

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/sarthakwork27-afk/Student-Management-System.git
   cd student-management-system
   ```

2. Run the application
   ```bash
   python student_management_system.py
   ```

A `students.db` SQLite database file will be created automatically in the project directory on first run.

## Usage

On running the script, a menu is displayed with the following options:

```
1. Add Student
2. Update Marks
3. Show All Students
4. Delete Student
5. Find Student by Roll Number
6. Exit
```

Simply enter the number corresponding to the action you want to perform, and follow the prompts.

## Project Structure

```
student-management-system/
├── student_management_system.py   # Application logic (database setup, Student class, menu)
├── README.md                      # Project documentation
└── .gitignore                     # Excludes the local database file from version control
```

## Key Concepts Used

- Object-Oriented Programming (classes, class methods)
- SQL CRUD operations (`INSERT`, `SELECT`, `UPDATE`, `DELETE`)
- Parameterized queries to prevent SQL injection
- Database connection handling with SQLite

## Author

**Sarthak**
Aspiring Python Developer

## License

This project is open source and available for learning purposes.
