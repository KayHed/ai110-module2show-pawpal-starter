# PawPal+ Project Reflection


## 1. System Design

### Core User Actions

1. Add and manage multiple pets under one owner.
2. Create, edit, and schedule pet care tasks based on
   time, duration, priority, and frequency.
3. Generate a daily schedule and mark tasks as completed.

**a. Initial design**

My initial UML design consisted of four main classes:
Owner, Pet, Task, and Scheduler. The Owner class manages
multiple pets, while the Pet class stores information
about each pet and its associated tasks. The Task class
represents individual pet care activities and stores
their scheduling information. The Scheduler class is
responsible for organizing and managing tasks across
all pets.

**b. Design changes**

After reviewing the initial architecture with ChatGPT
and comparing it with the starter project requirements,
I identified several missing attributes and methods.
I expanded the Task class to include duration and
priority, and the Owner class to include available
time and preferences. I also added methods for editing
tasks and generating daily schedules. These changes
allow the system to consider real-world constraints
while maintaining a simple four-class architecture.


## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

The scheduler considers task priority, scheduled time,
duration, completion status, and the owner's available
care time. It prioritizes important activities before
less urgent tasks and uses owner preferences to help
resolve equal-priority choices. The scheduler also
checks for overlapping activities to prevent the owner
from being assigned conflicting tasks. The final
schedule is displayed in chronological order.

**b. Tradeoffs**

I chose a greedy scheduling algorithm that selects
higher-priority tasks first rather than evaluating
every possible combination of activities. This keeps
the implementation simple and understandable, but it
does not guarantee the mathematically optimal schedule.
I also used pairwise conflict detection because a
typical pet owner manages a relatively small number
of daily tasks. These tradeoffs favor readability
and maintainability over unnecessary optimization.

---

## 3. AI Collaboration

**a. How you used AI**

I used ChatGPT throughout the development process to
brainstorm the system architecture, generate UML diagrams,
implement Python classes, develop scheduling algorithms,
and create automated tests. Breaking the project into
individual phases helped keep the development process
organized. The most useful prompts provided specific
requirements and existing code, allowing the AI to
generate solutions that matched the project's architecture.

**b. Judgment and verification**

One example of an AI suggestion that required modification
was the initial Streamlit pet selection implementation.
Although the application appeared functional, manual testing
revealed that newly added tasks were not appearing correctly.
I worked with the AI to revise the implementation so that
the interface selected pets by name and retrieved their
objects directly from the owner's collection. This experience
demonstrated the importance of manually verifying AI-generated
code instead of relying only on automated backend tests.

---

## 4. Testing and Verification

**a. What you tested**

I used pytest to verify the core functionality of the
PawPal+ backend and its scheduling algorithms. The tests
covered task completion, task addition, chronological
sorting, filtering, daily and weekly recurrence, conflict
detection, and scheduling constraints. I also tested
edge cases such as empty schedules, repeated task
completion, and future tasks. These tests were important
because they allowed me to verify the business logic
independently of the Streamlit interface.

**b. Confidence**

I am confident in the core functionality of the scheduler
because its major behaviors are covered by automated tests.
However, passing tests does not guarantee that every possible
scenario has been considered. Given more time, I would test
larger schedules, tasks that cross midnight, invalid task
attributes, and more complicated scheduling constraints.
I would also implement automated integration tests for the
Streamlit interface.

---

## 5. Reflection

**a. What went well**

I am most satisfied with the modular architecture and
the implementation of the intelligent scheduling system.
The project began with a UML diagram and gradually
developed into a working application with a backend,
interactive user interface, and automated test suite.
All 16 automated tests passed successfully, demonstrating
that the main scheduling behaviors worked as intended.

**b. What you would improve**

In a future iteration, I would implement permanent data
storage using a database so that users could retain their
pets and schedules between sessions. I would also add
notifications for upcoming activities, automated integration
tests, and more advanced scheduling algorithms capable of
evaluating alternative task arrangements.

**c. Key takeaway**

This project taught me that effective software development
requires thoughtful architecture, incremental implementation,
and continuous verification. AI can significantly accelerate
development, but the human developer remains responsible
for evaluating design decisions, testing functionality,
and ensuring that the final system meets its requirements.
Working as the lead architect means guiding the AI rather
than simply accepting everything it produces.