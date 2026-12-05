
from datetime import date, timedelta
from pawpal_system import Owner, Pet, Task, Scheduler


def create_system(available_minutes=120):
    """Create a sample system for testing."""
    owner = Owner(
        "Jordan",
        available_minutes=available_minutes
    )

    dog = Pet("Mochi", "Dog")
    cat = Pet("Luna", "Cat")

    owner.add_pet(dog)
    owner.add_pet(cat)

    return owner, dog, cat, Scheduler(owner)


def test_task_completion():
    """Verify that a task can be completed."""
    task = Task("Morning walk", "08:00", date.today())

    assert task.completed is False

    task.mark_complete()

    assert task.completed is True


def test_task_addition():
    """Verify that adding a task increases the task count."""
    pet = Pet("Mochi", "Dog")
    task = Task("Breakfast", "09:00", date.today())

    assert len(pet.get_tasks()) == 0

    pet.add_task(task)

    assert len(pet.get_tasks()) == 1
    assert pet.get_tasks()[0] is task


def test_sorting():
    """Verify chronological task ordering."""
    owner, dog, cat, scheduler = create_system()
    today = date.today()

    dog.add_task(Task("Dinner", "18:00", today))
    cat.add_task(Task("Breakfast", "08:00", today))
    dog.add_task(Task("Walk", "12:00", today))

    results = scheduler.sort_by_time()
    times = [task.time for pet, task in results]

    assert times == ["08:00", "12:00", "18:00"]


def test_filter_by_pet():
    """Verify that filtering returns the correct pet's tasks."""
    owner, dog, cat, scheduler = create_system()

    dog.add_task(Task("Walk", "08:00", date.today()))
    cat.add_task(Task("Feeding", "09:00", date.today()))

    results = scheduler.filter_tasks(pet_name="Mochi")

    assert len(results) == 1
    assert results[0][0] is dog
    assert results[0][1].description == "Walk"


def test_daily_recurrence():
    """Verify that daily tasks repeat the following day."""
    owner, dog, cat, scheduler = create_system()
    today = date.today()

    task = Task(
        "Walk", "08:00", today,
        frequency="Daily"
    )

    dog.add_task(task)
    scheduler.mark_task_complete(dog, task)

    assert task.completed is True
    assert len(dog.tasks) == 2
    assert dog.tasks[1].due_date == today + timedelta(days=1)
    assert dog.tasks[1].completed is False


def test_weekly_recurrence():
    """Verify that weekly tasks repeat after seven days."""
    owner, dog, cat, scheduler = create_system()
    today = date.today()

    task = Task(
        "Grooming", "10:00", today,
        frequency="Weekly"
    )

    dog.add_task(task)
    scheduler.mark_task_complete(dog, task)

    assert len(dog.tasks) == 2
    assert dog.tasks[1].due_date == today + timedelta(weeks=1)
    assert dog.tasks[1].completed is False


def test_duplicate_recurrence():
    """Verify that repeated completion creates no duplicates."""
    owner, dog, cat, scheduler = create_system()

    task = Task(
        "Feeding", "09:00", date.today(),
        frequency="Daily"
    )

    dog.add_task(task)

    scheduler.mark_task_complete(dog, task)
    scheduler.mark_task_complete(dog, task)

    assert len(dog.tasks) == 2


def test_conflict_detection():
    """Verify that overlapping tasks produce a warning."""
    owner, dog, cat, scheduler = create_system()
    today = date.today()

    dog.add_task(Task("Walk", "08:00", today, 30))
    cat.add_task(Task("Feeding", "08:15", today, 15))

    conflicts = scheduler.detect_conflicts()

    assert len(conflicts) == 1
    assert "Walk" in conflicts[0]
    assert "Feeding" in conflicts[0]


def test_adjacent_tasks():
    """Verify that consecutive tasks do not conflict."""
    owner, dog, cat, scheduler = create_system()
    today = date.today()

    dog.add_task(Task("Walk", "08:00", today, 30))
    cat.add_task(Task("Feeding", "08:30", today, 15))

    assert scheduler.detect_conflicts() == []


def test_time_budget():
    """Verify that the schedule respects available time."""
    owner, dog, cat, scheduler = create_system(30)
    today = date.today()

    dog.add_task(Task("Walk", "08:00", today, 30))
    cat.add_task(Task("Playtime", "10:00", today, 20))

    schedule = scheduler.generate_schedule()

    total = sum(
        task.duration_minutes for pet, task in schedule
    )

    assert total <= owner.available_minutes
    assert len(schedule) == 1


def test_priority_scheduling():
    """Verify that important tasks are scheduled first."""
    owner, dog, cat, scheduler = create_system(30)
    today = date.today()

    dog.add_task(
        Task("Playtime", "08:00", today, 30, "low")
    )

    cat.add_task(
        Task("Medication", "09:00", today, 30, "high")
    )

    schedule = scheduler.generate_schedule()

    assert len(schedule) == 1
    assert schedule[0][1].description == "Medication"


def test_owner_preferences():
    """Verify preference-based tie breaking."""
    owner, dog, cat, scheduler = create_system(30)
    owner.preferences = "walk"
    today = date.today()

    dog.add_task(
        Task("Playtime", "08:00", today, 30, "medium")
    )

    dog.add_task(
        Task("Morning walk", "09:00", today, 30, "medium")
    )

    schedule = scheduler.generate_schedule()

    assert len(schedule) == 1
    assert schedule[0][1].description == "Morning walk"


def test_empty_schedule():
    """Verify that an empty system returns an empty schedule."""
    owner, dog, cat, scheduler = create_system()

    assert scheduler.generate_schedule() == []
    assert scheduler.detect_conflicts() == []


def test_completed_task_exclusion():
    """Verify that completed tasks are not scheduled again."""
    owner, dog, cat, scheduler = create_system()

    task = Task("Walk", "08:00", date.today())

    dog.add_task(task)
    scheduler.mark_task_complete(dog, task)

    assert scheduler.generate_schedule() == []
    assert len(scheduler.filter_tasks(completed=True)) == 1


def test_future_task_exclusion():
    """Verify that future tasks are not scheduled today."""
    owner, dog, cat, scheduler = create_system()

    tomorrow = date.today() + timedelta(days=1)

    dog.add_task(Task("Grooming", "10:00", tomorrow))

    assert scheduler.get_today_tasks() == []
    assert scheduler.generate_schedule() == []


def test_task_editing():
    """Verify that existing task attributes can be modified."""
    owner, dog, cat, scheduler = create_system()

    task = Task("Walk", "08:00", date.today())

    dog.add_task(task)

    dog.edit_task(
        task,
        time="10:00",
        duration_minutes=30,
        priority="high"
    )

    assert task.time == "10:00"
    assert task.duration_minutes == 30
    assert task.priority == "high"
    assert len(dog.tasks) == 1
