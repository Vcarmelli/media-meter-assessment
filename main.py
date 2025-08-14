import mysql.connector 
from mysql.connector import Error
from task_manager import TaskManager

class Database:
    def __init__(self):
        self.connected = False
        
    def connect(self):
        if not self.connected:
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="task_management"
            )
            self.connected = True
            self.create_tables()
            print(f"Connected to database {self.db.database} successfully.\n\n")
        else:
            print("Already connected to database.")


    def create_tables(self):
        """Create task table if it doesn't exist"""
        try:
            cursor = self.db.cursor()
            create_table_query = """
                CREATE TABLE IF NOT EXISTS task (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    description TEXT,
                    due_date DATE,
                    priority_level ENUM('low', 'medium', 'high') DEFAULT 'medium',
                    status ENUM('pending', 'in progress', 'completed') DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """
            cursor.execute(create_table_query)
            self.db.commit()
        except Error as e:
            print(f"Error creating table: {e}")
            raise

    def create_task(self, task):
        try:
            cursor = self.db.cursor()
            query = """
                INSERT INTO task (title, description, due_date, priority_level, status, created_at) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (task.title, task.description, task.due_date, 
                     task.priority_level, task.status, task.created_at)
            cursor.execute(query, values)
            self.db.commit()
            task.task_id = cursor.lastrowid
            return task.task_id
        except Error as e:
            print(f"Error creating task: {e}")
            self.db.rollback()
            raise

    def get_tasks(self):
        try:
            cursor = self.db.cursor(dictionary=True)
            cursor.execute("SELECT * FROM task")
            tasks = cursor.fetchall()
            return tasks
        except Error as e:
            print(f"Error fetching tasks: {e}")
            raise

    def get_task(self, task_id):
        try:
            cursor = self.db.cursor(dictionary=True)
            query = "SELECT * FROM task WHERE id = %s"
            cursor.execute(query, (task_id,))
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"Error getting task: {e}")
            raise

    def update_task(self, task):            
        try:
            cursor = self.db.cursor()
            query = """
                UPDATE task
                SET title = %s, description = %s, due_date = %s, 
                    priority_level = %s, status = %s 
                WHERE id = %s
            """
            values = (
                task["title"],
                task["description"],
                task["due_date"],
                task["priority_level"],
                task["status"],
                task["id"]
            )
            cursor.execute(query, values)
            self.db.commit()
            if cursor.rowcount > 0:
                print(f"Task {task['title']} updated successfully.")
                return True
            else:
                print(f"No task found with ID: {task['id']}")
                return False
        except Error as e:
            print(f"Error updating task: {e}")
            self.db.rollback()
            raise


    def update_status(self, task):            
        try:
            cursor = self.db.cursor()
            query = """
                UPDATE task
                SET status = %s 
                WHERE id = %s
            """
            values = (
                task["status"],
                task["id"]
            )
            cursor.execute(query, values)
            self.db.commit()
            if cursor.rowcount > 0:
                print(f"Task {task['title']} status updated.")
                return True
            else:
                print(f"No task found with ID: {task['id']}")
                return False
        except Error as e:
            print(f"Error updating task: {e}")
            self.db.rollback()
            raise

    
    def delete_task(self, task_id):
        try:
            cursor = self.db.cursor()
            query = "DELETE FROM task WHERE id = %s"
            cursor.execute(query, (task_id,))
            self.db.commit()
            return cursor.rowcount > 0  # Returns True if a row was deleted
        except Error as e:
            print(f"Error deleting task: {e}")
            raise


def print_table(tasks):
    headers = ["ID", "Title", "Description", "Due Date", "Priority", "Status", "Created At"]
    rows = []
    for t in tasks:
        rows.append([
            str(t['id']),
            t['title'],
            t['description'],
            str(t['due_date']) if t['due_date'] else "",
            t['priority_level'],
            t['status'],
            t['created_at'].strftime("%Y-%m-%d %H:%M:%S")
        ])

    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(cell))

    # Function to format a row
    def format_row(row):
        return " | ".join(cell.ljust(col_widths[i]) for i, cell in enumerate(row))

    # Print table
    print("\n=== TASK LIST ===")
    print(format_row(headers))
    print("-+-".join("-" * w for w in col_widths))
    for row in rows:
        print(format_row(row))
    

def main():
    db = Database()
    db.connect()

    task_manager = TaskManager(db)

    while True:

        print("\n=== TASK MANAGEMENT SYSTEM ===")
        print("1. Add a new task")
        print("2. List all tasks")
        print("3. Update task details")
        print("4. Mark task as completed")
        print("5. Delete a task")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            print("Create a New Task ")

            task_title = input("\tEnter task title: ")
            task_description = input("\tEnter description: ")
            task_due_date = input("\tEnter due date (YYYY-MM-DD): ")
            task_priority = input("\tEnter task priority (low, medium, high): ")
            #print(f"Task '{task_title}' created with description '{task_description}', due date '{task_due_date}', and priority '{task_priority}'.")
        
            task = task_manager.create_task(
                title=task_title,
                description=task_description,
                due_date=task_due_date,
                priority_level=task_priority,
                status="pending"
            )
            print(f"Task '{task.title}' created successfully with ID: {task.task_id}")
            input("Press any key to continue...")
        
        elif choice == '2':
            tasks = task_manager.database.get_tasks()
            print_table(tasks)
            input("\nPress any key to continue...")


        elif choice == '3':
            tasks = task_manager.database.get_tasks()
            print_table(tasks)

            task_id = input("\nEnter task ID to update: ")
            task_title = input("\tEnter task title: ")
            task_description = input("\tEnter description: ")
            task_due_date = input("\tEnter due date (YYYY-MM-DD): ")
            task_priority = input("\tEnter task priority (low, medium, high): ")
            task_status = input("\tEnter task status (pending, in progress, completed): ")

            task_manager.update_task(
                task_id=task_id,
                title=task_title,
                description=task_description,
                due_date=task_due_date,
                priority_level=task_priority,
                status=task_status,
            )

        elif choice == '4':
            tasks = task_manager.database.get_tasks()
            print_table(tasks)

            task_id = input("\nEnter task ID to mark as completed: ")
            task_manager.update_status(task_id=task_id)

        elif choice == '5':
            tasks = task_manager.database.get_tasks()
            print_table(tasks)

            task_id = input("\nEnter task ID to delete: ")
            task_manager.delete_task(task_id=task_id)
            
        elif choice == '6':
            break

        else:
            print("Invalid choice.\n")
        


    
if __name__ == "__main__":
    print("Media Meter Assessment")
    main()