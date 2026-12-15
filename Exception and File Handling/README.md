# Python: Exception and File Handling

## Basic to Intermediate Guide (Hinglish)

Is README mein Python ke **Text File Handling** aur **Exception
Handling** concepts ko basics se examples ke through samjhaya gaya hai.

------------------------------------------------------------------------

# Part 1: File Handling

## 1. File Handling kya hota hai?

File handling ka matlab hai Python program ki help se kisi file ke andar
data ko **create, read, write, append, update** ya close karna.

Example: Socho aap ek student management program bana rahe ho. Student
ka naam aur marks program band hone ke baad bhi save rehna chahiye. Iske
liye data ko file mein store kar sakte ho.

Python mein file open karne ke liye `open()` function use hota hai.

``` python
file = open("students.txt", "r")
```

-   `students.txt`: file ka naam
-   `"r"`: file ko read mode mein open karna

File ka kaam complete hone ke baad use close karna chahiye:

``` python
file.close()
```

**Recommended method: `with open()`**

``` python
with open("students.txt", "r") as file:
    data = file.read()
    print(data)
```

`with` block complete hone par file automatically close ho jaati hai,
chahe block ke andar exception aa jaye.

## 2. Text File Handling

Text file ek aisi file hoti hai jisme readable text store hota hai.
Examples: `.txt`, `.csv`, `.py`, `.html`.

### Example 1: Text file create karna aur data write karna

``` python
with open("notes.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("I am learning file handling.")
```

-   Agar `notes.txt` exist nahi karti, Python use create kar dega.
-   Agar file pehle se exist karti hai, `"w"` mode uska purana content
    overwrite kar dega.
-   `\n` ka matlab new line hai.

### Example 2: File ka data read karna

``` python
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
```

### Example 3: File mein naya data add karna

``` python
with open("notes.txt", "a") as file:
    file.write("\nThis is a new line.")
```

`"a"` mode existing content ko delete nahi karta. Naya data file ke end
mein add karta hai.

### Example 4: User se input lekar file mein save karna

``` python
name = input("Enter your name: ")
age = input("Enter your age: ")

with open("user.txt", "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")

print("Data saved successfully!")
```

------------------------------------------------------------------------

## 3. Modes of Opening a File

`open()` function mein mode batata hai ki file ke saath kya operation
karna hai.

  -----------------------------------------------------------------------
  Mode                    Meaning                 Behaviour
  ----------------------- ----------------------- -----------------------
  `"r"`                   Read                    File read karta hai.
                                                  File exist honi
                                                  chahiye.

  `"w"`                   Write                   File create karta hai
                                                  ya existing content
                                                  overwrite karta hai.

  `"a"`                   Append                  File ke end mein data
                                                  add karta hai.

  `"x"`                   Exclusive creation      Nayi file create karta
                                                  hai. File pehle se ho
                                                  to error.

  `"r+"`                  Read and write          Existing file read aur
                                                  write dono ke liye open
                                                  hoti hai.

  `"w+"`                  Write and read          File create/overwrite
                                                  hoti hai; read aur
                                                  write dono possible
                                                  hain.

  `"a+"`                  Append and read         Read kar sakte hain aur
                                                  data end mein append
                                                  hota hai.
  -----------------------------------------------------------------------

### Binary mode

Binary mode non-text files jaise images, PDFs aur audio ke liye use hota
hai.

-   `"rb"`: binary read
-   `"wb"`: binary write
-   `"ab"`: binary append

Text files ke saath normally `"r"`, `"w"` aur `"a"` use karte hain.

### Example: `r`, `w` aur `a` ka difference

``` python
# Write: purana content replace ho sakta hai
with open("demo.txt", "w") as file:
    file.write("Apple")

# Append: existing content ke end mein add hoga
with open("demo.txt", "a") as file:
    file.write("\nBanana")

# Read: content display hoga
with open("demo.txt", "r") as file:
    print(file.read())
```

Expected output:

``` text
Apple
Banana
```

**Important:** `"w"` mode ko carefully use karein, kyunki existing file
ka content overwrite ho sakta hai.

------------------------------------------------------------------------

## 4. File I/O Operations

I/O ka full form **Input/Output** hai.

-   **Input:** file se data lena.
-   **Output:** file mein data likhna.

### 4.1 `write()`

File mein string write karta hai.

``` python
with open("data.txt", "w") as file:
    file.write("Python is easy.")
```

`write()` string accept karta hai. Number ko directly write nahi kar
sakte; pehle string mein convert karein.

``` python
marks = 85

with open("marks.txt", "w") as file:
    file.write(str(marks))
```

### 4.2 `writelines()`

Strings ki list ko file mein write karta hai.

``` python
subjects = ["Python\n", "SQL\n", "Machine Learning\n"]

with open("subjects.txt", "w") as file:
    file.writelines(subjects)
```

`writelines()` automatically new line add nahi karta. New line chahiye
to strings mein `\n` likhein.

### 4.3 `read()`

Puri file ya specified number of characters read karta hai.

``` python
with open("subjects.txt", "r") as file:
    print(file.read())
```

Limited characters:

``` python
with open("subjects.txt", "r") as file:
    print(file.read(6))
```

### 4.4 `readline()`

Ek baar mein ek line read karta hai.

``` python
with open("subjects.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()

    print(first_line)
    print(second_line)
```

### 4.5 `readlines()`

File ki saari lines ko list ke form mein return karta hai.

``` python
with open("subjects.txt", "r") as file:
    lines = file.readlines()
    print(lines)
```

Possible output:

``` python
['Python\n', 'SQL\n', 'Machine Learning\n']
```

### 4.6 File pointer: `tell()` and `seek()`

File pointer batata hai ki file mein current read/write position kahan
hai.

**`tell()`** current position return karta hai.

``` python
with open("data.txt", "r") as file:
    print(file.tell())
    print(file.read(5))
    print(file.tell())
```

**`seek()`** file pointer ko specified position par le jaata hai.

``` python
with open("data.txt", "r") as file:
    file.seek(0)
    print(file.read())
```

Text files mein `seek(0)` beginning par wapas jaane ka common use hai.

### 4.7 `close()`

File ko close karta hai.

``` python
file = open("data.txt", "r")
print(file.read())
file.close()
```

`with open()` use karne par manually `close()` call karne ki zaroorat
nahi hoti.

------------------------------------------------------------------------

# Part 2: Exception Handling

## 5. Exception kya hota hai?

Exception ek runtime error/event hota hai jo program ke normal execution
ko interrupt kar sakta hai.

Example:

``` python
a = 10
b = 0

result = a / b
print(result)
```

Output mein `ZeroDivisionError` aayega, kyunki kisi number ko zero se
divide nahi kar sakte.

Agar exception handle nahi kiya gaya, to current execution flow ruk
sakta hai.

### Common Python exceptions

  -----------------------------------------------------------------------
  Exception                           Kab aata hai?
  ----------------------------------- -----------------------------------
  `ZeroDivisionError`                 Zero se division karne par

  `ValueError`                        Correct type ke expected value ki
                                      jagah invalid value dene par

  `TypeError`                         Incompatible data types par
                                      operation karne par

  `NameError`                         Undefined variable use karne par

  `IndexError`                        List/string mein invalid index
                                      access karne par

  `KeyError`                          Dictionary mein missing key access
                                      karne par

  `FileNotFoundError`                 Aisi file open karne par jo exist
                                      nahi karti

  `ImportError`                       Import karne mein problem hone par
  -----------------------------------------------------------------------

### Error aur exception ka simple difference

Python mein syntax errors aur runtime exceptions alag situations hain.

-   **Syntax error:** code ka grammar/rule galat hai, jaise `if` ke baad
    colon na lagana.
-   **Exception:** syntactically valid code execute hote waqt problem
    aati hai, jaise `10 / 0`.

------------------------------------------------------------------------

## 6. `try ... except`

`try` block mein woh code likhte hain jahan exception aa sakta hai.
`except` block exception aane par execute hota hai.

### Example: Division program

``` python
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Number ko zero se divide nahi kar sakte.")

except ValueError:
    print("Error: Please enter valid integer values.")
```

**Execution:**

1.  Python `try` block execute karta hai.
2.  Agar error nahi aata, `except` blocks skip ho jaate hain.
3.  Agar matching exception aata hai, matching `except` block execute
    hota hai.
4.  Exception handle hone ke baad program next statement par continue
    kar sakta hai.

### Exception message ko variable mein lena

``` python
try:
    number = int("hello")

except ValueError as error:
    print("Error occurred:", error)
```

`as error` se exception ka message variable mein milta hai.

### Multiple exceptions ek saath handle karna

``` python
try:
    number = int(input("Enter number: "))
    result = 100 / number
    print(result)

except (ValueError, ZeroDivisionError) as error:
    print("Problem:", error)
```

Specific exceptions handle karna generally better hota hai, taaki
unexpected errors hide na hon.

------------------------------------------------------------------------

## 7. `try ... except ... else`

`else` block tab execute hota hai jab `try` block mein **koi exception
nahi aata**.

``` python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Please enter an integer.")

except ZeroDivisionError:
    print("Zero allowed nahi hai.")

else:
    print("Calculation successful!")
    print("Result:", result)
```

**Flow:**

-   Exception aaya: matching `except` execute hoga, `else` skip hoga.
-   Exception nahi aaya: `else` execute hoga.

`else` mein success-related code rakhna useful hota hai.

------------------------------------------------------------------------

## 8. `try ... except ... finally`

`finally` block normally har situation mein execute hota hai, chahe
exception aaye ya na aaye.

``` python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero.")

except ValueError:
    print("Invalid input.")

finally:
    print("Program execution completed.")
```

### `finally` ka practical use: File close karna

``` python
file = None

try:
    file = open("data.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("File not found.")

finally:
    if file is not None:
        file.close()
        print("File closed.")
```

`finally` cleanup tasks ke liye useful hai, jaise file ya resource close
karna. `with open()` file handling ke liye usually simpler hai.

------------------------------------------------------------------------

## 9. `try ... except ... else ... finally`

Is structure mein chaaron blocks use hote hain.

``` python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Number cannot be zero.")

else:
    print("No exception occurred.")
    print("Result:", result)

finally:
    print("This block always runs.")
```

### Execution order

  -----------------------------------------------------------------------
  Situation                           Execution
  ----------------------------------- -----------------------------------
  Koi exception nahi                  `try` → `else` → `finally`

  Exception aaya aur handle hua       `try` → matching `except` →
                                      `finally`

  Exception aaya aur handle nahi hua  `try` → `finally` → exception
                                      propagate hota hai
  -----------------------------------------------------------------------

`finally` normal control flow mein execute hota hai. Process ko
forcefully terminate karne jaisi situations mein iski guarantee nahi
hoti.

------------------------------------------------------------------------

## 10. `raise` Keyword

`raise` ka use manually exception generate karne ke liye hota hai.

Example: Age validation

``` python
age = int(input("Enter your age: "))

if age < 18:
    raise ValueError("Age must be 18 or above.")

print("You are eligible.")
```

Agar age 18 se kam hai, Python `ValueError` raise karega.

### `raise` with try-except

``` python
try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("You are not eligible.")

except ValueError as error:
    print("Error:", error)

else:
    print("You are eligible.")
```

### Existing exception ko dobara raise karna

``` python
try:
    number = int("abc")

except ValueError:
    print("Invalid value received.")
    raise
```

`raise` without an exception current exception ko dobara raise karta
hai. Isse error higher level par handle kiya ja sakta hai.

------------------------------------------------------------------------

## 11. `assert` Keyword

`assert` ka use kisi condition ko check karne ke liye hota hai.

-   Condition `True` hai: program normally continue karega.
-   Condition `False` hai: `AssertionError` raise hoga.

Syntax:

``` python
assert condition, "Error message"
```

### Example 1: Age validation

``` python
age = 20

assert age >= 18, "Age must be 18 or above."

print("Valid age")
```

Output:

``` text
Valid age
```

### Example 2: Marks validation

``` python
marks = 120

assert 0 <= marks <= 100, "Marks must be between 0 and 100."

print("Valid marks")
```

Yahan `AssertionError` aayega, kyunki marks 100 se zyada hain.

### `raise` aur `assert` mein difference

  -----------------------------------------------------------------------
  `raise`                             `assert`
  ----------------------------------- -----------------------------------
  Manually exception generate karta   Condition verify karta hai.
  hai.                                

  Input validation aur business rules Development-time
  mein use ho sakta hai.              assumptions/invariants check karne
                                      mein useful hai.

  Normal program validation ke liye   Production input validation ke liye
  suitable hai.                       rely nahi karna chahiye.
  -----------------------------------------------------------------------

**Important:** Python ko optimization mode (`-O`) mein run karne par
`assert` statements remove ho sakte hain. Isliye user input validate
karne ke liye `if` + `raise` use karein.

------------------------------------------------------------------------

## 12. Custom Exception

Custom exception ka matlab hai apni requirement ke according khud ka
exception class create karna.

Python mein custom exception class usually built-in `Exception` class ko
inherit karti hai.

### Example: Insufficient balance

``` python
class InsufficientBalanceError(Exception):
    pass


balance = 5000
withdraw_amount = 7000

try:
    if withdraw_amount > balance:
        raise InsufficientBalanceError(
            "Account mein sufficient balance nahi hai."
        )

    balance = balance - withdraw_amount
    print("Withdrawal successful.")
    print("Remaining balance:", balance)

except InsufficientBalanceError as error:
    print("Transaction failed:", error)
```

### Step-by-step explanation

1.  `class InsufficientBalanceError(Exception):` custom exception class
    banata hai.
2.  `Exception` inherit karne se class Python exception ki tarah behave
    karti hai.
3.  `raise InsufficientBalanceError(...)` custom exception generate
    karta hai.
4.  `except InsufficientBalanceError` us exception ko handle karta hai.

### Example: Invalid marks custom exception

``` python
class InvalidMarksError(Exception):
    pass


try:
    marks = int(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks 0 se 100 ke beech hone chahiye.")

except ValueError:
    print("Please enter a valid number.")

except InvalidMarksError as error:
    print("Validation Error:", error)

else:
    print("Your marks:", marks)
```

Custom exceptions tab useful hote hain jab application mein specific
business errors ko clearly identify aur handle karna ho.

------------------------------------------------------------------------

# Part 3: Combined Practical Example

## 13. Student Record Manager

Is mini project mein file handling aur exception handling dono use kiye
gaye hain.

**Features:** - Student ka naam aur marks input lena. - Marks validate
karna. - Data text file mein save karna. - File se saved records read
karna. - Invalid input aur file-related errors handle karna.

``` python
class InvalidMarksError(Exception):
    pass


def add_student():
    try:
        name = input("Enter student name: ").strip()

        if not name:
            raise ValueError("Name cannot be empty.")

        marks = int(input("Enter marks (0-100): "))

        if not 0 <= marks <= 100:
            raise InvalidMarksError("Marks must be between 0 and 100.")

        with open("students.txt", "a", encoding="utf-8") as file:
            file.write(f"{name},{marks}\n")

    except ValueError as error:
        print("Input Error:", error)

    except InvalidMarksError as error:
        print("Marks Error:", error)

    else:
        print("Student record saved successfully.")

    finally:
        print("Add student operation completed.")


def show_students():
    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            records = file.readlines()

            if not records:
                print("No student records found.")
            else:
                print("\nStudent Records")
                for record in records:
                    name, marks = record.strip().split(",")
                    print(f"Name: {name} | Marks: {marks}")

    except FileNotFoundError:
        print("No records file found. Add a student first.")

    finally:
        print("Read operation completed.")


while True:
    print("\n1. Add Student")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
```

### Example output

``` text
1. Add Student
2. Show Students
3. Exit

Enter your choice: 1
Enter student name: Rahul
Enter marks (0-100): 85
Student record saved successfully.
Add student operation completed.

Enter your choice: 2

Student Records
Name: Rahul | Marks: 85
Read operation completed.
```

------------------------------------------------------------------------

# Part 4: Practice Questions

In questions ko khud code karke practice karein.

1.  `notes.txt` naam ki file create karke apne baare mein 5 lines write
    karein.
2.  Kisi text file ka complete content read karein.
3.  Existing file mein 3 new lines append karein.
4.  `readline()` aur `readlines()` ka difference program se demonstrate
    karein.
5.  User se 2 numbers input lekar division karein. `ZeroDivisionError`
    aur `ValueError` handle karein.
6.  `try-except-else-finally` ka use karke calculator banayein.
7.  `raise` use karke negative age ko reject karein.
8.  `assert` use karke marks ki range 0 se 100 check karein.
9.  `InsufficientBalanceError` naam ki custom exception banayein.
10. Student Record Manager ko modify karke multiple students ke records
    save aur display karein.

------------------------------------------------------------------------

# Quick Revision

  Concept            Purpose
  ------------------ ------------------------------------
  `open()`           File open karna
  `read()`           File ka content read karna
  `readline()`       Ek line read karna
  `readlines()`      Lines ko list mein read karna
  `write()`          String write karna
  `writelines()`     Strings ki list write karna
  `seek()`           File pointer move karna
  `tell()`           Current pointer position dekhna
  `close()`          File close karna
  `try`              Risky code execute karna
  `except`           Exception handle karna
  `else`             Exception na aane par execute hona
  `finally`          Cleanup code execute karna
  `raise`            Manually exception generate karna
  `assert`           Condition verify karna
  Custom Exception   Apna exception class banana

## Important Best Practices

-   File handling mein `with open()` prefer karein.
-   Text files ke liye zaroorat ke hisaab se `encoding="utf-8"` use
    karein.
-   `"w"` mode use karne se pehle yaad rakhein ki existing content
    overwrite ho sakta hai.
-   Specific exceptions handle karein, jaise `ValueError` aur
    `FileNotFoundError`.
-   Empty `except:` avoid karein, kyunki ye unexpected errors ko bhi
    hide kar sakta hai.
-   `assert` ko normal user-input validation ke liye use na karein.
-   Custom exception names ke end mein `Error` lagana common convention
    hai.

**End of README**
