
from datetime import date
from pawpal_system import Owner, Pet, Task, Scheduler


def main():
    today = date.today()

    # Create an owner and two pets.
    owner = Owner("Jordan", available_minutes=120)

    dog = Pet("Mochi", "dog")
    cat = Pet("Luna", "cat")

    owner.add_pet(dog)
    owner.add_pet(cat)

    # Create and assign pet care tasks.
    dog.add_task(
        Task("Morning walk", "08:00", today, 30, "high", "Daily")
    )

    dog.add_task(
        Task("Breakfast", "09:00", today, 10, "high", "Daily")
    )

    cat.add_task(
        Task("Medication", "10:00", today, 5, "high", "Daily")
    )

    # Generate the daily schedule.
    scheduler = Scheduler(owner)
    schedule = scheduler.generate_schedule()

    print(f"Today's Schedule for {owner.name}")
    print("-" * 55)

    for pet, task in schedule:
        print(
            f"{task.time} | {pet.name}: {task.description} "
            f"({task.duration_minutes} min) "
            f"[Priority: {task.priority}]"
        )

    total = sum(
        task.duration_minutes for pet, task in schedule
    )

    print("-" * 55)
    print(f"Total scheduled time: {total} minutes")
    print(
        f"Remaining available time: "
        f"{owner.available_minutes - total} minutes"
    )


if __name__ == "__main__":
    main()
