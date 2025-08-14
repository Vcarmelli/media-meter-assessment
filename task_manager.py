from datetime import datetime

class Task:
    def __init__(self, task_id=None, title="", description="", due_date="", priority_level="medium", status="pending"):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.priority_level = priority_level  # low, medium, high
        self.status = status                  # pending, in progress, completed
        self.created_at = datetime.now()
        

class TaskManager:
    def __init__(self, database):
        self.database = database
    
    def create_task(self, title, description="", due_date="", priority_level="medium", status="pending"):

        task = Task(title=title, description=description, due_date=due_date, 
                   priority_level=priority_level, status=status)
        task_id = self.database.create_task(task)

        return task if task_id else None

    def update_task(self, task_id, title=None, description=None, due_date=None, 
                   priority_level=None, status=None):
        
        task = self.database.get_task(task_id)
        print("TASK:", task)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return False
        
        if title is not None:
            task["title"] = title
        if description is not None:
            task["description"] = description
        if due_date is not None:
            task["due_date"] = due_date
        if priority_level is not None:
            task["priority_level"] = priority_level
        if status is not None:
            task["status"] = status
        
        return self.database.update_task(task)
    
    def update_status(self, task_id, status="completed"):
        task = self.database.get_task(task_id)
        task["status"] = status

        return self.database.update_status(task)
    
    def delete_task(self, task_id):
        task = self.database.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return False
        
        return self.database.delete_task(task_id)