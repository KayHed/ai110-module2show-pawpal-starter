
# PawPal+ Initial UML Class Diagram

```mermaid
classDiagram
    class Task {
        +str description
        +str time
        +date due_date
        +int duration_minutes
        +str priority
        +str frequency
        +bool completed
        +mark_complete()
    }

    class Pet {
        +str name
        +str species
        +list~Task~ tasks
        +add_task(task)
        +get_tasks()
        +edit_task(task, changes)
    }

    class Owner {
        +str name
        +list~Pet~ pets
        +int available_minutes
        +str preferences
        +add_pet(pet)
        +get_all_tasks()
    }

    class Scheduler {
        +Owner owner
        +get_today_tasks()
        +mark_task_complete(pet, task)
        +generate_schedule()
    }

    Owner "1" *-- "0..*" Pet : owns
    Pet "1" *-- "0..*" Task : contains
    Scheduler --> Owner : manages schedule
```
