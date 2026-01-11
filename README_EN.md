# Python Foundation

A comprehensive Python learning repository covering fundamental concepts, data structures, object-oriented programming, file handling, databases, and web development.

## Table of Contents

- [Getting Started](#getting-started)
- [Repository Structure](#repository-structure)
- [Topics Covered](#topics-covered)
  - [Data Structures](#data-structures)
  - [Object-Oriented Programming](#object-oriented-programming)
  - [File Handling](#file-handling)
  - [Database Operations](#database-operations)
  - [Asynchronous Programming](#asynchronous-programming)
  - [Static Typing](#static-typing)
  - [Web Development](#web-development)
- [Running Examples](#running-examples)
- [Milestone Projects](#milestone-projects)

## Getting Started

### Prerequisites

- Python 3.14+ installed
- Basic understanding of programming concepts

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd PythonFoundation
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate  # Windows
```

3. For FastAPI project, install dependencies:
```bash
cd FastAPIProject
pip install fastapi uvicorn jinja2 python-multipart
```

## Repository Structure

```
PythonFoundation/
├── data_structures/       # Data structure examples and operations
├── oop/                   # Object-oriented programming concepts
├── files/                 # File I/O operations
├── sqlite/                # Database operations with SQLite
├── coroutine/             # Async/await and coroutines
├── static_typing/         # Type hints and annotations
├── functions/             # Function examples
├── scope/                 # Variable scope demonstrations
├── exceptions/            # Error handling
├── milestone_project_*/   # Practice projects
├── FastAPIProject/        # Web application with FastAPI
└── PythonFoundationPackage/ # Python packaging example
```

## Topics Covered

### Data Structures

**Lists** (`data_structures/list.py`)
```python
students = ["Mg Mg", "Aung Aung", "Ma Ma", "Su Su", "Mya Mya"]
print(students[3])  # Accessing by index
```

**List Comprehensions** (`data_structures/list_comprehenstion.py`)
```python
# Create list of squares for even numbers
number_list = [x * x for x in range(5) if x % 2 == 0]
# Output: [0, 4, 16]
```

**Dictionary Comprehensions** (`data_structures/dictionary_comprehensions.py`)
- Creating dictionaries with compact syntax
- Filtering and transforming data

**Lambda Functions** (`data_structures/lambda.py`)
```python
number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
filtered_list = filter(lambda x: x % 2 == 0, number_list)
print(list(filtered_list))  # [2, 4, 6, 8, 10]
```

**Generators** (`data_structures/generator.py`)
```python
# Memory-efficient iteration over large datasets
large_gen = (x for x in range(1000000))
```

**Other Data Structures:**
- Tuples (`tuple.py`)
- Sets (`sets.py`)
- Stacks (`stack.py`)
- Queues (`queue.py`)
- Typed Arrays (`typed_array.py`)
- Multi-dimensional Lists (`multi_dimentional_list.py`)

**Operations:**
- Accessing items (`accessing_item.py`)
- Adding/removing items (`add_and_remove_item.py`)
- Finding items (`finding_item.py`)
- Sorting (`sorting.py`)
- Looping (`loop_over_list.py`, `looping_dictionaries.py`)
- Unpacking (`unpack.py`, `unpacking_operator.py`)
- Zipping (`zip.py`)
- Swapping variables (`swapping_variable.py`)

### Object-Oriented Programming

**Creating Classes** (`oop/creating_classes.py`)
- Basic class definition
- Instantiation

**Constructor** (`oop/constructor.py`)
- `__init__` method
- Instance initialization

**Inheritance** (`oop/inheritance.py`)
```python
class Human:
    def eat(self):
        print('eat')

    def sleep(self):
        print('sleep')

class Person(Human):
    def play_game(self):
        print('play game')

person = Person()
person.eat()        # Inherited method
person.play_game()  # Own method
```

**Properties** (`oop/properties.py`)
```python
class Product:
    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('Price must be greater than 0')
        self.__price = value
```

**Advanced OOP Concepts:**
- Method Overriding (`method_overriding.py`)
- Multiple Inheritance (`multiple_inheritance.py`)
- Multi-level Inheritance (`multi_level_inhertiant.py`)
- Polymorphism (`polymorphism.py`)
- Duck Typing (`duck_typing.py`)
- Abstract Base Classes (`abc_example.py`)
- Data Classes (`data_class.py`)
- Magic Methods (`magic_method.py`)
- Class vs Instance Methods (`class_method.py`, `class_method_and_instance_method.py`)
- Class and Instance Attributes (`class_and_instance_attributes.py`)
- Private Attributes (`private_attribute.py`, `accessing_private_members.py`)
- Super Call (`super_call.py`)
- Object Class (`object_class.py`)

### File Handling

**Reading and Writing Files** (`files/read_and_write_file.py`)
- Basic file I/O operations
- Context managers (`with` statement)

**CSV Handling** (`files/csv_handling.py`)
```python
import csv

with open("data.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)
```

**JSON Handling** (`files/json_handling.py`)
- Reading JSON files
- Writing JSON data

**Other File Operations:**
- File paths (`filepath.py`)
- Module imports (`math_module.py`)

### Database Operations

**SQLite** (`sqlite/main.py`)
```python
import sqlite3

with sqlite3.connect('example.db') as conn:
    cursor = conn.cursor()

    # Update data
    updateQuery = """
        update users
        set name = ?
        where id = ?
    """
    cursor.execute(updateQuery, ("Su Thitsar", 2))

    # Delete data
    deleteQuery = """
        delete from users
        where id = ?
    """
    cursor.execute(deleteQuery, (1,))

    conn.commit()
```

### Asynchronous Programming

**Coroutines** (`coroutine/main.py`)
```python
import asyncio
import time

# Synchronous approach (blocking)
def make_coffee(id: int):
    print(f"Start Making Coffee {id}")
    time.sleep(1)  # Blocks execution
    print(f"End Making Coffee {id}")

# Asynchronous approach (non-blocking)
async def make_coffee_async(id: int):
    print(f"Start Making Coffee {id}")
    await asyncio.sleep(1)  # Non-blocking
    print(f"End Making Coffee {id}")

async def main_async():
    # Run concurrently - completes in ~1 second instead of 3
    await asyncio.gather(
        make_coffee_async(1),
        make_coffee_async(2),
        make_coffee_async(3)
    )

asyncio.run(main_async())
```

### Static Typing

**Type Hints** (`static_typing/main.py`)
```python
# Basic types
name: str = "Aung Myat Moe"
age: int = 22
is_correct: bool = True

# Collection types
names: list[str] = ["Mg Mg", "Aung Aung", "Ma Ma"]
numbers: list[int] = [1, 2, 3, 4, 5]
tuple_test: tuple[str, int] = ("Mg Mg", 22)
student_grades: dict[str, int] = {
    "Aung Myat Moe": 100,
    "Ma Ma": 90,
}
```

### Web Development

**FastAPI Application** (`FastAPIProject/main.py`)
```python
from fastapi import FastAPI, Request
from starlette.responses import HTMLResponse
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

@app.get("/items/{id}", response_class=HTMLResponse)
async def read_item(request: Request, id: str):
    return templates.TemplateResponse(
        request=request,
        name="item.html",
        context={"id": id, "name": "Mg Mg"}
    )
```

**Running the FastAPI app:**
```bash
cd FastAPIProject
uvicorn main:app --reload
```

Access the application at `http://localhost:8000`

## Running Examples

Each Python file can be run independently:

```bash
# Run a specific example
python data_structures/list.py
python oop/inheritance.py
python files/csv_handling.py

# Run with module syntax
python -m data_structures.lambda
```

## Milestone Projects

### Milestone Project 1
- Basic Python project demonstrating core concepts
- Multiple versions: demo, original, and refactored

### Milestone Project 2: "Roll for the Win" Dice Game
A two-player dice game (Player vs Computer) demonstrating:
- Game loops with `while`
- User input validation
- Exception handling with `try/except`
- Functions with return values
- Random number generation
- Conditional logic

**How to play:**
```bash
python milestone_project_2_dice_game_demo/main.py
```

**Features:**
- Both players start with 50 points
- Bet points and roll two dice
- Higher roll wins the bet
- Game continues until one player reaches 0 points
- Input validation for bets

## Package Structure

**PythonFoundationPackage/**
- Example of Python package organization
- Demonstrates module structure
- Shows proper package initialization

## Learning Path

**Recommended order for beginners:**

1. **Data Structures** - Start with lists, dictionaries, and tuples
2. **Functions** - Learn function definitions and scope
3. **OOP Basics** - Classes, constructors, and methods
4. **File Handling** - Reading and writing files
5. **Error Handling** - Exceptions and try/except
6. **Advanced OOP** - Inheritance, polymorphism, properties
7. **Database Operations** - SQLite basics
8. **Static Typing** - Type hints and annotations
9. **Asynchronous Programming** - Async/await and coroutines
10. **Web Development** - FastAPI basics

## Additional Resources

- Each example file contains inline comments explaining concepts
- Run files to see output and understand behavior
- Modify examples to experiment with different approaches
- Check milestone projects for practical applications

## License

This is an educational repository for learning Python programming fundamentals.
