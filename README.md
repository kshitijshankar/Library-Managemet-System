# 📚 Library Management System

### A Console-Based Library Management Application Built with Python

Manage books, inventory, users, book issues and returns through a simple menu-driven application.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Library%20Management%20System-purple)
![Interface](https://img.shields.io/badge/Interface-Console%20Based-lightgrey)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-orange)

</div>

---

## 📌 Project Overview

The **Library Management System** is a beginner-friendly Python project designed to manage the basic day-to-day activities of a library. It provides a menu-driven interface through which a user can add books, view the book inventory, issue and return books, register library members, and check currently issued books.

The application uses Python functions to organize each operation and Python lists to hold book, user and issue records while the program is running.

This project demonstrates core Python programming concepts such as variables, lists, nested lists, functions, loops, conditional statements, user input, and basic record management.

> **Important:** This version is a console-based application. Data is stored in Python lists in memory, so changes are not saved after the program is closed.

---

## 🎯 Project Objectives

- Build a simple, menu-driven Library Management System using Python.
- Maintain book details such as ID, title, author, subject and status.
- Display the library's book inventory.
- Allow registered users to issue available books.
- Allow issued books to be returned.
- Register and display library users.
- View the current list of issued book records.
- Practise modular programming by creating separate functions for each operation.

---

## ✨ Key Features

| Module | Description |
|---|---|
| 📚 **Stock Book** | Add a new book using its ID, name, author and subject. |
| 📦 **Inventory Check** | Display the total number of books and their details. |
| 📕 **Issue Book** | Issue a book to a registered user after checking the user, book and existing issue record. |
| 🔄 **Return Book** | Remove a book's issue record when it is returned. |
| 👤 **Register User** | Add a user with ID, name, email, gender and contact details. |
| 👥 **List User** | Display all registered users. |
| 📕 **Issued Book Check** | Display the user ID and book ID for each current issue record. |
| 🚪 **Exit** | Close the application. |

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Main programming language |
| **Python Lists** | Store book, user and issued-book records |
| **Python Functions** | Organize the application into separate modules |
| **`time` module** | Add a short pause after menu operations |

No third-party Python packages are required by the current version.

---

## 🏗️ Application Workflow

```text
                   ┌──────────────────────────┐
                   │  Library Management      │
                   │       System             │
                   └────────────┬─────────────┘
                                │
                                ▼
                   ┌──────────────────────────┐
                   │       Main Menu          │
                   └────────────┬─────────────┘
                                │
           ┌────────────────────┼────────────────────┐
           │                    │                    │
           ▼                    ▼                    ▼
    ┌──────────────┐    ┌──────────────┐     ┌──────────────┐
    │ Stock Book   │    │ Inventory    │     │ Issue Book   │
    │              │    │ Check        │     │              │
    └──────────────┘    └──────────────┘     └──────┬───────┘
                                                    │
                                                    ▼
                                             ┌──────────────┐
                                             │ Validate User│
                                             │ and Book     │
                                             └──────┬───────┘
                                                    │
                                                    ▼
                                             ┌──────────────┐
                                             │ Add Issue    │
                                             │ Record       │
                                             └──────────────┘

           ┌────────────────────┼────────────────────┐
           │                    │                    │
           ▼                    ▼                    ▼
    ┌──────────────┐    ┌──────────────┐     ┌──────────────┐
    │ Return Book  │    │ Register /   │     │ Issued Book  │
    │              │    │ List Users   │     │ Check        │
    └──────────────┘    └──────────────┘     └──────────────┘
```

### Main Menu

When the program starts, the user is shown the following options:

```text
==================================================
📚 LIBRARY MANAGEMENT SYSTEM
==================================================
1 ☐  📚 Stock Book
2 ☐  📦 Inventory Check
3 ☐  📕 Issue Book
4 ☐  🔄 Return Book
5 ☐  👤 Register User
6 ☐  👥 List User
7 ☐  📕 Issued Book Check
8 ☐  📔 Exit

👉 Enter your choice:
```

---

## 🗂️ Data Structure

The application uses three main lists to manage its records.

### 1. Books

Each book is stored as a nested list containing:

`[Book ID, Book Name, Author, Subject, Status]`

Example:

```python
books = [
    ["B001", "Python Basics", "Mark Lutz", "Python", "Available"],
    ["B002", "SQL Fundamentals", "John Smith", "Database", "Issued"]
]
```

### 2. Users

Each user is stored as:

`[User ID, User Name, Email, Gender, Contact]`

Example:

```python
users = [
    ["U001", "Rahul Sharma", "rahul@gmail.com", "Male", "9876543210"],
    ["U002", "Priya Singh", "priya@gmail.com", "Female", "9876543211"]
]
```

### 3. Issued Books

Each issue record contains:

`[User ID, Book ID]`

Example:

```python
issued_books = [
    ["U001", "B002"],
    ["U002", "B004"]
]
```

---

## 📁 Repository Structure

Keep the Python source file and the supporting project assets in a clear folder structure. The screenshots included in this repository are stored in the `screenshots/` folder.

```text
Library-Management-System/
│
├── README.md
├── Python Library Managemet System With Prompth.py
│
├── screenshots/
│   ├── main_menu.png
│   ├── stock_book.png
│   ├── inventory_check.png
│   ├── issue_book.png
│   ├── return_book.png
│   ├── register_user.png
│   ├── list_users.png
│   └── issued_book_check.png
│
└── .gitignore
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3 installed on your computer.
- Git installed (optional, for uploading the project to GitHub).

Check your Python installation:

```bash
python --version
```

### 1. Clone the Repository

Replace `YOUR-USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR-USERNAME/Library-Management-System.git
```

### 2. Open the Project Folder

```bash
cd Library-Management-System
```

### 3. Run the Python File

Use the filename exactly as it appears in your repository:

```bash
python "Python Library Managemet System With Prompth.py"
```

On some Windows installations, you may need:

```bash
py "Python Library Managemet System With Prompth.py"
```

---

## ▶️ How to Use the Application

1. Run the Python file.
2. Select an option from the main menu by entering a number from `1` to `8`.
3. Follow the prompts displayed in the terminal.
4. To perform another operation, select another menu option.
5. Select option `8` to exit the application.

### Example: Issue a Book

- Select option `3` — Issue Book.
- Enter a registered User ID.
- Enter the Book ID.
- The program checks whether the user exists.
- The program checks whether the book exists.
- The program checks whether the book is already present in the issued-book records.
- If the checks pass, the issue record is added.

### Example: Return a Book

- Select option `4` — Return Book.
- Enter the Book ID.
- If the book is found in the issued-book records, that record is removed.
- If no matching issue record exists, the program displays a message.

---

## 🖼️ Screenshots

The following screenshots show the main features and sample terminal output of the Library Management System.

### 1. Main Menu

![Main Menu](screenshots/main_menu.png)

### 2. Stock Book

![Stock Book](screenshots/stock_book.png)

### 3. Inventory Check

![Inventory Check](screenshots/inventory_check.png)

### 4. Issue Book

![Issue Book](screenshots/issue_book.png)

### 5. Return Book

![Return Book](screenshots/return_book.png)

### 6. Register User

![Register User](screenshots/register_user.png)

### 7. List Users

![List Users](screenshots/list_users.png)

### 8. Issued Book Check

![Issued Book Check](screenshots/issued_book_check.png)

---

## 🧠 Python Concepts Demonstrated

| Concept | How It Is Used |
|---|---|
| Variables | Store user input and record details |
| Lists and nested lists | Maintain book, user and issue data |
| Functions | Separate each library operation into reusable functions |
| `if`, `elif`, `else` | Handle menu choices and validation conditions |
| `for` loops | Search and display book, user and issue records |
| `while` loop | Keep the main menu running until the user exits |
| `input()` | Accept information from the user |
| `print()` | Display menus, records and status messages |
| `break` | Exit loops when a matching record is found or the application is closed |
| `return` | Stop an operation when a validation check fails |
| `time.sleep()` | Pause briefly after a menu operation |

---

## ⚠️ Current Version: Notes and Limitations

This project is a foundational console application, not a database-backed or web-based library ERP system.

- **Temporary storage:** Book, user and issue data are stored in Python lists. They reset when the program closes.
- **No database connection:** SQLite, MySQL and other databases are not used.
- **No graphical interface:** The application runs in a terminal or command prompt.
- **Basic validation:** The issue-book function checks whether the user and book exist and whether the book is already listed as issued.
- **No duplicate-ID prevention:** The current code does not prevent duplicate book IDs or user IDs from being entered.
- **Status synchronization:** The issue and return functions update the `issued_books` list, but do not update the status field in the `books` list. As a result, the inventory status field may not always reflect the latest issue/return activity.
- **Return validation:** The return function checks whether a Book ID appears in the issue records; it does not separately verify the registered user.
- **Fixed pause:** The program waits five seconds after each completed menu operation using `time.sleep(5)`.

These are useful areas to improve in a future version.

---

## 🚀 Future Enhancements

- Store records permanently using SQLite or MySQL.
- Add duplicate ID and input validation.
- Synchronize book availability whenever a book is issued or returned.
- Add search functionality for books and users.
- Add book deletion and update options.
- Add issue dates, due dates and return dates.
- Introduce fine calculation for overdue books.
- Build a graphical interface using Tkinter or a web interface using Streamlit.
- Add reports and dashboard visualizations.
- Add login and role-based access for administrators and library members.

---

## 👩‍💻 Author

**Kshitij Shankar**

Aspiring Data Analyst | Python | SQL | Excel

---

## ⭐ Support

If you find this project useful for learning Python or understanding basic library operations, consider giving the repository a ⭐ on GitHub.

---

<div align="center">

**Built with Python 🐍**

</div>
