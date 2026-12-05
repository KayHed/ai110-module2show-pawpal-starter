
from datetime import date
from pawpal_system import Owner, Pet, Task, Scheduler


def main():
    today = date.today()

    owner = Owner(
        "Jordan",
        available_minutes=120
    )

    dog = Pet("Mochi", "Dog")
    cat = Pet("Luna", "Cat")

    owner.add_pet(dog)
    owner.add_pet(cat)

    # Intentionally add tasks out of chronological order.

    dog.add_task(
        Task("Breakfast", "09:00", today,
             10, "high", "Daily")
    )

    walk = Task(
        "Morning walk", "08:00", today,
        30, "high", "Daily"
    )

    dog.add_task(walk)

    cat.add_task(
        Task("Playtime", "14:00", today,
             20, "medium", "Daily")
    )

    cat.add_task(
        Task("Medication", "10:00", today,
             5, "high", "Daily")
    )

    # Deliberately create a scheduling conflict.
    cat.add_task(
        Task("Grooming", "08:00", today,
             30, "low", "Weekly")
    )

    scheduler = Scheduler(owner)

    print("\n=== PAWPAL+ SMART SCHEDULER ===")

    # Demonstrate chronological sorting.
    print("\n--- Sorted Tasks ---")

    for pet, task in scheduler.sort_by_time():
        print(
            f"{task.time} | {pet.name}: "
            f"{task.description}"
        )

    # Demonstrate filtering.
    print("\n--- Tasks for Mochi ---")

    for pet, task in scheduler.filter_tasks(
        pet_name="Mochi"
    ):
        print(f"{pet.name}: {task.description}")

    # Demonstrate conflict detection.
    print("\n--- Scheduling Conflicts ---")

    conflicts = scheduler.detect_conflicts()

    if conflicts:
        for warning in conflicts:
            print(warning)
    else:
        print("No conflicts detected.")

    # Generate the prioritized daily schedule.
    print("\n--- Recommended Daily Schedule ---")

    schedule = scheduler.generate_schedule()

    for pet, task in schedule:
        print(
            f"{task.time} | {pet.name}: "
            f"{task.description} "
            f"({task.duration_minutes} min) "
            f"[{task.priority} priority]"
        )

    total = sum(
        task.duration_minutes
        for pet, task in schedule
    )

    print(f"\nTotal scheduled time: {total} minutes")

    print(
        f"Remaining available time: "
        f"{owner.available_minutes - total} minutes"
    )

    # Demonstrate recurring task generation.
    print("\n--- Recurring Task Demonstration ---")

    scheduler.mark_task_complete(dog, walk)

    print(f"Completed: {walk.description}")

    for task in dog.get_tasks():
        if task.due_date > today:
            print(
                f"Next occurrence: {task.description} "
                f"on {task.due_date} at {task.time}"
            )

    # Demonstrate completion filtering.
    print("\n--- Completed Tasks ---")

    for pet, task in scheduler.filter_tasks(
        completed=True
    ):
        print(f"{pet.name}: {task.description}")

    print("\n=== DEMONSTRATION COMPLETE ===")


if __name__ == "__main__":
    main()
