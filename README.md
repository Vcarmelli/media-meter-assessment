
# Task Management System

A simple command-line based Task Management System built with Python and MySQL.  
It allows users to create, view, update, and delete tasks with fields like title, description, due date, priority, and status.

## Features
- **Create Task** – Add new tasks with title, description, due date, priority, and status.
- **View Tasks** – Display all tasks in a clean tabular format.
- **Update Task** – Edit task details by ID.
- **Delete Task** – Remove a task from the database.

## Requirements
- Python 3.x
- MySQL Server
- `mysql-connector-python` library

Install dependencies:
```bash
pip install mysql-connector-python
````

## Setup

1. Clone the repository:

```bash
git clone https://github.com/Vcarmelli/media-meter-assessment.git
cd media-meter-assessment
```

2. Create the MySQL database and table:

```sql
CREATE DATABASE task_management;
USE task_management;

CREATE TABLE task (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    due_date DATE,
    priority_level ENUM('low', 'medium', 'high'),
    status ENUM('pending', 'in progress', 'completed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

3. Update database credentials in the code:

```python
self.db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="task_management"
)
```

## Usage

Run the program:

```
python main.py
```
