
from datetime import date
from pawpal_system import Task, Pet


def test_task_completion():
    """Verify that a task can be marked as completed."""
    task = Task("Morning walk", "08:00", date.today())

    assert task.completed is False

    task.mark_complete()

    assert task.completed is True


def test_task_addition():
    """Verify that a pet can receive a new task."""
    pet = Pet("Mochi", "dog")
    task = Task("Breakfast", "09:00", date.today())

    assert len(pet.get_tasks()) == 0

    pet.add_task(task)

    assert len(pet.get_tasks()) == 1
    assert pet.get_tasks()[0] is task
