# Next Project: Task Manager CLI

## Project Overview
Build a command-line task manager application that will teach you file I/O, data persistence, and object-oriented programming.

---

## Project Phases

### Phase 1: Basic Task Manager (Start Here!)
**Goal:** Add, list, and complete tasks (stored in memory only)

**Features:**
- Add a task with description
- View all tasks
- Mark tasks as complete
- Delete tasks
- Exit program

**Skills Learned:**
- Lists and dictionaries
- User input and menus
- Basic CRUD operations

**Estimated Time:** 2-3 hours

### Phase 2: Data Persistence
**Goal:** Save tasks to a file so they persist between runs

**Features:**
- Save tasks to JSON file
- Load tasks on startup
- Handle missing/corrupt files

**Skills Learned:**
- File I/O (reading/writing files)
- JSON serialization
- Error handling for files

**Estimated Time:** 2-4 hours

### Phase 3: Enhanced Features
**Goal:** Add categories, priorities, and due dates

**Features:**
- Task categories (Work, Personal, Shopping, etc.)
- Priority levels (High, Medium, Low)
- Due dates
- Filter/search tasks

**Skills Learned:**
- Date/time handling
- List comprehensions
- Data filtering

**Estimated Time:** 3-5 hours

### Phase 4: Object-Oriented Refactor
**Goal:** Refactor using classes

**Features:**
- Task class
- TaskManager class
- Better code organization

**Skills Learned:**
- Object-Oriented Programming
- Class design
- Encapsulation

**Estimated Time:** 3-4 hours

---

## Starter Code Template

Here's a skeleton to get you started:

```python
"""
Task Manager CLI
A simple command-line task manager application.
"""

def main():
    """Main program loop."""
    tasks = []  # Start with empty list

    print("Welcome to Task Manager!")

    while True:
        print("\n" + "="*40)
        print("TASK MANAGER MENU")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        print("="*40)

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def add_task(tasks):
    """Add a new task to the list."""
    # TODO: Implement this
    # 1. Ask user for task description
    # 2. Create a task dictionary with 'description' and 'completed' keys
    # 3. Add to tasks list
    # 4. Print confirmation
    pass


def view_tasks(tasks):
    """Display all tasks."""
    # TODO: Implement this
    # 1. Check if tasks list is empty
    # 2. Loop through tasks and print each one
    # 3. Show index number, description, and status
    pass


def complete_task(tasks):
    """Mark a task as complete."""
    # TODO: Implement this
    # 1. Show all tasks
    # 2. Ask which task to complete
    # 3. Mark it as complete
    # 4. Print confirmation
    pass


def delete_task(tasks):
    """Delete a task from the list."""
    # TODO: Implement this
    # 1. Show all tasks
    # 2. Ask which task to delete
    # 3. Remove it from list
    # 4. Print confirmation
    pass


if __name__ == "__main__":
    main()
```

---

## Implementation Tips

### Task Data Structure (Phase 1)
```python
# Each task is a dictionary:
task = {
    'description': 'Buy groceries',
    'completed': False
}

# Tasks list:
tasks = [
    {'description': 'Buy groceries', 'completed': False},
    {'description': 'Walk dog', 'completed': True},
]
```

### Saving to JSON (Phase 2)
```python
import json

def save_tasks(tasks, filename='tasks.json'):
    """Save tasks to a JSON file."""
    with open(filename, 'w') as file:
        json.dump(tasks, file, indent=2)

def load_tasks(filename='tasks.json'):
    """Load tasks from a JSON file."""
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []  # Return empty list if file doesn't exist
```

### Adding Due Dates (Phase 3)
```python
from datetime import datetime

task = {
    'description': 'Submit report',
    'completed': False,
    'due_date': '2025-10-25',  # Store as string
    'priority': 'High',
    'category': 'Work'
}

# To work with dates:
due = datetime.strptime(task['due_date'], '%Y-%m-%d')
today = datetime.now()
days_left = (due - today).days
```

### Using Classes (Phase 4)
```python
class Task:
    """Represents a single task."""

    def __init__(self, description, priority='Medium', category='General'):
        self.description = description
        self.completed = False
        self.priority = priority
        self.category = category
        self.created_at = datetime.now()

    def mark_complete(self):
        """Mark this task as complete."""
        self.completed = True

    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            'description': self.description,
            'completed': self.completed,
            'priority': self.priority,
            'category': self.category
        }

class TaskManager:
    """Manages a collection of tasks."""

    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def add_task(self, description, priority='Medium', category='General'):
        """Add a new task."""
        task = Task(description, priority, category)
        self.tasks.append(task)
        self.save_tasks()

    def save_tasks(self):
        """Save tasks to file."""
        # Implementation here
        pass

    def load_tasks(self):
        """Load tasks from file."""
        # Implementation here
        pass
```

---

## Challenge Features (After Phase 4)

Once you complete the basic version, try adding:

1. **Recurring Tasks:** Tasks that repeat daily/weekly
2. **Task Editing:** Modify existing task descriptions
3. **Export to CSV:** Export tasks to spreadsheet
4. **Color Coding:** Use colored text for priorities (requires `colorama` library)
5. **Command Arguments:** Use `argparse` for commands like `task add "Buy milk"`
6. **Task Statistics:** Show completion rate, overdue tasks, etc.

---

## Testing Your Code

### Manual Testing Checklist
- [ ] Can add tasks
- [ ] Can view empty task list
- [ ] Can view tasks with items
- [ ] Can complete a task
- [ ] Can delete a task
- [ ] Invalid menu choices handled
- [ ] Tasks save to file
- [ ] Tasks load on restart
- [ ] Missing file handled gracefully
- [ ] Invalid task numbers handled

### Example Test Session
```
$ python task_manager.py
Welcome to Task Manager!

MENU
1. Add Task
> 1
Enter task: Buy groceries
Task added!

> 2
Tasks:
1. [ ] Buy groceries

> 3
Enter task number to complete: 1
Task completed!

> 2
Tasks:
1. [X] Buy groceries
```

---

## Common Pitfalls to Avoid

1. **Not validating input:** Always check if user input is valid (numbers in range, etc.)
2. **Not handling file errors:** File might not exist, might be corrupt, etc.
3. **Hardcoding values:** Use constants for things like filenames
4. **Forgetting to save:** Save after every modification
5. **Complex all at once:** Build incrementally, test each feature

---

## Success Criteria

You'll know you're ready for the next project when you:
- ✅ Complete all 4 phases
- ✅ Add at least 2 challenge features
- ✅ Write docstrings for all functions
- ✅ Handle all error cases gracefully
- ✅ Code is organized and readable
- ✅ You can explain how every part works

---

## What Comes After?

Once you finish the Task Manager, you'll be ready for:
1. **Web Development:** Flask/Django basics
2. **API Integration:** Weather app, GitHub stats viewer
3. **Data Analysis:** CSV/Excel processing with pandas
4. **Automation:** Web scraping, file automation scripts

---

## Resources

### Documentation
- [Python JSON Module](https://docs.python.org/3/library/json.html)
- [Python datetime Module](https://docs.python.org/3/library/datetime.html)
- [Python File I/O](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)

### Tutorials
- [Real Python - File Handling](https://realpython.com/read-write-files-python/)
- [Real Python - Working with JSON](https://realpython.com/python-json/)
- [Python OOP Tutorial](https://realpython.com/python3-object-oriented-programming/)

### Libraries You Might Use
- `json`: Built-in, for saving/loading data
- `datetime`: Built-in, for dates and times
- `argparse`: Built-in, for command-line arguments (advanced)
- `colorama`: External, for colored terminal text (optional)

---

Good luck! Start with Phase 1 and build from there. Remember: working code that does one thing well is better than broken code that tries to do everything.
