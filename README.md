# Student Management System

A simple Student Management System developed using **Python and MySQL**. This project allows users to manage student records through basic CRUD (Create, Read, Update, Delete) operations.

## Features

- Add new student records
- View all student records
- Search students by ID
- Update student information
- Delete student records
- MySQL database connectivity
- Menu-driven interface

## Technologies Used

- Python
- MySQL
- MySQL Connector for Python
- python-dotenv
- Git and GitHub

## Project Structure

```text
Student-Management-System/
│
├── main.py
├── db_connection.py
├── student_operations.py
├── .env.example
├── .gitignore
└── README.md
```

## Database Configuration

1. Create a MySQL database named `student_management`.
2. Create a `.env` file in the project folder.
3. Add your local database credentials:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=student_management
```

**Note:** Never upload your actual `.env` file or database password to GitHub.

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/singampallitagore4/Student-Management-System.git
```

2. Open the project folder:

```bash
cd Student-Management-System
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install required packages:

```bash
python -m pip install mysql-connector-python python-dotenv
```

5. Configure your `.env` file with your MySQL credentials.

6. Run the application:

```bash
python main.py
```

## Learning Outcomes

- Python functions and modular programming
- MySQL database connectivity
- CRUD operations
- Exception handling
- Environment variable management
- Git and GitHub basics

## Author

**Tagore**

GitHub: https://github.com/singampallitagore4
