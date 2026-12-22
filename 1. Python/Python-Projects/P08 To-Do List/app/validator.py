
class Validator:
    def __init__(self, tasks):
        self.tasks = tasks


    def validate_id(self, task_id):
        if isinstance(task_id, bool):
            raise ValueError("ID must be a number.")
        try:
            task_id = int(task_id)
        except (ValueError, TypeError):
            raise ValueError("Id must be a number.")

        if task_id <= 0:
            raise ValueError("ID must be greater than 0.")

        for task in self.tasks:
            if task.id == task_id:
                raise ValueError("This ID already exists.")
        return task_id

    def validate_updating_id(self, updating_id):
        if isinstance(updating_id, bool):
            raise ValueError("ID must be a number.")
        try:
            updating_id = int(updating_id)
        except (ValueError, TypeError):
            raise ValueError("ID must be a number")

        if updating_id <= 0:
            raise ValueError("ID must be greater than 0.")

        if not any(task.id == updating_id for task in self.tasks):
            raise ValueError("ID must already exist.")
        return updating_id
    

    def validate_title(self,title):
        if not title.strip():
            raise ValueError("Title cannot be empty")
        
    def validate_priority(self, priority):
        if priority not in ["low", "medium", "high"]:
            raise ValueError("Invalid priority")
   
    def validate_status(self, status):
        if status not in ["pending", "completed"]:
            raise ValueError("Invalid status")

