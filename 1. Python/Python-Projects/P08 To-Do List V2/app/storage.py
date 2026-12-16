import json
from pathlib import Path
from .models import Task


class Storage:

    def __init__(self, file_path=None):

        if file_path is None:
            file_path = Path(__file__).resolve().parent.parent / "data" / "tasks.json"

        self.JSON_FILE = Path(file_path)

    def save_task(self, tasks):
        data = []

        # 1. convert tasks int dictionary 
        for task in tasks:
            data.append({
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "priority": task.priority,
                "status": task.status
            })

        # 2. Create the parent directory 
        self.JSON_FILE.parent.mkdir(parents=True, exist_ok=True)

        # 3. Open the JSON file and write data
        with open(self.JSON_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def load_task(self):

        try:
            with open(self.JSON_FILE, "r") as file:
                data = json.load(file)

            # check the main JSON structure 
            if not isinstance(data, list):
                raise ValueError("JSON data must be a list.")
            
            tasks = []
            required_fields = {
                "id" : int,
                "title": str,
                "description" : str,
                "priority" : str,
                "status" : str,
            }

            for item in data:

                # check each task is a dictionary
                if not isinstance(item, dict):
                    raise ValueError("Each task must be a dictionary.")

                # validate required fields and types 
                for field, expected_type in required_fields.items():

                    if field not in item:
                        raise ValueError(f"Missing field: {field}")

                    if not isinstance(item[field], expected_type):
                        raise TypeError(
                            f"{field} must be {expected_type.__name__}"
                        )
                if isinstance(item["id"], bool):
                    raise TypeError("Task ID cannot be a boolean")

                # Create Task objects 
                task = Task(
                    int(item["id"]),
                    item["title"],
                    item["description"],
                    item["priority"],
                    item["status"]
                )

                tasks.append(task)

            return tasks

        except FileNotFoundError:
            return []

        except (json.JSONDecodeError, ValueError, KeyError, TypeError) as e:
            raise ValueError(f"Failed to load tasks: {e}") from e

        
     

