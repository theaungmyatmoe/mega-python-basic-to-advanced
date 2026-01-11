# Python Foundation

Python အခြေခံများ၊ Data Structures များ၊ Object-Oriented Programming၊ File Handling၊ Databases နှင့် Web Development တို့ကို လေ့လာနိုင်သော ပြည့်စုံသော Python သင်ကြားရေး Repository ဖြစ်ပါသည်။

## မာတိကာ

- [စတင်အသုံးပြုခြင်း](#စတင်အသုံးပြုခြင်း)
- [Repository ဖွဲ့စည်းပုံ](#repository-ဖွဲ့စည်းပုံ)
- [ပါဝင်သော အကြောင်းအရာများ](#ပါဝင်သော-အကြောင်းအရာများ)
  - [Data Structures](#data-structures)
  - [Object-Oriented Programming](#object-oriented-programming)
  - [File Handling](#file-handling)
  - [Database Operations](#database-operations)
  - [Asynchronous Programming](#asynchronous-programming)
  - [Static Typing](#static-typing)
  - [Web Development](#web-development)
- [ဥပမာများ လည်ပတ်ခြင်း](#ဥပမာများ-လည်ပတ်ခြင်း)
- [Milestone Projects များ](#milestone-projects-များ)

## စတင်အသုံးပြုခြင်း

### လိုအပ်ချက်များ

- Python 3.14+ ထည့်သွင်းထားရမည်
- Programming အခြေခံ အနည်းငယ် သိရှိထားရမည်

### Setup လုပ်ခြင်း

1. Repository ကို Clone လုပ်ပါ:
```bash
git clone <repository-url>
cd PythonFoundation
```

2. Virtual environment ဖန်တီးပြီး အသုံးပြုပါ:
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# သို့မဟုတ်
.venv\Scripts\activate  # Windows
```

3. FastAPI project အတွက် dependencies များထည့်သွင်းပါ:
```bash
cd FastAPIProject
pip install fastapi uvicorn jinja2 python-multipart
```

## Repository ဖွဲ့စည်းပုံ

```
PythonFoundation/
├── data_structures/       # Data structure ဥပမာများနှင့် လုပ်ဆောင်ချက်များ
├── oop/                   # Object-oriented programming အယူအဆများ
├── files/                 # File I/O လုပ်ဆောင်ချက်များ
├── sqlite/                # SQLite ဖြင့် Database လုပ်ဆောင်ချက်များ
├── coroutine/             # Async/await နှင့် coroutines
├── static_typing/         # Type hints နှင့် annotations
├── functions/             # Function ဥပမာများ
├── scope/                 # Variable scope သရုပ်ပြချက်များ
├── exceptions/            # Error handling
├── milestone_project_*/   # လေ့ကျင့်ရေး projects များ
├── FastAPIProject/        # FastAPI ဖြင့် Web application
└── PythonFoundationPackage/ # Python packaging ဥပမာ
```

## ပါဝင်သော အကြောင်းအရာများ

### Data Structures

**Lists** (`data_structures/list.py`)
```python
students = ["Mg Mg", "Aung Aung", "Ma Ma", "Su Su", "Mya Mya"]
print(students[3])  # Index ဖြင့် ရယူခြင်း
```

**List Comprehensions** (`data_structures/list_comprehenstion.py`)
```python
# စုံကိန်းများအတွက် နှစ်ထပ်ကိန်းများပါသော list ဖန်တီးခြင်း
number_list = [x * x for x in range(5) if x % 2 == 0]
# ရလဒ်: [0, 4, 16]
```

**Dictionary Comprehensions** (`data_structures/dictionary_comprehensions.py`)
- ရိုးရှင်းသော syntax ဖြင့် dictionaries များဖန်တီးခြင်း
- Data များကို filter လုပ်ခြင်းနှင့် ပြောင်းလဲခြင်း

**Lambda Functions** (`data_structures/lambda.py`)
```python
number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
filtered_list = filter(lambda x: x % 2 == 0, number_list)
print(list(filtered_list))  # [2, 4, 6, 8, 10]
```

**Generators** (`data_structures/generator.py`)
```python
# ကြီးမားသော datasets များအတွက် memory-efficient iteration
large_gen = (x for x in range(1000000))
```

**အခြား Data Structures များ:**
- Tuples (`tuple.py`)
- Sets (`sets.py`)
- Stacks (`stack.py`)
- Queues (`queue.py`)
- Typed Arrays (`typed_array.py`)
- Multi-dimensional Lists (`multi_dimentional_list.py`)

**လုပ်ဆောင်ချက်များ:**
- Items များ ရယူခြင်း (`accessing_item.py`)
- Items များ ထည့်ခြင်း/ဖယ်ရှားခြင်း (`add_and_remove_item.py`)
- Items များ ရှာဖွေခြင်း (`finding_item.py`)
- စီစဉ်ခြင်း (`sorting.py`)
- Looping (`loop_over_list.py`, `looping_dictionaries.py`)
- Unpacking (`unpack.py`, `unpacking_operator.py`)
- Zipping (`zip.py`)
- Variables များ လဲလှယ်ခြင်း (`swapping_variable.py`)

### Object-Oriented Programming

**Classes ဖန်တီးခြင်း** (`oop/creating_classes.py`)
- အခြေခံ class သတ်မှတ်ခြင်း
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
person.eat()        # အမွေဆက်ခံရရှိသော method
person.play_game()  # မိမိကိုယ်ပိုင် method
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

**အဆင့်မြင့် OOP အယူအဆများ:**
- Method Overriding (`method_overriding.py`)
- Multiple Inheritance (`multiple_inheritance.py`)
- Multi-level Inheritance (`multi_level_inhertiant.py`)
- Polymorphism (`polymorphism.py`)
- Duck Typing (`duck_typing.py`)
- Abstract Base Classes (`abc_example.py`)
- Data Classes (`data_class.py`)
- Magic Methods (`magic_method.py`)
- Class နှင့် Instance Methods (`class_method.py`, `class_method_and_instance_method.py`)
- Class နှင့် Instance Attributes (`class_and_instance_attributes.py`)
- Private Attributes (`private_attribute.py`, `accessing_private_members.py`)
- Super Call (`super_call.py`)
- Object Class (`object_class.py`)

### File Handling

**Files များ ဖတ်ခြင်းနှင့် ရေးခြင်း** (`files/read_and_write_file.py`)
- အခြေခံ file I/O လုပ်ဆောင်ချက်များ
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
- JSON files များ ဖတ်ခြင်း
- JSON data များ ရေးခြင်း

**အခြား File လုပ်ဆောင်ချက်များ:**
- File paths (`filepath.py`)
- Module imports (`math_module.py`)

### Database Operations

**SQLite** (`sqlite/main.py`)
```python
import sqlite3

with sqlite3.connect('example.db') as conn:
    cursor = conn.cursor()

    # Data ကို update လုပ်ခြင်း
    updateQuery = """
        update users
        set name = ?
        where id = ?
    """
    cursor.execute(updateQuery, ("Su Thitsar", 2))

    # Data ကို ဖျက်ခြင်း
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

# Synchronous နည်းလမ်း (blocking)
def make_coffee(id: int):
    print(f"Start Making Coffee {id}")
    time.sleep(1)  # Execution ကို block လုပ်သည်
    print(f"End Making Coffee {id}")

# Asynchronous နည်းလမ်း (non-blocking)
async def make_coffee_async(id: int):
    print(f"Start Making Coffee {id}")
    await asyncio.sleep(1)  # Non-blocking
    print(f"End Making Coffee {id}")

async def main_async():
    # တစ်ပြိုင်နက် လည်ပတ်ခြင်း - 3 စက္ကန့်အစား ~1 စက္ကန့်တွင် ပြီးစီးသည်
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
# အခြေခံ types များ
name: str = "Aung Myat Moe"
age: int = 22
is_correct: bool = True

# Collection types များ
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

**FastAPI app ကို လည်ပတ်ခြင်း:**
```bash
cd FastAPIProject
uvicorn main:app --reload
```

Application ကို `http://localhost:8000` တွင် ဝင်ရောက်ကြည့်ရှုနိုင်ပါသည်

## ဥပမာများ လည်ပတ်ခြင်း

Python file တစ်ခုချိန်းကို သီးခြားလည်ပတ်နိုင်ပါသည်:

```bash
# သီးခြား ဥပမာ လည်ပတ်ခြင်း
python data_structures/list.py
python oop/inheritance.py
python files/csv_handling.py

# Module syntax ဖြင့် လည်ပတ်ခြင်း
python -m data_structures.lambda
```

## Milestone Projects များ

### Milestone Project 1
- Python အခြေခံ အယူအဆများကို သရုပ်ပြသော project
- ဗားရှင်းများစွာ: demo၊ မူရင်းနှင့် refactored

### Milestone Project 2: "Roll for the Win" Dice Game
ကစားသူနှစ်ဦး (ကစားသူ နှင့် ကွန်ပျူတာ) ကြိတ်သီးဂိမ်း၊ အောက်ပါအရာများကို သရုပ်ပြသည်:
- `while` ဖြင့် Game loops
- အသုံးပြုသူ input စစ်ဆေးခြင်း
- `try/except` ဖြင့် Exception handling
- Return values ပါသော Functions
- Random နံပါတ် ထုတ်ခြင်း
- Conditional logic

**ဘယ်လို ကစားရမလဲ:**
```bash
python milestone_project_2_dice_game_demo/main.py
```

**Features များ:**
- ကစားသူနှစ်ဦးစလုံး 50 points ဖြင့် စတင်သည်
- Points များ လောင်းကစားပြီး dice နှစ်လုံး လှိမ့်ခြင်း
- ပိုမိုမြင့်မားသော roll က လောင်းကစားမှုကို အနိုင်ယူသည်
- ကစားသူတစ်ဦး 0 points ရောက်သည်အထိ ဂိမ်းဆက်လက်ကစားသည်
- လောင်းကစားမှုများအတွက် input စစ်ဆေးခြင်း

## Package Structure

**PythonFoundationPackage/**
- Python package ဖွဲ့စည်းမှု ဥပမာ
- Module structure ကို သရုပ်ပြခြင်း
- မှန်ကန်သော package initialization ပြသခြင်း

## သင်ယူမှု လမ်းကြောင်း

**အစပြုသူများအတွက် အကြံပြုထားသော အစဉ်လိုက်:**

1. **Data Structures** - Lists၊ dictionaries နှင့် tuples များဖြင့် စတင်ပါ
2. **Functions** - Function definitions များနှင့် scope ကို လေ့လာပါ
3. **OOP Basics** - Classes၊ constructors နှင့် methods များ
4. **File Handling** - Files များ ဖတ်ခြင်းနှင့် ရေးခြင်း
5. **Error Handling** - Exceptions နှင့် try/except
6. **Advanced OOP** - Inheritance၊ polymorphism၊ properties
7. **Database Operations** - SQLite အခြေခံများ
8. **Static Typing** - Type hints နှင့် annotations
9. **Asynchronous Programming** - Async/await နှင့် coroutines
10. **Web Development** - FastAPI အခြေခံများ

## နောက်ထပ် အရင်းအမြစ်များ

- ဥပမာ file တစ်ခုချင်းစီတွင် အယူအဆများကို ရှင်းပြသော inline comments များပါရှိသည်
- Output များကို ကြည့်ရှုပြီး အပြုအမူကို နားလည်ရန် files များ လည်ပတ်ပါ
- မတူညီသော approach များကို စမ်းသပ်ရန် ဥပမာများကို ပြုပြင်ပါ
- လက်တွေ့ အသုံးချမှုများအတွက် milestone projects များကို စစ်ဆေးပါ

## မှတ်ချက်

ဤ Burmese translation သည် အကောင်းဆုံး ဖြစ်ရန် ကြိုးစားထားပါသည်။ အကယ်၍ မှန်ကန်စွာ ဘာသာပြန်နိုင်ခြင်း မရှိပါက Google Gemini ကို အသုံးပြု၍ ပိုမိုကောင်းမွန်သော ဘာသာပြန်ချက် ရယူနိုင်ပါသည်။

အကူအညီလိုအပ်ပါက:
- [Google Gemini](https://gemini.google.com) တွင် မိမိ၏ စာသားကို paste လုပ်ပြီး Myanmar/Burmese သို့ ဘာသာပြန်ပေးရန် တောင်းဆိုပါ
- Python Myanmar Community များတွင် မေးမြန်းပါ
- Issues section တွင် မေးခွန်းများ တင်ပါ

## License

ဤ Repository သည် Python programming အခြေခံများကို သင်ယူရန်အတွက် ပညာရေးဆိုင်ရာ repository ဖြစ်ပါသည်။
