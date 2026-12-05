
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta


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
        return [
            (pet, task)
            for pet, task in self.owner.get_all_tasks()
            if task.due_date == date.today()
        ]

    def sort_by_time(self, tasks=None):
        """Sort tasks chronologically by date and time."""
        if tasks is None:
            tasks = self.get_today_tasks()

        return sorted(
            tasks,
            key=lambda item: (
                item[1].due_date,
                item[1].time
            )
        )

    def filter_tasks(self, pet_name=None, completed=None):
        """Filter tasks by pet name or completion status."""
        results = []

        for pet, task in self.owner.get_all_tasks():

            if pet_name is not None:
                if pet.name.lower() != pet_name.lower():
                    continue

            if completed is not None:
                if task.completed != completed:
                    continue

            results.append((pet, task))

        return results

    def mark_task_complete(self, pet: Pet, task: Task):
        """Complete a task and create its next occurrence."""

        if not any(p is pet for p in self.owner.pets):
            raise ValueError("Pet does not belong to this owner.")

        if not any(t is task for t in pet.tasks):
            raise ValueError("Task does not belong to this pet.")

        # Prevent duplicate recurring tasks.
        if task.completed:
            return

        task.mark_complete()

        frequency = task.frequency.lower()

        if frequency == "daily":
            interval = timedelta(days=1)

        elif frequency == "weekly":
            interval = timedelta(weeks=1)

        else:
            return

        # Schedule the next occurrence.
        next_task = replace(
            task,
            due_date=max(date.today(), task.due_date) + interval,
            completed=False
        )

        pet.add_task(next_task)

    @staticmethod
    def _overlaps(task1, task2):
        """Check whether two task time intervals overlap."""

        start1 = datetime.combine(
            task1.due_date,
            datetime.strptime(task1.time, "%H:%M").time()
        )

        start2 = datetime.combine(
            task2.due_date,
            datetime.strptime(task2.time, "%H:%M").time()
        )

        end1 = start1 + timedelta(
            minutes=task1.duration_minutes
        )

        end2 = start2 + timedelta(
            minutes=task2.duration_minutes
        )

        return start1 < end2 and start2 < end1

    def detect_conflicts(self, tasks=None):
        """Return warnings for overlapping pending tasks."""

        if tasks is None:
            tasks = self.get_today_tasks()

        pending = [
            (pet, task)
            for pet, task in tasks
            if not task.completed
        ]

        warnings = []

        for i in range(len(pending)):
            pet1, task1 = pending[i]

            for j in range(i + 1, len(pending)):
                pet2, task2 = pending[j]

                if self._overlaps(task1, task2):
                    warnings.append(
                        f"Conflict: {pet1.name}'s "
                        f"{task1.description} ({task1.time}) "
                        f"overlaps with {pet2.name}'s "
                        f"{task2.description} ({task2.time})."
                    )

        return warnings

    def generate_schedule(self):
        """Build a prioritized daily plan within constraints."""

        priority_order = {
            "high": 0,
            "medium": 1,
            "low": 2
        }

        pending = [
            (pet, task)
            for pet, task in self.get_today_tasks()
            if not task.completed
        ]

        preference = self.owner.preferences.strip().lower()

        # Prioritize importance, owner preference, then time.
        pending.sort(
            key=lambda item: (
                priority_order.get(item[1].priority.lower(), 1),
                0 if preference and preference in
                item[1].description.lower() else 1,
                item[1].time
            )
        )

        schedule = []
        remaining_minutes = self.owner.available_minutes

        for pet, task in pending:

            if task.duration_minutes <= 0:
                continue

            if task.duration_minutes > remaining_minutes:
                continue

            conflict = any(
                self._overlaps(task, scheduled_task)
                for _, scheduled_task in schedule
            )

            if conflict:
                continue

            schedule.append((pet, task))
            remaining_minutes -= task.duration_minutes

        return self.sort_by_time(schedule)

