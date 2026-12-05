# PawPal+ (Module 2 Project)

You are building **PawPal+**, a Streamlit app that helps a pet owner plan care tasks for their pet.

## Scenario

A busy pet owner needs help staying consistent with pet care. They want an assistant that can:

- Track pet care tasks (walks, feeding, meds, enrichment, grooming, etc.)
- Consider constraints (time available, priority, owner preferences)
- Produce a daily plan and explain why it chose that plan

Your job is to design the system first (UML), then implement the logic in Python, then connect it to the Streamlit UI.

## What you will build

Your final app should:

- Let a user enter basic owner + pet info
- Let a user add/edit tasks (duration + priority at minimum)
- Generate a daily schedule/plan based on constraints and priorities
- Display the plan clearly (and ideally explain the reasoning)
- Include tests for the most important scheduling behaviors

## Getting started

### Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Suggested workflow

1. Read the scenario carefully and identify requirements and edge cases.
2. Draft a UML diagram (classes, attributes, methods, relationships).
3. Convert UML into Python class stubs (no logic yet).
4. Implement scheduling logic in small increments.
5. Add tests to verify key behaviors.
6. Connect your logic to the Streamlit UI in `app.py`.
7. Refine UML so it matches what you actually built.

## 🖥️ Sample Output

Today's Schedule for Jordan
-------------------------------------------------------
08:00 | Mochi: Morning walk (30 min) [Priority: high]
09:00 | Mochi: Breakfast (10 min) [Priority: high]
10:00 | Luna: Medication (5 min) [Priority: high]
-------------------------------------------------------
Total scheduled time: 45 minutes
Remaining available time: 75 minutes

## 🧪 Testing PawPal+

The PawPal+ backend includes an automated pytest suite
that verifies core functionality, scheduling algorithms,
and important edge cases.

### Running the Tests

```bash
python -m pytest -v
```

### Test Coverage

- Task creation, editing, and completion
- Chronological task sorting
- Filtering by pet and completion status
- Daily and weekly recurring tasks
- Prevention of duplicate recurring tasks
- Scheduling conflict detection
- Time budget constraints
- Priority-based scheduling
- Owner preference handling
- Empty schedules
- Completed and future task exclusion

### Test Results

======================= test session starts =======================
platform win32 -- Python 3.14.0, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\kayqu\AppData\Local\Python\pythoncore-3.14-64\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\kayqu\ai110-module2show-pawpal-starter
plugins: anyio-4.16.0
collected 16 items                                                 

tests/test_pawpal.py::test_task_completion PASSED            [  6%]
tests/test_pawpal.py::test_task_addition PASSED              [ 12%]
tests/test_pawpal.py::test_sorting PASSED                    [ 18%]
tests/test_pawpal.py::test_filter_by_pet PASSED              [ 25%]
tests/test_pawpal.py::test_daily_recurrence PASSED           [ 31%]
tests/test_pawpal.py::test_weekly_recurrence PASSED          [ 37%]
tests/test_pawpal.py::test_duplicate_recurrence PASSED       [ 43%]
tests/test_pawpal.py::test_conflict_detection PASSED         [ 50%]
tests/test_pawpal.py::test_adjacent_tasks PASSED             [ 56%]
tests/test_pawpal.py::test_time_budget PASSED                [ 62%]
tests/test_pawpal.py::test_priority_scheduling PASSED        [ 68%]
tests/test_pawpal.py::test_owner_preferences PASSED          [ 75%]
tests/test_pawpal.py::test_empty_schedule PASSED             [ 81%]
tests/test_pawpal.py::test_completed_task_exclusion PASSED   [ 87%]
tests/test_pawpal.py::test_future_task_exclusion PASSED      [ 93%]
tests/test_pawpal.py::test_task_editing PASSED               [100%]

======================= 16 passed in 0.12s ========================

### Confidence Level

★★★★☆ (4/5)

All 16 automated tests passed successfully in 0.12 seconds.
The tests verify the core object-oriented functionality,
scheduling algorithms, recurring tasks, conflict detection,
and important edge cases. Additional integration testing
and more complex scheduling scenarios would further
improve confidence in the system.



## 📐 Smarter Scheduling

PawPal+ uses scheduling algorithms to organize pet care
activities while considering real-world constraints.

| Feature | Method(s) | Notes |
|---------|-----------|-------|
| Task sorting | `Scheduler.sort_by_time()` | Sorts tasks chronologically by date and time. |
| Filtering | `Scheduler.filter_tasks()` | Filters tasks by pet name and completion status. |
| Conflict handling | `Scheduler.detect_conflicts()` | Detects overlapping tasks and returns warning messages. |
| Recurring tasks | `Scheduler.mark_task_complete()` | Generates the next occurrence of daily and weekly tasks. |
| Priority scheduling | `Scheduler.generate_schedule()` | Selects tasks based on priority, preferences, available time, and conflicts. |

### Scheduling Strategy

The scheduler uses a greedy algorithm to prioritize
important activities while respecting the owner's
available time. Activities that conflict with selected
tasks or exceed the remaining time budget are excluded
from the recommended schedule.

Recurring tasks automatically generate a new incomplete
task when their current occurrence is completed.



## ✨ Features

- Manage multiple pets under a single owner.
- Create and edit pet care activities.
- Configure task dates, times, durations, priorities,
  and recurrence frequencies.
- Automatically sort activities chronologically.
- Filter activities by pet and completion status.
- Generate daily and weekly recurring tasks.
- Detect overlapping activities and display warnings.
- Generate a prioritized daily schedule within a time budget.
- Use owner preferences to resolve equal-priority choices.
- Track completed and pending activities.
- Preserve application data during Streamlit interactions.
- Verify backend functionality with 16 automated tests.

## 📸 Demo Walkthrough

1. Launch PawPal+ using:

   `python -m streamlit run app.py`

2. Enter the owner's name, available care time, and
   preferred activities in the sidebar.

3. Navigate to the Pets tab and register two pets,
   such as Mochi and Luna.

4. Open the Tasks tab and assign activities to each pet.
   Specify the task's date, time, duration, priority,
   and recurrence frequency.

5. Filter activities by pet or completion status.
   Existing pending tasks can also be edited.

6. Navigate to the Smart Schedule tab and generate
   a recommended daily schedule.

7. Review any conflict warnings and unscheduled tasks.
   Higher-priority activities are selected before
   conflicting lower-priority activities.

8. Review the schedule's total duration and remaining
   available care time.

9. Complete a daily or weekly recurring task and
   observe the automatically generated next occurrence.

## 🏗️ System Architecture

The application separates its presentation layer
from its business logic.

- `app.py`: Streamlit user interface.
- `pawpal_system.py`: Object-oriented backend and
  scheduling algorithms.
- `main.py`: Command-line demonstration.
- `tests/test_pawpal.py`: Automated verification.
- `diagrams/uml_draft.md`: Initial architecture.
- `diagrams/uml_final.md`: Final system architecture.

## ⚠️ Current Limitations

- Application data is stored in Streamlit session state
  rather than a permanent database.
- Greedy scheduling does not guarantee a mathematically
  optimal schedule.
- Owner preferences use simple keyword or phrase matching.
- Automated tests focus on backend functionality rather
  than complete browser-based integration testing.
