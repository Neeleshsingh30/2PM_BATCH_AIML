# Python Modules and Packages --- Beginner to Intermediate 

## 1. Module kya hota hai?

Python mein **module ek `.py` file hoti hai** jisme functions, variables
aur classes likhe hote hain. Is file ko doosri Python file mein import
karke reuse kar sakte hain.

### Module ki zaroorat kyun hoti hai?

-   Code ko alag-alag files mein organize karne ke liye.
-   Ek hi code ko multiple programs mein reuse karne ke liye.
-   Large project ko manageable banane ke liye.
-   Code duplication kam karne ke liye.

Example: `calculator.py` naam ki file banayein:

``` python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

Ab `main.py` file mein use karein:

``` python
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
```

Output:

``` text
15
5
```

`import calculator` module ko load karta hai. `calculator.add()` se us
module ka function call hota hai.

------------------------------------------------------------------------

## 2. Python ke Built-in Modules

Python ke saath kai useful modules pehle se available hote hain. Inhe
generally install karne ki zaroorat nahi hoti; bas import karna hota
hai.

## 2.1 `datetime` module

`datetime` module date aur time ke saath kaam karne ke liye use hota
hai. Jaise current date, current time, date difference aur date
formatting.

### Current date aur time

``` python
import datetime

current_date = datetime.date.today()
current_time = datetime.datetime.now()

print("Date:", current_date)
print("Date and Time:", current_time)
```

Possible output:

``` text
Date: 2026-12-17
Date and Time: 2026-12-17 12:30:15.123456
```

Output aapke system ke current date aur time ke according change hoga.

### Specific date create karna

``` python
import datetime

dob = datetime.date(2000, 5, 15)

print(dob)
print("Year:", dob.year)
print("Month:", dob.month)
print("Day:", dob.day)
```

Output:

``` text
2000-05-15
Year: 2000
Month: 5
Day: 15
```

### Date formatting using `strftime()`

`strftime()` date/time ko required string format mein convert karta hai.

``` python
from datetime import datetime

now = datetime.now()

print(now.strftime("%d-%m-%Y"))
print(now.strftime("%d %B %Y"))
print(now.strftime("%I:%M %p"))
```

Common format codes:

  Code   Meaning            Example
  ------ ------------------ ------------
  `%d`   Day                `17`
  `%m`   Month number       `12`
  `%Y`   Four-digit year    `2026`
  `%y`   Two-digit year     `26`
  `%B`   Full month name    `December`
  `%b`   Short month name   `Dec`
  `%H`   Hour (24-hour)     `14`
  `%I`   Hour (12-hour)     `02`
  `%M`   Minute             `30`
  `%S`   Second             `15`
  `%p`   AM/PM              `PM`

### String ko date mein convert karna using `strptime()`

``` python
from datetime import datetime

date_string = "17-12-2026"

converted_date = datetime.strptime(date_string, "%d-%m-%Y")

print(converted_date)
print(type(converted_date))
```

Output:

``` text
2026-12-17 00:00:00
<class 'datetime.datetime'>
```

**Difference yaad rakhein:**

-   `strftime()` --- date/time object ko string banata hai.
-   `strptime()` --- formatted string ko date/time object banata hai.

### Do dates ke beech difference

``` python
from datetime import date

date1 = date(2026, 12, 17)
date2 = date(2026, 12, 25)

difference = date2 - date1

print(difference.days)
```

Output:

``` text
8
```

`date2 - date1` ka result `timedelta` object hota hai.

------------------------------------------------------------------------

## 2.2 `time` module

`time` module system time, delays aur execution timing ke liye use hota
hai.

### Current timestamp

``` python
import time

print(time.time())
```

`time.time()` Unix timestamp return karta hai. Yeh 1 January 1970 UTC se
lekar ab tak ke seconds ko represent karta hai.

### Program ko pause karna using `sleep()`

``` python
import time

print("Start")

time.sleep(3)

print("End")
```

`time.sleep(3)` program ko approximately 3 seconds ke liye pause karega.

### Formatted current time

``` python
import time

current_time = time.localtime()

print(time.strftime("%d-%m-%Y %H:%M:%S", current_time))
```

### Code execution time measure karna

``` python
import time

start = time.perf_counter()

total = 0
for number in range(1_000_000):
    total += number

end = time.perf_counter()

print("Execution time:", end - start, "seconds")
```

`perf_counter()` short-duration performance measurement ke liye useful
hai.

**`datetime` aur `time` mein difference:**

-   `datetime`: Dates, calendar calculations aur readable date/time
    objects ke liye.
-   `time`: Timestamp, delay aur performance timing jaise tasks ke liye.

------------------------------------------------------------------------

## 2.3 `math` module

`math` module mathematical operations aur functions provide karta hai.

``` python
import math

print(math.sqrt(25))   # Square root
print(math.pow(2, 3))  # 2 ki power 3
print(math.factorial(5))
print(math.ceil(4.2))
print(math.floor(4.8))
```

Output:

``` text
5.0
8.0
120
5
4
```

### Important math functions

  -------------------------------------------------------------------------------
  Function              Meaning           Example               Result
  --------------------- ----------------- --------------------- -----------------
  `math.sqrt(x)`        Square root       `math.sqrt(36)`       `6.0`

  `math.pow(x, y)`      Power             `math.pow(2, 3)`      `8.0`

  `math.factorial(x)`   Factorial         `math.factorial(5)`   `120`

  `math.ceil(x)`        Next integer ki   `math.ceil(4.2)`      `5`
                        taraf round up                          

  `math.floor(x)`       Neeche wale       `math.floor(4.8)`     `4`
                        integer ki taraf                        
                        round down                              

  `math.fabs(x)`        Absolute float    `math.fabs(-10)`      `10.0`
                        value                                   

  `math.gcd(a, b)`      Greatest common   `math.gcd(12, 18)`    `6`
                        divisor                                 
  -------------------------------------------------------------------------------

### `pi` aur `e` constants

``` python
import math

radius = 5

area = math.pi * radius ** 2

print("Area:", area)
print("Value of e:", math.e)
```

### `round()` aur `math.ceil()` / `math.floor()` ka difference

``` python
import math

number = 4.6

print(round(number))     # 5
print(math.ceil(number)) # 5
print(math.floor(number))# 4
```

`round()` nearest value ke according round karta hai. `ceil()` hamesha
upper integer aur `floor()` lower integer deta hai.

------------------------------------------------------------------------

## 2.4 `random` module

`random` module random values generate karne ke liye use hota hai.
Examples: games, simulations, random sampling aur test data generation.

### Random integer using `randint()`

``` python
import random

number = random.randint(1, 10)

print(number)
```

`randint(1, 10)` mein 1 aur 10 dono included hote hain.

### Random decimal using `random()`

``` python
import random

number = random.random()

print(number)
```

Yeh `0.0` se lekar `1.0` se chhoti value deta hai.

### Random choice using `choice()`

``` python
import random

colors = ["Red", "Green", "Blue", "Yellow"]

selected_color = random.choice(colors)

print(selected_color)
```

### Multiple random items using `sample()`

``` python
import random

numbers = [10, 20, 30, 40, 50, 60]

selected = random.sample(numbers, 3)

print(selected)
```

`sample()` unique positions se items select karta hai, isliye selected
values repeat nahi hoti.

### List shuffle karna

``` python
import random

names = ["Aman", "Riya", "Karan", "Neha"]

random.shuffle(names)

print(names)
```

`shuffle()` original list ko in-place modify karta hai.

### Same random result using `seed()`

``` python
import random

random.seed(10)

print(random.randint(1, 100))
print(random.randint(1, 100))
```

Same Python random generator setup aur same seed se sequence
reproducible hoti hai. Testing aur demonstrations mein useful hai.

**Important:** Python ka `random` module passwords, OTPs ya security
tokens ke liye suitable nahi hai. Security-related random values ke liye
`secrets` module use karein.

------------------------------------------------------------------------

## 2.5 `uuid` module

UUID ka full form **Universally Unique Identifier** hai. UUID ek
identifier hota hai jiska use records, files, users ya transactions ko
unique ID dene ke liye kiya ja sakta hai.

``` python
import uuid

unique_id = uuid.uuid4()

print(unique_id)
print(type(unique_id))
```

Example output:

``` text
550e8400-e29b-41d4-a716-446655440000
<class 'uuid.UUID'>
```

Actual output har run par usually different hoga.

### UUID ko string mein convert karna

``` python
import uuid

user_id = str(uuid.uuid4())

print(user_id)
print(type(user_id))
```

### UUID ko database record ke liye use karna

``` python
import uuid

users = []

user = {
    "id": str(uuid.uuid4()),
    "name": "Aman",
    "email": "aman@example.com"
}

users.append(user)

print(users)
```

### Common UUID functions

-   `uuid.uuid1()` --- time aur host-related information par based UUID
    banata hai.
-   `uuid.uuid4()` --- random UUID banata hai; general-purpose IDs ke
    liye commonly used.
-   `uuid.uuid3()` --- namespace aur name se MD5-based UUID banata hai.
-   `uuid.uuid5()` --- namespace aur name se SHA-1-based UUID banata
    hai.

`uuid4()` ko general unique identifier ke liye prefer kiya ja sakta hai.
UUID collision practically bahut unlikely hota hai, lekin UUID ko
authentication secret ya password ka replacement na samjhein.

------------------------------------------------------------------------

## 3. Higher Order Functions

Higher-order function aisa function hota hai jo:

1.  Kisi doosre function ko argument ke roop mein accept kare, ya
2.  Ek function return kare.

Python mein functions first-class objects hote hain. Iska matlab
functions ko variables mein store, doosre functions ko pass aur return
kiya ja sakta hai.

Example:

``` python
def greet(name):
    return "Hello " + name

def execute_function(func, value):
    return func(value)

result = execute_function(greet, "Aman")

print(result)
```

Output:

``` text
Hello Aman
```

Yahan `execute_function()` ek higher-order function hai, kyunki yeh
`func` naam ka function argument accept karta hai.

## 3.1 `sorted()`

`sorted()` kisi iterable ke elements ko sort karke **new list** return
karta hai. Original iterable ko modify nahi karta.

``` python
numbers = [50, 10, 40, 20, 30]

result = sorted(numbers)

print(result)
print(numbers)
```

Output:

``` text
[10, 20, 30, 40, 50]
[50, 10, 40, 20, 30]
```

### Descending order

``` python
numbers = [50, 10, 40, 20, 30]

print(sorted(numbers, reverse=True))
```

Output:

``` text
[50, 40, 30, 20, 10]
```

### `key` parameter

`key` decide karta hai ki sorting kis value ke basis par hogi.

``` python
names = ["Aman", "Christopher", "Riya", "Neha"]

result = sorted(names, key=len)

print(result)
```

Output:

``` text
['Aman', 'Riya', 'Neha', 'Christopher']
```

Yahan `len` function har name ki length ke basis par sorting kar raha
hai.

### Dictionary records ko sort karna

``` python
products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500}
]

result = sorted(products, key=lambda item: item["price"])

print(result)
```

`lambda` ek short anonymous function hota hai.
`lambda item: item["price"]` har dictionary ka price return karta hai.

------------------------------------------------------------------------

## 3.2 `map()`

`map()` kisi function ko iterable ke har element par apply karta hai.
Yeh `map` object return karta hai, jise list mein convert karke values
dekhi ja sakti hain.

Syntax:

``` python
map(function, iterable)
```

### Example: Numbers ka square

``` python
numbers = [1, 2, 3, 4, 5]

def square(number):
    return number ** 2

result = map(square, numbers)

print(list(result))
```

Output:

``` text
[1, 4, 9, 16, 25]
```

### Lambda ke saath

``` python
numbers = [1, 2, 3, 4, 5]

result = map(lambda x: x * 2, numbers)

print(list(result))
```

Output:

``` text
[2, 4, 6, 8, 10]
```

### Strings ko uppercase mein convert karna

``` python
names = ["aman", "riya", "neha"]

result = map(str.upper, names)

print(list(result))
```

Output:

``` text
['AMAN', 'RIYA', 'NEHA']
```

------------------------------------------------------------------------

## 3.3 `filter()`

`filter()` iterable ke elements mein se sirf un elements ko select karta
hai jinke liye given function `True` return karta hai.

Syntax:

``` python
filter(function, iterable)
```

### Example: Even numbers filter karna

``` python
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

def is_even(number):
    return number % 2 == 0

result = filter(is_even, numbers)

print(list(result))
```

Output:

``` text
[2, 4, 6, 8]
```

### Lambda ke saath

``` python
numbers = [10, 15, 20, 25, 30, 35]

result = filter(lambda x: x > 20, numbers)

print(list(result))
```

Output:

``` text
[25, 30, 35]
```

### Empty values remove karna

``` python
values = ["Aman", "", "Riya", None, "Neha", 0]

result = filter(None, values)

print(list(result))
```

Output:

``` text
['Aman', 'Riya', 'Neha']
```

`filter(None, iterable)` false-like values jaise `None`, `0`, `False`
aur empty string ko remove karta hai.

------------------------------------------------------------------------

## 3.4 `reduce()`

`reduce()` iterable ke elements ko repeatedly combine karke ek final
value produce karta hai.

`reduce()` ko `functools` module se import karna padta hai.

Syntax:

``` python
from functools import reduce

reduce(function, iterable)
```

### Example: List ka sum

``` python
from functools import reduce

numbers = [10, 20, 30, 40]

result = reduce(lambda a, b: a + b, numbers)

print(result)
```

Output:

``` text
100
```

### Reduce ka internal flow

List: `[10, 20, 30, 40]`

  Step   Operation     Result
  ------ ----------- --------
  1      `10 + 20`         30
  2      `30 + 30`         60
  3      `60 + 40`        100

Har step ka result next step mein accumulator ki tarah use hota hai.

### Example: Maximum number find karna

``` python
from functools import reduce

numbers = [45, 12, 89, 34, 67]

maximum = reduce(
    lambda a, b: a if a > b else b,
    numbers
)

print(maximum)
```

Output:

``` text
89
```

### Initial value (`initializer`) ke saath

``` python
from functools import reduce

numbers = [1, 2, 3, 4]

result = reduce(lambda a, b: a + b, numbers, 100)

print(result)
```

Output:

``` text
110
```

Yahan calculation `100` se start hoti hai: `100 + 1 + 2 + 3 + 4`.

### `map()`, `filter()` aur `reduce()` mein difference

  -----------------------------------------------------------------------
  Function                Kaam                    Typical result
  ----------------------- ----------------------- -----------------------
  `map()`                 Har element ko          Transformed iterable
                          transform karta hai     

  `filter()`              Condition ke basis par  Selected iterable
                          elements select karta   
                          hai                     

  `reduce()`              Elements ko combine     Single final value
                          karta hai               

  `sorted()`              Elements ko order mein  New sorted list
                          arrange karta hai       
  -----------------------------------------------------------------------

### Combined example

``` python
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Step 1: Even numbers select karo
even_numbers = filter(lambda x: x % 2 == 0, numbers)

# Step 2: Har even number ka square karo
squares = map(lambda x: x ** 2, even_numbers)

# Step 3: Sab squares ka sum nikalo
total = reduce(lambda a, b: a + b, squares)

print(total)
```

Output:

``` text
220
```

Calculation: `2² + 4² + 6² + 8² + 10² = 220`.

**Note:** `map()` aur `filter()` iterators return karte hain. `reduce()`
values ko consume karta hai. Isliye same iterator ko dobara use karne
par values available na bhi hon.

------------------------------------------------------------------------

## 4. Creating, Importing and Renaming Modules

Ab apna custom module create karte hain.

### Step 1: File structure

``` text
project/
│
├── main.py
└── calculation.py
```

### Step 2: `calculation.py`

``` python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

pi_value = 3.14159
```

### Step 3: `main.py`

``` python
import calculation

print(calculation.add(10, 20))
print(calculation.multiply(5, 4))
print(calculation.pi_value)
```

Output:

``` text
30
20
3.14159
```

### Module ke specific function ko import karna

``` python
from calculation import add

print(add(10, 20))
```

Ab `calculation.add()` likhne ki zaroorat nahi hai, kyunki `add`
directly import ho gaya.

### Multiple functions import karna

``` python
from calculation import add, multiply

print(add(5, 5))
print(multiply(5, 5))
```

### Module ko rename karna using `as`

``` python
import calculation as calc

print(calc.add(10, 20))
```

Yahan `calculation` module ko short name `calc` diya gaya hai.

### Function ko rename karna

``` python
from calculation import multiply as mul

print(mul(4, 5))
```

### Sab kuch import karna using `*`

``` python
from calculation import *

print(add(10, 20))
print(multiply(2, 3))
```

`from module import *` generally avoid karna chahiye, kyunki isse names
ka conflict ho sakta hai aur code mein function ka source clear nahi
rehta.

------------------------------------------------------------------------

## 5. `__name__` with `__main__`

Python har module ko ek special variable `__name__` deta hai.

-   Jab Python file directly run hoti hai, us file mein `__name__` ki
    value `"__main__"` hoti hai.
-   Jab file kisi doosri file mein import hoti hai, to `__name__` ki
    value us module ka naam hoti hai (generally file name without
    `.py`).

### Example

Project structure:

``` text
project/
│
├── main.py
└── calculation.py
```

`calculation.py`:

``` python
print("Calculation module loaded")

def add(a, b):
    return a + b

print("Module name:", __name__)

if __name__ == "__main__":
    print("This file is running directly")
```

`main.py`:

``` python
import calculation

print(calculation.add(10, 20))
print("Main file name:", __name__)
```

### Case 1: `calculation.py` directly run karein

Command:

``` bash
python calculation.py
```

Output:

``` text
Calculation module loaded
Module name: __main__
This file is running directly
```

### Case 2: `main.py` run karein

Command:

``` bash
python main.py
```

Output:

``` text
Calculation module loaded
Module name: calculation
30
Main file name: __main__
```

Dhyan dein: `calculation.py` import hone par uske top-level statements
execute hote hain. Lekin `if __name__ == "__main__":` ke andar ka code
execute nahi hota, kyunki imported module ka `__name__` `"calculation"`
hai.

### `__name__ == "__main__"` kyun use karte hain?

-   Testing code ko module ke andar rakhne ke liye.
-   Example/demo code ko import ke time execute hone se rokne ke liye.
-   Script aur reusable module dono tarah se file use karne ke liye.

Common pattern:

``` python
def main():
    print("Program started")

if __name__ == "__main__":
    main()
```

------------------------------------------------------------------------

## 6. Creating and Using a Package

**Package** Python modules ka organized collection hota hai. Isse
related modules ko folders ke andar group kar sakte hain.

Example: Ek shopping project mein product aur order se related code alag
modules mein rakh sakte hain.

### Package structure

``` text
project/
│
├── main.py
│
└── shop/
    ├── __init__.py
    ├── products.py
    └── orders.py
```

Yahan:

-   `shop` package folder hai.
-   `products.py` ek module hai.
-   `orders.py` ek module hai.
-   `__init__.py` package initialization file hai.

### Step 1: `products.py`

``` python
def show_products():
    print("Laptop")
    print("Mobile")
    print("Keyboard")
```

### Step 2: `orders.py`

``` python
def place_order(product):
    print(product, "order placed successfully")
```

### Step 3: `main.py`

``` python
from shop.products import show_products
from shop.orders import place_order

show_products()

place_order("Laptop")
```

Output:

``` text
Laptop
Mobile
Keyboard
Laptop order placed successfully
```

### Package ke module ko alias dena

``` python
import shop.products as product_module

product_module.show_products()
```

### Package se module import karna

``` python
from shop import products

products.show_products()
```

### Nested package

Package ke andar another package bhi create kar sakte hain.

``` text
project/
│
├── main.py
│
└── shop/
    ├── __init__.py
    ├── products.py
    │
    └── services/
        ├── __init__.py
        └── delivery.py
```

`delivery.py`:

``` python
def deliver_order():
    print("Order is out for delivery")
```

`main.py`:

``` python
from shop.services.delivery import deliver_order

deliver_order()
```

Output:

``` text
Order is out for delivery
```

Modern Python mein namespace packages bhi possible hain jinke liye
`__init__.py` mandatory nahi hota. Lekin normal beginner projects mein
`__init__.py` rakhna package structure ko clear banata hai.

------------------------------------------------------------------------

## 7. `dir()` Function

`dir()` Python ka built-in function hai. Yeh kisi object ya module ke
available names/attributes ki list deta hai.

### Example: List par `dir()`

``` python
numbers = [10, 20, 30]

print(dir(numbers))
```

Is output mein list ke methods jaise `append`, `extend`, `insert`,
`remove`, `sort` aur special methods jaise `__len__` milenge.

### Module par `dir()`

``` python
import math

print(dir(math))
```

Isse `math` module ke available names dekh sakte hain, jaise `sqrt`,
`pow`, `pi`, `ceil`, `floor` etc.

### Custom module par `dir()`

`calculation.py`:

``` python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

company = "ABC"
```

`main.py`:

``` python
import calculation

print(dir(calculation))
```

Output mein `add`, `subtract`, `company` aur kuch special attributes
jaise `__name__` dikh sakte hain.

**Important:** `dir()` mostly available names ki information deta hai.
Yeh har attribute ka detailed documentation nahi deta. Kisi object ki
help/documentation ke liye `help()` bhi use kar sakte hain.

``` python
import math

help(math.sqrt)
```

------------------------------------------------------------------------

## 8. `__init__.py` File

`__init__.py` package folder ke andar rakhi jaane wali special Python
file hai.

Traditional regular packages mein yeh file Python ko batati hai ki
folder ko package ki tarah treat kiya jaaye. Is file mein package
initialization code aur convenient imports likhe ja sakte hain.

### Example structure

``` text
project/
│
├── main.py
│
└── calculator/
    ├── __init__.py
    ├── addition.py
    └── subtraction.py
```

`addition.py`:

``` python
def add(a, b):
    return a + b
```

`subtraction.py`:

``` python
def subtract(a, b):
    return a - b
```

### `__init__.py` mein imports

`calculator/__init__.py`:

``` python
from .addition import add
from .subtraction import subtract
```

Yahan dot (`.`) ka matlab current package hai. Isse relative import
kehte hain.

Ab `main.py` mein:

``` python
from calculator import add, subtract

print(add(10, 5))
print(subtract(10, 5))
```

Output:

``` text
15
5
```

Agar `__init__.py` mein imports nahi likhe hote, to bhi aap direct
module path se import kar sakte the:

``` python
from calculator.addition import add
from calculator.subtraction import subtract
```

### `__init__.py` ke important uses

1.  Package initialize karna.
2.  Package-level imports ko convenient banana.
3.  Package ke liye initial variables ya configuration define karna.
4.  Package import hone par required initialization code execute karna.

**Important:** `__init__.py` ko import karne par uske top-level
statements execute hote hain. Isliye ismein unnecessary heavy code ya
unwanted side effects avoid karein.

------------------------------------------------------------------------

## 9. Module vs Package

  -----------------------------------------------------------------------
  Module                              Package
  ----------------------------------- -----------------------------------
  Generally ek Python `.py` file hoti Related modules ko organize karne
  hai                                 wala package hota hai

  Functions, variables aur classes    Multiple modules aur subpackages
  rakh sakta hai                      rakh sakta hai

  Example: `math` ya `calculation.py` Example: `shop/` ya `calculator/`

  `import calculation`                `import shop.products`
  -----------------------------------------------------------------------

Simple way:

-   Module = Python file
-   Package = Modules ko organize karne wala folder/package

------------------------------------------------------------------------

## 10. Practical Mini Project

Is example mein modules, package, `datetime`, `uuid` aur
`__name__ == "__main__"` ko ek saath use kiya gaya hai.

### Project structure

``` text
student_management/
│
├── main.py
│
└── student/
    ├── __init__.py
    └── records.py
```

### `student/records.py`

``` python
import uuid
from datetime import datetime

def create_record(name, course):
    record = {
        "id": str(uuid.uuid4()),
        "name": name,
        "course": course,
        "created_at": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    return record

def display_record(record):
    print("ID:", record["id"])
    print("Name:", record["name"])
    print("Course:", record["course"])
    print("Created At:", record["created_at"])
```

### `student/__init__.py`

``` python
from .records import create_record, display_record
```

### `main.py`

``` python
from student import create_record, display_record

def main():
    record = create_record("Aman", "Python")

    display_record(record)

if __name__ == "__main__":
    main()
```

Run:

``` bash
python main.py
```

Har run par UUID alag generate hoga aur creation date/time current
system time ke according hoga.

------------------------------------------------------------------------

## 11. Common Mistakes and Best Practices

### 1. Module aur variable ka same naam rakhna

Agar aapki file ka naam `random.py` hai aur aap `import random` karte
hain, to Python standard library ke `random` module ki jagah aapki file
import ho sakti hai.

**Avoid:** `random.py`, `math.py`, `time.py`, `datetime.py` jaise
standard module names apni files ko na dein.

### 2. Import ke waqt code execute hona

Module ke top-level statements import ke waqt execute hote hain. Isliye
unnecessary print statements aur program execution ko functions ke andar
rakhein.

### 3. `map()` aur `filter()` ko list samajhna

``` python
result = map(lambda x: x * 2, [1, 2, 3])

print(result)       # map object
print(list(result)) # [2, 4, 6]
```

### 4. `shuffle()` aur `sorted()` ka difference

-   `sorted()` new sorted list return karta hai.
-   `random.shuffle()` original list ko modify karta hai aur `None`
    return karta hai.

### 5. `__main__` guard use karna

Reusable scripts mein main execution ko is pattern ke andar rakhein:

``` python
if __name__ == "__main__":
    main()
```

### 6. Imports ko organize rakhna

Generally standard library imports, third-party imports aur local
project imports ko separate groups mein rakhein. Module names clear
rakhein aur `import *` avoid karein.

------------------------------------------------------------------------

## 12. Single line Revision

  Topic           Main purpose
  --------------- ----------------------------------------------------
  `datetime`      Date aur time handle karna
  `time`          Timestamp, delay aur execution timing
  `math`          Mathematical functions
  `random`        Random values aur selection
  `uuid`          Unique identifiers generate karna
  `sorted()`      Iterable ko sort karna
  `map()`         Har element ko transform karna
  `filter()`      Condition ke basis par elements select karna
  `reduce()`      Multiple values ko combine karke one result banana
  `import`        Module ko use karna
  `as`            Module/function ko alias dena
  `__name__`      Current module ka name
  `__main__`      Directly run hone wali file ka special name
  Package         Modules ko organize karna
  `dir()`         Object/module ke names dekhna
  `__init__.py`   Regular package initialize aur organize karna

------------------------------------------------------------------------

## 13. Practice Questions

1.  `datetime` module ka use karke current date aur time print karein.
2.  User se date string `DD-MM-YYYY` format mein input lein aur
    `strptime()` se convert karein.
3.  `time.sleep()` ka use karke 5-second countdown banayein.
4.  `math` module se kisi circle ka area calculate karein.
5.  `random.randint()` ka use karke number guessing game banayein.
6.  `random.choice()` se list mein se random item select karein.
7.  `uuid.uuid4()` se 5 unique IDs generate karein.
8.  `sorted()` se names ko length ke according sort karein.
9.  `map()` se list ke sabhi numbers ka cube calculate karein.
10. `filter()` se 50 se greater numbers select karein.
11. `reduce()` se list ka product calculate karein.
12. `calculation.py` naam ka custom module banayein aur uske functions
    ko doosri file mein import karein.
13. Ek module ko `as` keyword se rename karke use karein.
14. `__name__ == "__main__"` ka use karke reusable Python script
    banayein.
15. `calculator` package banayein jisme addition aur subtraction ke
    separate modules hon.
16. `dir()` ka use karke `list`, `str` aur `math` ke available names
    inspect karein.
17. `__init__.py` ke through package-level imports configure karein.

## 14. Final Concept Map

``` text
Python Modules and Packages
│
├── Built-in Modules
│   ├── datetime
│   ├── time
│   ├── math
│   ├── random
│   └── uuid
│
├── Higher Order Functions
│   ├── sorted()
│   ├── map()
│   ├── filter()
│   └── reduce()
│
├── Custom Modules
│   ├── Create module
│   ├── Import module
│   └── Rename using as
│
├── Special Names and Files
│   ├── __name__
│   ├── __main__
│   └── __init__.py
│
└── Packages
    ├── Create package
    ├── Import package modules
    ├── Nested packages
    └── dir()
```

