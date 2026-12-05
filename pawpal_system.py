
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
        self.completed = True


@dataclass
class Pet:
    name: str
    species: str
    tasks: list[Task] = field(default_factory=list)

    def add_task(self, task: Task):
        """Add a new task to the pet."""
        self.tasks.append(task)

    def get_tasks(self):
        """Return the pet's tasks."""
        return self.tasks

    def edit_task(self, task: Task, **changes):
        """Update the attributes of an existing task."""
        if not any(existing is task for existing in self.tasks):
            raise ValueError("Task does not belong to this pet.")

        allowed_fields = {
            "description",
            "time",
            "due_date",
            "duration_minutes",
            "priority",
            "frequency"
        }

        if not changes.keys() <= allowed_fields:
            raise ValueError("Invalid task attribute.")

        for attribute, value in changes.items():
            setattr(task, attribute, value)


@dataclass
class Owner:
    name: str
    pets: list[Pet] = field(default_factory=list)
    available_minutes: int = 120
    preferences: str = ""

    def add_pet(self, pet: Pet):
        """Add a pet to the owner's collection."""
        self.pets.append(pet)

    def get_all_tasks(self):
        """Retrieve pet-task pairs across all pets."""
        tasks = []

        for pet in self.pets:
            for task in pet.get_tasks():
                tasks.append((pet, task))

        return tasks


class Scheduler:
    def __init__(self, owner: Owner):
        """Initialize the scheduler with a pet owner."""
        self.owner = owner

    def get_today_tasks(self):
        """Retrieve tasks scheduled for today."""
        today = date.today()
        tasks = []

        for pet, task in self.owner.get_all_tasks():
            if task.due_date == today:
                tasks.append((pet, task))

        return tasks

    def mark_task_complete(self, pet: Pet, task: Task):
        """Mark a scheduled task as completed."""
        if not any(existing is pet for existing in self.owner.pets):
            raise ValueError("Pet does not belong to this owner.")

        if not any(existing is task for existing in pet.tasks):
            raise ValueError("Task does not belong to this pet.")

        task.mark_complete()

    def generate_schedule(self):
        """Build a basic daily plan within the available time."""
        schedule = []
        remaining_minutes = self.owner.available_minutes

        for pet, task in self.get_today_tasks():
            if task.completed:
                continue

            if 0 < task.duration_minutes <= remaining_minutes:
                schedule.append((pet, task))
                remaining_minutes -= task.duration_minutes

        return schedule
