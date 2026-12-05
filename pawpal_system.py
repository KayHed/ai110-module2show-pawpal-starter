
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Task:
    description: str
    time: str
    due_date: date
    duration_minutes: int = 15
    priority: str = "medium"
    frequency: str = "Once"
    completed: bool = False

    def mark_complete(self):
        """Mark the task as completed."""
        pass


@dataclass
class Pet:
    name: str
    species: str
    tasks: list[Task] = field(default_factory=list)

    def add_task(self, task: Task):
        """Add a task to the pet."""
        pass

    def get_tasks(self):
        """Return the pet's tasks."""
        pass

    def edit_task(self, task: Task, **changes):
        """Update an existing task."""
        pass


@dataclass
class Owner:
    name: str
    pets: list[Pet] = field(default_factory=list)
    available_minutes: int = 120
    preferences: str = ""

    def add_pet(self, pet: Pet):
        """Add a pet to the owner's collection."""
        pass

    def get_all_tasks(self):
        """Retrieve pet-task pairs across all pets."""
        pass


class Scheduler:
    def __init__(self, owner: Owner):
        self.owner = owner

    def get_today_tasks(self):
        """Retrieve tasks scheduled for today."""
        pass

    def mark_task_complete(self, pet: Pet, task: Task):
        """Mark a scheduled task as completed."""
        pass

    def generate_schedule(self):
        """Build a daily plan based on constraints."""
        pass
