
import streamlit as st
from datetime import date, time

from pawpal_system import Owner, Pet, Task, Scheduler


st.set_page_config(
    page_title="PawPal+",
    page_icon="🐾",
    layout="wide"
)

st.title("🐾 PawPal+")
st.caption("Your intelligent pet care management assistant.")


# Initialize persistent application data.
if "owner" not in st.session_state:
    st.session_state.owner = Owner("Jordan")

if "show_schedule" not in st.session_state:
    st.session_state.show_schedule = False

owner = st.session_state.owner
scheduler = Scheduler(owner)


# Owner settings
st.sidebar.header("👤 Owner Settings")

owner.name = st.sidebar.text_input(
    "Owner name",
    value=owner.name
)

owner.available_minutes = st.sidebar.number_input(
    "Available care time (minutes)",
    min_value=0,
    max_value=1440,
    value=owner.available_minutes
)

owner.preferences = st.sidebar.text_area(
    "Care preferences",
    value=owner.preferences
)


# Overview
st.subheader(f"Welcome, {owner.name}!")

all_tasks = owner.get_all_tasks()

col1, col2, col3 = st.columns(3)

col1.metric("Pets", len(owner.pets))
col2.metric("Total Tasks", len(all_tasks))
col3.metric(
    "Completed Tasks",
    sum(task.completed for pet, task in all_tasks)
)

st.divider()


# Add pets
st.header("🐶 Manage Pets")

with st.form("add_pet_form"):
    pet_name = st.text_input("Pet name")

    species = st.selectbox(
        "Species",
        ["Dog", "Cat", "Bird", "Rabbit", "Other"]
    )

    add_pet = st.form_submit_button("Add Pet")

    if add_pet:
        if not pet_name.strip():
            st.error("Please enter a pet name.")

        elif any(
            pet.name.lower() == pet_name.strip().lower()
            for pet in owner.pets
        ):
            st.error("A pet with that name already exists.")

        else:
            owner.add_pet(
                Pet(pet_name.strip(), species)
            )

            st.rerun()


# Display registered pets
if owner.pets:
    for pet in owner.pets:
        st.write(
            f"🐾 **{pet.name}** — {pet.species} "
            f"({len(pet.tasks)} tasks)"
        )
else:
    st.info("Add your first pet to get started.")


st.divider()


# Schedule pet care tasks
st.header("📋 Manage Tasks")

if owner.pets:
    selected_pet_name = st.selectbox(
        "Select a pet",
        [pet.name for pet in owner.pets],
        key="selected_pet_name"
    )

    # Retrieve the actual pet object from the owner's collection.
    selected_pet = next(
        pet for pet in owner.pets
        if pet.name == selected_pet_name
    )

    with st.form("add_task_form"):
        description = st.text_input("Task description")

        col1, col2 = st.columns(2)

        with col1:
            task_date = st.date_input(
                "Due date",
                value=date.today()
            )

            task_time = st.time_input(
                "Scheduled time",
                value=time(8, 0)
            )

            duration = st.number_input(
                "Duration (minutes)",
                min_value=1,
                max_value=240,
                value=15
            )

        with col2:
            priority = st.selectbox(
                "Priority",
                ["low", "medium", "high"],
                index=1
            )

            frequency = st.selectbox(
                "Frequency",
                ["Once", "Daily", "Weekly"]
            )

        add_task = st.form_submit_button("Add Task")

        if add_task:
            if not description.strip():
                st.error("Please enter a task description.")

            else:
                task = Task(
                    description=description.strip(),
                    time=task_time.strftime("%H:%M"),
                    due_date=task_date,
                    duration_minutes=int(duration),
                    priority=priority,
                    frequency=frequency
                )

                selected_pet.add_task(task)

                # Explicitly preserve the updated owner.
                st.session_state.owner = owner

                st.rerun()

else:
    st.info("You must add a pet before scheduling tasks.")


# Display and complete tasks
st.divider()
st.header("✅ Task Status")

all_tasks = owner.get_all_tasks()

if all_tasks:
    for index, (pet, task) in enumerate(all_tasks):
        col1, col2 = st.columns([4, 1])

        with col1:
            st.write(
                f"**{pet.name}: {task.description}**"
            )

            st.caption(
                f"{task.due_date} | {task.time} | "
                f"{task.duration_minutes} min | "
                f"{task.priority} priority | "
                f"{task.frequency}"
            )

        with col2:
            if task.completed:
                st.success("Completed")

            elif st.button(
                "Complete",
                key=f"complete_{index}"
            ):
                scheduler.mark_task_complete(pet, task)
                st.rerun()

else:
    st.info("No tasks have been scheduled.")


# Generate today's schedule
st.divider()
st.header("📅 Today's Schedule")

if st.button(
    "Generate Schedule",
    type="primary"
):
    st.session_state.show_schedule = True

if st.session_state.show_schedule:
    schedule = scheduler.generate_schedule()

    if schedule:
        rows = []

        for pet, task in schedule:
            rows.append({
                "Time": task.time,
                "Pet": pet.name,
                "Task": task.description,
                "Duration": task.duration_minutes,
                "Priority": task.priority,
                "Frequency": task.frequency
            })

        st.table(rows)

        total_minutes = sum(
            task.duration_minutes
            for pet, task in schedule
        )

        st.success(
            f"Scheduled {total_minutes} minutes of pet care."
        )

        st.caption(
            f"Remaining available time: "
            f"{owner.available_minutes - total_minutes} minutes"
        )

    else:
        st.info(
            "No pending tasks fit today's schedule."
        )


st.divider()
st.caption("PawPal+ | Intelligent Pet Care Management")
