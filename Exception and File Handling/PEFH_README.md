# Python Exception Handling aur File Handling

Yeh README Python ke do important concepts ko beginner-friendly Hinglish
mein explain karta hai:

1.  Exception Handling
2.  File Handling

Har topic ke saath syntax, simple explanation, example aur expected
output diya gaya hai. Code examples Python 3 ke liye hain.

------------------------------------------------------------------------

# Part 1: Exception Handling

## 1. Exception kya hota hai?

Program execute hote waqt agar koi error aata hai aur uski wajah se
program ka normal flow ruk jata hai, to us error ko **Exception** kehte
hain.

Example:

``` python
print(10 / 0)
```

Output:

``` text
ZeroDivisionError: division by zero
```

Yahan Python kisi number ko zero se divide nahi kar sakta. Isliye
`ZeroDivisionError` exception raise hota hai aur program ki execution
ruk jaati hai.

### Common Exceptions in Python

  ----------------------------------------------------------------------------
  Exception               Kab aata hai?           Example
  ----------------------- ----------------------- ----------------------------
  `ZeroDivisionError`     Kisi number ko zero se  `10 / 0`
                          divide karne par        

  `TypeError`             Incompatible data types `"Hello" + 5`
                          par operation karne par 

  `ValueError`            Data type sahi ho,      `int("abc")`
                          lekin value invalid ho  

  `NameError`             Aisa variable use karne `print(x)`
                          par jo define nahi hai  

  `IndexError`            List mein available     `[10, 20][5]`
                          range se bahar index    
                          access karne par        

  `KeyError`              Dictionary mein aisi    `{"name": "Aman"}["age"]`
                          key access karne par jo 
                          exist nahi karti        

  `FileNotFoundError`     Aisi file open karne    `open("missing.txt", "r")`
                          par jo given location   
                          par nahi hai            
  ----------------------------------------------------------------------------

### Example: Different exceptions

``` python
# ZeroDivisionError
print(10 / 0)

# TypeError
print("Hello" + 5)

# ValueError
age = int("abc")

# NameError
print(user_name)

# IndexError
numbers = [10, 20, 30]
print(numbers[5])

# KeyError
person = {"name": "Aman"}
print(person["age"])
```

**Important:** Ek hi program mein upar diye gaye examples ko ek saath
run karne par pehli exception aate hi execution ruk jayegi. Har example
ko separately run karke samjhein.

------------------------------------------------------------------------

## 2. Exception Handling kya hai?

Exception Handling ka use program mein aane wale errors ko handle karne
ke liye hota hai, taaki program achanak crash na ho.

Python mein exception handle karne ke liye mainly `try` aur `except`
blocks use hote hain.

-   `try`: Is block mein woh code likhte hain jahan exception aane ki
    possibility ho.
-   `except`: Agar `try` block mein exception aata hai, to matching
    `except` block execute hota hai.

### Example: try-except

``` python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero!")
```

Output:

``` text
Cannot divide by zero!
```

### Code kaise kaam karta hai?

1.  Python sabse pehle `try` block execute karta hai.
2.  `10 / 0` ki wajah se `ZeroDivisionError` aata hai.
3.  Python matching `except ZeroDivisionError` block par chala jata hai.
4.  Error message print hota hai.
5.  Program normal tareeke se aage execute kar sakta hai.

Agar `try` block mein exception nahi aata, to `except` block execute
nahi hota.

------------------------------------------------------------------------

## 3. try-except-else

`else` block tabhi execute hota hai jab `try` block successfully
complete ho aur usmein koi exception na aaye.

### Syntax

``` python
try:
    # Risky code
    pass

except SomeException:
    # Exception aane par
    pass

else:
    # Exception na aane par
    pass
```

### Example: Number division

``` python
try:
    num = int(input("Enter a number: "))
    result = 10 / num

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Please enter a valid number.")

else:
    print("Division successful! Result:", result)
```

### Sample Run 1: Valid input

Input:

``` text
5
```

Output:

``` text
Division successful! Result: 2.0
```

### Sample Run 2: Zero input

Input:

``` text
0
```

Output:

``` text
Cannot divide by zero!
```

### Sample Run 3: Invalid input

Input:

``` text
abc
```

Output:

``` text
Please enter a valid number.
```

**Yaad rakhein:**

-   `try` successful hua: `else` execute hoga.
-   `try` mein exception aaya: matching `except` execute hoga.
-   Exception aane par `else` execute nahi hota.

------------------------------------------------------------------------

## 4. try-except-finally

`finally` block hamesha execute hota hai, chahe exception aaye ya na
aaye.

Iska use cleanup tasks ke liye hota hai, jaise file close karna ya
resources release karna.

### Example

``` python
try:
    file = open("test.txt", "r")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("File not found!")

finally:
    print("Execution completed.")
```

Agar `test.txt` file exist nahi karti, to sample output hoga:

``` text
File not found!
Execution completed.
```

Agar file exist karti hai, to uska content print hoga aur uske baad
`Execution completed.` print hoga.

**Important:** `finally` block ka code exception aane par bhi execute
hota hai. File handling mein resource cleanup ke liye `with` statement
aksar aur convenient hota hai.

------------------------------------------------------------------------

## 5. try-except-else-finally

Is structure mein chaaron blocks ek saath use hote hain.

  Block       Kab execute hota hai?
  ----------- ----------------------------------------
  `try`       Sabse pehle execute hota hai
  `except`    `try` mein matching exception aane par
  `else`      `try` successful hone par
  `finally`   Dono situations mein, end mein

### Example

``` python
try:
    num = int(input("Enter a number: "))
    result = 10 / num

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Please enter a valid number.")

else:
    print("Success! Result:", result)

finally:
    print("Execution completed.")
```

### Sample Run 1: Valid input

Input:

``` text
5
```

Output:

``` text
Success! Result: 2.0
Execution completed.
```

### Sample Run 2: Zero input

Input:

``` text
0
```

Output:

``` text
Cannot divide by zero!
Execution completed.
```

### Sample Run 3: Invalid input

Input:

``` text
hello
```

Output:

``` text
Please enter a valid number.
Execution completed.
```

### Quick comparison

  -----------------------------------------------------------------------
  Structure                           Main purpose
  ----------------------------------- -----------------------------------
  `try-except`                        Exception ko catch aur handle karna

  `try-except-else`                   Success hone par extra code chalana

  `try-except-finally`                Exception ke baad bhi cleanup code
                                      chalana

  `try-except-else-finally`           Error handling, success handling
                                      aur cleanup ko combine karna
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 6. raise Keyword

`raise` keyword ka use Python mein manually exception generate karne ke
liye hota hai.

Jab kisi condition ke true hone par aap khud error dena chahte hain, tab
`raise` use kar sakte hain.

### Syntax

``` python
raise ExceptionType("Custom error message")
```

### Example 1: Age validation

``` python
age = int(input("Enter your age: "))

if age < 18:
    raise ValueError("You must be at least 18 years old.")
else:
    print("Access granted!")
```

Input:

``` text
16
```

Output:

``` text
ValueError: You must be at least 18 years old.
```

Input `18` ya usse zyada hone par:

``` text
Access granted!
```

### Explanation

-   Agar age 18 se kam hai, to `raise ValueError(...)` exception
    generate karega.
-   Agar age 18 ya usse zyada hai, to `else` wala message print hoga.

### Example 2: Withdrawal validation

``` python
def withdraw(amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    elif amount > 10000:
        raise Exception("Withdrawal limit exceeded.")

    else:
        print(f"Withdrawal successful: {amount}")


withdraw(-500)
```

Output:

``` text
ValueError: Amount cannot be negative.
```

Yahan negative amount hone par function manually `ValueError` raise
karta hai.

**Difference:** `raise` se hum khud exception generate karte hain, jabki
`except` kisi existing exception ko handle karta hai.

------------------------------------------------------------------------

## 7. assert Keyword

`assert` keyword ka use kisi condition ko check karne ke liye hota hai.
Yeh debugging aur assumptions validate karne mein helpful hai.

Agar condition `True` hai, to program aage execute hota hai. Agar
condition `False` hai, to Python `AssertionError` raise karta hai.

### Syntax

``` python
assert condition, "Error message"
```

### Example 1: Positive number check

``` python
num = int(input("Enter a positive number: "))

assert num > 0, "Number must be positive!"

print("Valid number:", num)
```

Input:

``` text
-5
```

Output:

``` text
AssertionError: Number must be positive!
```

Input:

``` text
10
```

Output:

``` text
Valid number: 10
```

### Explanation

-   `num > 0` condition check hoti hai.
-   Condition `True` hui to program next line par jayega.
-   Condition `False` hui to `AssertionError` aayega.

### Example 2: Function mein assert

``` python
def divide(a, b):
    assert b != 0, "Denominator cannot be zero!"
    return a / b


print(divide(10, 2))
print(divide(10, 0))
```

Output:

``` text
5.0
AssertionError: Denominator cannot be zero!
```

Pehla function call successfully execute hota hai. Doosre call mein `b`
zero hai, isliye assertion fail hota hai.

**raise aur assert mein difference:**

  -----------------------------------------------------------------------
  `raise`                             `assert`
  ----------------------------------- -----------------------------------
  Manually exception generate karta   Condition check karta hai
  hai                                 

  Runtime validation ke liye use ho   Mainly debugging aur internal
  sakta hai                           assumptions check karne ke liye

  Specific exception raise kar sakte  Condition false hone par
  hain                                `AssertionError` raise hota hai
  -----------------------------------------------------------------------

**Important:** Program ki essential validation ke liye sirf `assert` par
depend na karein, kyunki optimized Python execution mein assertions
disable ho sakte hain. User input validate karne ke liye `if` aur
`raise` zyada suitable hain.

------------------------------------------------------------------------

## 8. Custom Exception

Python mein hum apni requirement ke according khud ki exception class
create kar sakte hain. Aisi exception ko **Custom Exception** kehte
hain.

Custom exception banane ke liye:

1.  Ek class define karein.
2.  Us class ko built-in `Exception` class se inherit karein.
3.  Zarurat ke hisaab se `__init__()` method define karein.
4.  `raise` keyword se custom exception generate karein.

### Example 1: AgeTooYoungError

``` python
class AgeTooYoungError(Exception):
    def __init__(self, age):
        super().__init__(
            f"Age {age} is too young! Minimum age is 18."
        )


age = int(input("Enter your age: "))

if age < 18:
    raise AgeTooYoungError(age)
else:
    print("Access granted!")
```

Input:

``` text
16
```

Output:

``` text
AgeTooYoungError: Age 16 is too young! Minimum age is 18.
```

### Explanation

-   `AgeTooYoungError` hamari custom exception class hai.
-   `Exception` se inherit karne ki wajah se yeh Python exception ki
    tarah behave karti hai.
-   `__init__(self, age)` age receive karta hai.
-   `super().__init__(...)` parent `Exception` class ko error message
    deta hai.
-   `raise AgeTooYoungError(age)` custom exception generate karta hai.

### Example 2: Custom exception with try-except

``` python
class InsufficientBalanceError(Exception):
    def __init__(self, balance, withdraw):
        super().__init__(
            f"Insufficient balance! Available: ₹{balance}, "
            f"Requested: ₹{withdraw}"
        )


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)

    balance -= amount
    print(f"Withdrawal successful! Remaining balance: ₹{balance}")


try:
    withdraw(1000, 1500)

except InsufficientBalanceError as error:
    print("Error:", error)
```

Output:

``` text
Error: Insufficient balance! Available: ₹1000, Requested: ₹1500
```

### Explanation

-   Available balance `1000` hai.
-   Withdrawal request `1500` ki hai.
-   Requested amount balance se zyada hai.
-   Function `InsufficientBalanceError` raise karta hai.
-   `except` block exception ko catch karta hai.
-   `as error` ke through exception message access hota hai.

------------------------------------------------------------------------

# Part 2: File Handling

## 9. File Handling kya hai?

File Handling ka use Python program ke through files ko read, write,
append aur modify karne ke liye hota hai.

Python mein file operations ke liye built-in `open()` function use hota
hai.

File handling ke common operations:

-   Read: File ka data dekhna.
-   Write: File mein data likhna.
-   Append: Existing data ke end mein naya data add karna.
-   Modify: File ke content ko update karna.

### Basic syntax

``` python
file = open("filename.txt", "mode")
```

Example:

``` python
file = open("sample.txt", "r")
```

Yahan:

-   `open()` file open karta hai.
-   `"sample.txt"` file ka naam hai.
-   `"r"` read mode hai.
-   `file` ek file object hai jiske through operations perform kar sakte
    hain.

------------------------------------------------------------------------

## 10. File Opening Modes

`open()` function mein mode batata hai ki file ke saath kaunsa operation
karna hai.

  -----------------------------------------------------------------------
  Mode                    Meaning                 Behaviour
  ----------------------- ----------------------- -----------------------
  `"r"`                   Read                    Existing file ko read
                                                  karta hai. File nahi
                                                  mili to
                                                  `FileNotFoundError`
                                                  aata hai.

  `"w"`                   Write                   File mein naya content
                                                  likhta hai. Existing
                                                  content overwrite ho
                                                  jata hai.

  `"a"`                   Append                  Existing content ko
                                                  rakhta hai aur end mein
                                                  naya content add karta
                                                  hai.

  `"x"`                   Create                  Nayi file create karta
                                                  hai. File pehle se
                                                  exist ho to error aata
                                                  hai.

  `"b"`                   Binary                  File ko binary mode
                                                  mein open karta hai.

  `"t"`                   Text                    File ko text mode mein
                                                  open karta hai. Yeh
                                                  default mode hai.
  -----------------------------------------------------------------------

`b` aur `t` ko aksar kisi operation ke saath combine kiya jata hai,
jaise `rb`, `wb`, `ab`.

------------------------------------------------------------------------

## 11. Reading a File (`r` mode)

File ka content read karne ke liye `"r"` mode use hota hai.

### Example

``` python
file = open("sample.txt", "r")

content = file.read()

print(content)

file.close()
```

Agar `sample.txt` mein yeh content hai:

``` text
Hello Python
Welcome to File Handling
```

Output:

``` text
Hello Python
Welcome to File Handling
```

### Important methods

  Method          Work
  --------------- -----------------------------------------------
  `read()`        File ka poora content read karta hai.
  `readline()`    Ek baar mein ek line read karta hai.
  `readlines()`   Saari lines read karke list return karta hai.

### Example: readline()

``` python
file = open("sample.txt", "r")

first_line = file.readline()
second_line = file.readline()

print(first_line)
print(second_line)

file.close()
```

### Example: readlines()

``` python
file = open("sample.txt", "r")

lines = file.readlines()

print(lines)

file.close()
```

`readlines()` ka result list hota hai. Har line list ka ek element hoti
hai.

------------------------------------------------------------------------

## 12. Writing to a File (`w` mode)

File mein data write karne ke liye `"w"` mode use hota hai.

### Example

``` python
file = open("sample.txt", "w")

file.write("Hello, Python!")

file.close()
```

Agar file exist nahi karti, to Python nayi file create kar deta hai.

Agar file pehle se exist karti hai, to uska purana content overwrite ho
jata hai.

File mein ab yeh content hoga:

``` text
Hello, Python!
```

### Multiple lines write karna

``` python
file = open("sample.txt", "w")

file.write("Hello Python\n")
file.write("Welcome to File Handling\n")
file.write("Learning is important")

file.close()
```

`\n` ka use next line par jaane ke liye hota hai.

**Important:** `"w"` mode carefully use karein, kyunki existing file ka
purana content remove ho jata hai.

------------------------------------------------------------------------

## 13. Appending to a File (`a` mode)

Agar existing file ka data delete kiye bina end mein naya data add karna
hai, to `"a"` mode use hota hai.

### Example

``` python
file = open("sample.txt", "a")

file.write("\nWelcome to Python!")

file.close()
```

Agar file mein pehle yeh content tha:

``` text
Hello, Python!
```

Append karne ke baad content:

``` text
Hello, Python!
Welcome to Python!
```

### `w` aur `a` mein difference

  -----------------------------------------------------------------------
  `"w"` mode                          `"a"` mode
  ----------------------------------- -----------------------------------
  Purana content overwrite karta hai  Purana content preserve karta hai

  Naya content beginning se likhta    Naya content end mein add karta hai
  hai                                 

  File nahi ho to create karta hai    File nahi ho to create karta hai
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 14. Reading Line by Line

Badi files ko ek saath read karne ke bajaye line by line read karna
useful ho sakta hai.

### `readline()` example

``` python
with open("sample.txt", "r") as file:
    print(file.readline())
    print(file.readline())
```

`readline()` har call mein next line read karta hai.

### `readlines()` example

``` python
with open("sample.txt", "r") as file:
    lines = file.readlines()

print(lines)
```

`readlines()` saari lines ko list mein return karta hai.

### File object par loop

``` python
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())
```

`strip()` line ke start aur end se extra whitespace aur newline
character remove karta hai.

------------------------------------------------------------------------

## 15. `with` Statement (Best Practice)

File open karne ke liye `with` statement use karna recommended hai.

Iska benefit yeh hai ki block complete hone ke baad file automatically
close ho jaati hai. Isliye manually `file.close()` likhne ki zarurat
nahi hoti.

### Without with

``` python
file = open("sample.txt", "r")

content = file.read()
print(content)

file.close()
```

### With statement

``` python
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)
```

Dono examples file read karte hain, lekin `with` statement file ko
automatically close karta hai.

### `with` statement ke benefits

-   File automatically close hoti hai.
-   Code clean aur readable hota hai.
-   Resource management better hota hai.
-   Exception aane par bhi file close karne ka process handle hota hai.

------------------------------------------------------------------------

## 16. Checking Whether a File Exists

File open karne se pehle check kar sakte hain ki file exist karti hai ya
nahi.

Iske liye Python ka `os` module aur `os.path.exists()` function use hota
hai.

### Example

``` python
import os

if os.path.exists("sample.txt"):
    with open("sample.txt", "r") as file:
        print(file.read())

else:
    print("File does not exist!")
```

### Explanation

-   `import os` se `os` module import hota hai.
-   `os.path.exists("sample.txt")` check karta hai ki file given path
    par available hai ya nahi.
-   File exist karti hai to content read hota hai.
-   File exist nahi karti to message print hota hai.

------------------------------------------------------------------------

# Part 3: Binary File Handling

## 17. Binary File kya hoti hai?

Binary files data ko bytes ke form mein store karti hain, readable text
ke form mein nahi.

Examples:

-   Images: `.jpg`, `.png`
-   Videos: `.mp4`
-   PDF files
-   Executable files
-   Pickle files

Text files mein aam taur par readable characters hote hain, jabki binary
files mein bytes hote hain.

### Text File aur Binary File mein difference

  -----------------------------------------------------------------------
  Text File                           Binary File
  ----------------------------------- -----------------------------------
  Human-readable text store karti hai Data bytes ke form mein store hota
                                      hai

  `"r"`, `"w"`, `"a"` jaise modes use `"rb"`, `"wb"`, `"ab"` jaise modes
  hote hain                           use hote hain

  Strings ke saath kaam karti hai     Bytes ke saath kaam karti hai

  Text documents ke liye useful       Images, videos aur PDFs ke liye
                                      useful
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 18. Opening a Binary File

Binary file open karne ke liye mode mein `b` add karte hain.

### Syntax

``` python
file_object = open("filename", "mode")
```

Example:

``` python
file_object = open("image.jpg", "rb")
```

Yahan `rb` ka meaning hai **Read Binary**.

------------------------------------------------------------------------

## 19. Binary Modes

  Mode     Meaning
  -------- ----------------------------------------------------------
  `"rb"`   Binary file read karna
  `"wb"`   Binary file write karna
  `"ab"`   Binary file ke end mein data append karna
  `"xb"`   Nayi binary file create karna; file pehle se ho to error

------------------------------------------------------------------------

## 20. Writing Binary Data

Binary file mein data bytes format mein write hota hai.

Bytes banane ke liye `b` prefix use kar sakte hain.

### Example

``` python
data = b"Hello Binary World"

with open("binaryfile.bin", "wb") as file:
    file.write(data)

print("Binary data written successfully!")
```

Output:

``` text
Binary data written successfully!
```

### Explanation

-   `b"Hello Binary World"` ek bytes object hai.
-   `"wb"` binary write mode hai.
-   `write()` bytes ko file mein store karta hai.
-   File exist nahi karti to create hoti hai.
-   File exist karti hai to purana content overwrite hota hai.

------------------------------------------------------------------------

## 21. Reading Binary Data

Binary file read karne ke liye `"rb"` mode use hota hai.

### Example

``` python
with open("binaryfile.bin", "rb") as file:
    content = file.read()

print(content)
```

Output:

``` text
b'Hello Binary World'
```

Output ke start mein `b` dikhata hai ki result bytes format mein hai.

------------------------------------------------------------------------

## 22. Copying an Image (Real Example)

Binary file handling ka practical use image copy karne mein hota hai.

### Example

``` python
with open("original.jpg", "rb") as source:
    data = source.read()

with open("copy.jpg", "wb") as destination:
    destination.write(data)

print("Image copied successfully!")
```

Output:

``` text
Image copied successfully!
```

### Explanation

1.  `original.jpg` ko `"rb"` mode mein open kiya.
2.  `read()` se image ka binary data read kiya.
3.  `copy.jpg` ko `"wb"` mode mein open kiya.
4.  `write()` se same binary data destination file mein likh diya.

Is process se image ki exact binary copy create hoti hai. `original.jpg`
ko apni actual image file ke naam aur path se replace karein.

------------------------------------------------------------------------

## 23. Pickle Module: Python Objects ko Store Karna

Agar kisi Python object ko directly file mein save karna hai, to
`pickle` module use kar sakte hain.

`pickle` Python objects ko byte stream mein convert karta hai. Is
process ko **serialization** kehte hain.

Saved byte stream ko wapas Python object mein convert karna
**deserialization** kehlata hai.

### Pickle ke main methods

  Method            Work
  ----------------- -------------------------------------------
  `pickle.dump()`   Python object ko file mein save karta hai
  `pickle.load()`   File se Python object read karta hai

### Example 1: Object ko binary file mein save karna

``` python
import pickle

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


person = Student("Aman", 25)

with open("student.dat", "wb") as file:
    pickle.dump(person, file)

print("Object stored in binary file!")
```

Output:

``` text
Object stored in binary file!
```

### Explanation

-   `pickle` module import kiya.
-   `Student` class create ki.
-   `person` object banaya.
-   File ko `"wb"` mode mein open kiya.
-   `pickle.dump(person, file)` ne complete object ko file mein store
    kar diya.

### Example 2: Binary file se object read karna

``` python
import pickle

with open("student.dat", "rb") as file:
    obj = pickle.load(file)

print(obj.name)
print(obj.age)
```

Output:

``` text
Aman
25
```

### Explanation

-   File ko `"rb"` mode mein open kiya.
-   `pickle.load(file)` ne saved object ko wapas load kiya.
-   `obj.name` se name access kiya.
-   `obj.age` se age access ki.

**Important Security Note:** Sirf trusted source se aayi pickle files ko
load karein. Unknown ya untrusted pickle file ko `pickle.load()` karna
unsafe ho sakta hai, kyunki loading ke waqt malicious code execute ho
sakta hai.

------------------------------------------------------------------------

# Part 4: Quick Revision

## Exception Handling Quick Revision

  -----------------------------------------------------------------------
  Concept                             Use
  ----------------------------------- -----------------------------------
  Exception                           Program execution ke dauran aane
                                      wala error

  `try`                               Risky code execute karta hai

  `except`                            Exception ko catch aur handle karta
                                      hai

  `else`                              Exception na aane par execute hota
                                      hai

  `finally`                           Exception aaye ya na aaye, execute
                                      hota hai

  `raise`                             Manually exception generate karta
                                      hai

  `assert`                            Condition check karta hai; false
                                      hone par `AssertionError`

  Custom Exception                    Apni requirement ke according
                                      exception class banana
  -----------------------------------------------------------------------

## File Handling Quick Revision

  Concept              Use
  -------------------- ------------------------------------------
  `open()`             File open karna
  `read()`             File ka complete content read karna
  `readline()`         Ek line read karna
  `readlines()`        Lines ko list ke form mein read karna
  `write()`            File mein data write karna
  `close()`            File close karna
  `with`               File ko automatically close karna
  `os.path.exists()`   File exist karti hai ya nahi check karna
  `pickle.dump()`      Object ko file mein save karna
  `pickle.load()`      Saved object ko load karna

## File Modes Quick Revision

  Mode   Purpose
  ------ -----------------------------------
  `r`    Read text
  `w`    Write text; old content overwrite
  `a`    Append text
  `x`    Create new text file
  `rb`   Read binary
  `wb`   Write binary
  `ab`   Append binary
  `xb`   Create new binary file

------------------------------------------------------------------------

# Part 5: Practice Questions

In questions ko khud code likhkar solve karein.

## Exception Handling

1.  Aisa program likhein jo do numbers input le aur division perform
    kare. Zero se divide karne par `ZeroDivisionError` handle karein.
2.  User se integer input lein. Invalid input par `ValueError` handle
    karein.
3.  `try-except-else` ka use karke number division ka program banayein.
4.  `finally` ka use karke ek message print karwayein, chahe exception
    aaye ya na aaye.
5.  `raise` ka use karke negative age ke liye `ValueError` generate
    karein.
6.  `assert` ka use karke check karein ki entered number positive hai.
7.  `AgeTooYoungError` naam ki custom exception class banayein.
8.  `InsufficientBalanceError` custom exception banakar withdrawal
    amount validate karein.

## File Handling

1.  `sample.txt` naam ki file create karke usmein 3 lines write karein.
2.  File ka complete content `read()` se print karein.
3.  `readline()` se file ki first line read karein.
4.  `readlines()` se file ki saari lines list mein store karein.
5.  `"a"` mode ka use karke existing file ke end mein naya content add
    karein.
6.  `with` statement ka use karke file read karein.
7.  `os.path.exists()` se check karein ki file exist karti hai ya nahi.
8.  Ek image ko `"rb"` aur `"wb"` modes ka use karke copy karein.
9.  `pickle.dump()` se Python object save karein.
10. `pickle.load()` se saved object ko wapas load karein.

------------------------------------------------------------------------

# Important Points to Remember

-   Exception aane par program ka normal flow interrupt ho sakta hai.
-   `try-except` ka use exceptions ko handle karne ke liye hota hai.
-   `else` tab execute hota hai jab `try` block mein exception nahi
    aata.
-   `finally` cleanup ke liye useful hai aur normal exception handling
    flow mein hamesha execute hota hai.
-   `raise` manually exception generate karta hai.
-   `assert` condition false hone par `AssertionError` raise karta hai.
-   Custom exception banane ke liye `Exception` class se inherit karte
    hain.
-   File open karne ke baad `with` statement use karna achhi practice
    hai.
-   `"w"` mode existing content overwrite karta hai, jabki `"a"` mode
    end mein content add karta hai.
-   Text files ke liye text modes aur images/PDFs jaise binary data ke
    liye binary modes use karein.
-   Pickle ke through Python objects ko save aur load kar sakte hain;
    untrusted pickle files load na karein.
