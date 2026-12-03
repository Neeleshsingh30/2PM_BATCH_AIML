# Python Object-Oriented Programming (OOP)

A practical guide to Python OOP concepts, from the fundamentals to an
intermediate level.

------------------------------------------------------------------------

## Table of Contents

1.  [What is OOP?](#1-what-is-oop)
2.  [Class and Object](#2-class-and-object)
3.  [`self` and `del`](#3-self-and-del)
4.  [Encapsulation](#4-encapsulation)
5.  [Constructor and Destructor](#5-constructor-and-destructor)
6.  [Types of Inheritance](#6-types-of-inheritance)
7.  [Polymorphism](#7-polymorphism)
    -   [Method Overloading](#method-overloading)
    -   [Method Overriding](#method-overriding)
8.  [`issubclass()` and `super()`](#8-issubclass-and-super)
9.  [Abstraction](#9-abstraction)
10. [Abstract Class and Abstract
    Method](#10-abstract-class-and-abstract-method)
11. [Quick Revision](#11-quick-revision)
12. [Practice Questions](#12-practice-questions)

------------------------------------------------------------------------

## 1. What is OOP?

**OOP (Object-Oriented Programming)** is a programming approach in which
we organize code using **classes and objects**. It helps us structure
large programs, reuse code, and keep related data and behavior together.

Simple way to understand: imagine a school management system. A student
has data such as name, roll number, and marks. A student can also
perform actions such as displaying details or calculating a result. OOP
lets us represent these real-world entities in code.

Python's four commonly discussed OOP principles are:

  -----------------------------------------------------------------------
  Principle                           Meaning
  ----------------------------------- -----------------------------------
  Encapsulation                       Keep data and the methods that work
                                      on it together; control access to
                                      internal data.

  Inheritance                         Create a new class using the
                                      features of an existing class.

  Polymorphism                        Use a common interface or method
                                      name for different behaviors.

  Abstraction                         Expose essential operations while
                                      hiding implementation details.
  -----------------------------------------------------------------------

### Why use OOP?

-   **Code reusability:** existing classes can be reused.
-   **Maintainability:** related code stays organized.
-   **Extensibility:** new features can be added with less duplication.
-   **Data protection:** controlled access to an object's internal state
    is possible.

------------------------------------------------------------------------

## 2. Class and Object

### What is a class?

A **class** is a blueprint or template that defines what data
(attributes) and behavior (methods) its objects can have.

For example, a `Student` class can define attributes such as `name` and
`marks`, and a method such as `show_details()`.

### What is an object?

An **object** is an instance of a class. The class defines the
structure; each object holds its own values.

Think of a class as a house plan and objects as the actual houses built
using that plan. All houses may follow the same plan, but their owners
or colors can be different.

### Syntax and example

``` python
class Student:
    def show_details(self):
        print("Student details")


student1 = Student()  # Creating an object
student2 = Student()  # Creating another object

student1.show_details()
student2.show_details()
```

**Output:**

``` text
Student details
Student details
```

### Attributes and methods

-   **Attribute:** a variable associated with a class or object; it
    stores data.
-   **Method:** a function defined inside a class; it describes
    behavior.

``` python
class Student:
    school = "ABC School"  # Class attribute: shared by the class

    def __init__(self, name, marks):
        self.name = name       # Instance attribute
        self.marks = marks

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"School: {self.school}")


student1 = Student("Aman", 85)
student2 = Student("Riya", 92)

student1.show_details()
print("---")
student2.show_details()
```

**Output:**

``` text
Name: Aman
Marks: 85
School: ABC School
---
Name: Riya
Marks: 92
School: ABC School
```

Here, `name` and `marks` are instance attributes, so each object can
have different values. `school` is a class attribute shared by instances
unless overridden on an instance.

### Important points

-   A class is defined using the `class` keyword.
-   Objects are created by calling the class, for example `Student()`.
-   One class can have many objects.
-   Each object has its own instance data.

------------------------------------------------------------------------

## 3. `self` and `del`

### What is `self`?

`self` refers to the **current object** on which an instance method is
being called. It lets a method access that object's attributes and other
methods.

`self` is a naming convention, not a reserved keyword. However, using
the name `self` is the standard Python practice.

``` python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(self.name, self.salary)


emp1 = Employee("Neha", 50000)
emp2 = Employee("Rahul", 60000)

emp1.show_details()
emp2.show_details()
```

**Output:**

``` text
Neha 50000
Rahul 60000
```

When we write `emp1.show_details()`, Python automatically passes `emp1`
as the first argument to the method. Conceptually, this is similar to
`Employee.show_details(emp1)`.

Without `self`, an instance method would not know which object's `name`
or `salary` it should use.

### What is `del`?

`del` is a Python statement used to delete a name, an object attribute,
or an item from a collection.

``` python
class Student:
    def __init__(self, name):
        self.name = name


student = Student("Aman")
print(student.name)

del student.name
# print(student.name)  # AttributeError: name no longer exists
```

We can also delete a variable name:

``` python
number = 100
del number
# print(number)  # NameError: number is no longer defined
```

**Important distinction:** `del student` removes the variable name
`student`; it does not guarantee that the object is immediately
destroyed. If another reference to the object exists, the object can
still be used. Python manages object memory automatically.

------------------------------------------------------------------------

## 4. Encapsulation

**Encapsulation** means combining data and the methods that operate on
that data inside a class, while controlling how the internal data is
accessed or changed.

Imagine a bank account. A user should not be able to set the account
balance to an invalid value directly. Instead, the class can provide
methods such as `deposit()` and `withdraw()` to validate changes.

### Naming conventions in Python

Python does not enforce Java-style private access modifiers. It uses
naming conventions:

  -----------------------------------------------------------------------
  Style                   Example                 Meaning
  ----------------------- ----------------------- -----------------------
  Public                  `name`                  Intended for normal
                                                  access from anywhere.

  Protected (convention)  `_balance`              Intended for internal
                                                  use and subclasses;
                                                  still accessible.

  Private (name mangling) `__balance`             Python changes the
                                                  attribute name
                                                  internally to reduce
                                                  accidental access/name
                                                  clashes. It is not
                                                  absolute security.
  -----------------------------------------------------------------------

### Example: controlled access to balance

``` python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
            return

        self.__balance += amount
        print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Withdrawal successful")

    def get_balance(self):
        return self.__balance


account = BankAccount("Aman", 5000)

account.deposit(1000)
account.withdraw(2000)
print("Current balance:", account.get_balance())
```

**Output:**

``` text
Deposit successful
Withdrawal successful
Current balance: 4000
```

`__balance` is intended to be accessed through the class's methods
rather than changed directly. Python name-mangles it (roughly to
`_BankAccount__balance`), but this mechanism is not a security boundary.

### Why is encapsulation useful?

1.  It helps protect an object's state from accidental changes.
2.  It allows validation before data is updated.
3.  It keeps implementation details inside the class.
4.  It makes code easier to maintain.

### Using a property

A `property` gives attribute-style access while allowing validation:

``` python
class Product:
    def __init__(self, price):
        self.price = price  # Calls the setter

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self.__price = value


item = Product(250)
print(item.price)

item.price = 300
print(item.price)
```

**Output:**

``` text
250
300
```

------------------------------------------------------------------------

## 5. Constructor and Destructor

### Constructor: `__init__()`

A constructor is commonly described as the method used to initialize a
newly created object's attributes. In Python, `__init__()` is the
**initializer**: Python calls it automatically after creating the
object.

``` python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Student object initialized")

    def show_details(self):
        print(self.name, self.age)


student = Student("Priya", 21)
student.show_details()
```

**Output:**

``` text
Student object initialized
Priya 21
```

When `Student("Priya", 21)` is executed, Python creates the object and
then calls `__init__()` to initialize it.

### Types of constructors (common teaching classification)

**1. Default-style initializer**

An initializer with no extra required arguments (apart from `self`)
provides default values.

``` python
class Student:
    def __init__(self):
        self.name = "Unknown"
        self.age = 0


student = Student()
print(student.name, student.age)
```

**2. Parameterized initializer**

An initializer accepts values while creating the object.

``` python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


student = Student("Aman", 20)
print(student.name, student.age)
```

Python does not support multiple `__init__` definitions as traditional
constructor overloading. A later definition replaces an earlier one. Use
default arguments or other techniques when different sets of inputs are
needed.

### Destructor: `__del__()`

`__del__()` is a finalizer method that may be called when an object is
about to be garbage-collected.

``` python
class Demo:
    def __init__(self):
        print("Object initialized")

    def __del__(self):
        print("Finalizer called")


obj = Demo()
del obj
```

**Possible output:**

``` text
Object initialized
Finalizer called
```

The finalizer timing is not guaranteed in every situation. Other
references may still exist, and program shutdown can affect when or
whether finalization happens. Therefore, do not rely on `__del__()` for
important cleanup such as closing files or database connections. Prefer
context managers (`with`) or explicit `close()` methods.

### Constructor vs destructor

  -----------------------------------------------------------------------
  Constructor / initializer           Destructor / finalizer
  ----------------------------------- -----------------------------------
  Commonly refers to `__init__()` in  Refers to `__del__()`
  Python teaching                     

  Initializes object attributes       May run during object finalization

  Called automatically during object  Timing is not guaranteed
  initialization                      

  Commonly accepts initialization     Normally takes `self`
  arguments                           
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 6. Types of Inheritance

**Inheritance** allows one class (child/derived class) to reuse or
extend the attributes and methods of another class (parent/base class).

Example: `Dog` is an `Animal`. A dog can use general animal behavior and
also define its own behavior.

### 1. Single inheritance

One child class inherits from one parent class.

``` python
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog = Dog()
dog.eat()
dog.bark()
```

**Output:**

``` text
Animal is eating
Dog is barking
```

### 2. Multiple inheritance

One child class inherits from more than one parent class.

``` python
class Father:
    def gardening(self):
        print("Gardening skills")


class Mother:
    def cooking(self):
        print("Cooking skills")


class Child(Father, Mother):
    def playing(self):
        print("Playing")


child = Child()
child.gardening()
child.cooking()
child.playing()
```

**Output:**

``` text
Gardening skills
Cooking skills
Playing
```

Python uses the **Method Resolution Order (MRO)** to decide where to
look for a method when multiple parent classes are involved.

### 3. Multilevel inheritance

A class inherits from a child class, creating a chain of inheritance.

``` python
class Grandparent:
    def house(self):
        print("Family house")


class Parent(Grandparent):
    def car(self):
        print("Family car")


class Child(Parent):
    def bike(self):
        print("Child's bike")


child = Child()
child.house()
child.car()
child.bike()
```

**Output:**

``` text
Family house
Family car
Child's bike
```

### 4. Hierarchical inheritance

Multiple child classes inherit from the same parent class.

``` python
class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def drive(self):
        print("Car is driving")


class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")


car = Car()
bike = Bike()

car.start()
car.drive()

bike.start()
bike.ride()
```

Both `Car` and `Bike` can use the `start()` method from `Vehicle`.

### 5. Hybrid inheritance

Hybrid inheritance is a combination of two or more inheritance types.

``` python
class Person:
    def show_person(self):
        print("Person details")


class Student(Person):
    def study(self):
        print("Studying")


class Employee(Person):
    def work(self):
        print("Working")


class TeachingAssistant(Student, Employee):
    def assist(self):
        print("Assisting in class")


ta = TeachingAssistant()
ta.show_person()
ta.study()
ta.work()
ta.assist()
```

This combines hierarchical inheritance (`Student` and `Employee` from
`Person`) with multiple inheritance (`TeachingAssistant` from both).

### Inheritance summary

  Type           Structure
  -------------- ----------------------------------
  Single         One parent → one child
  Multiple       Multiple parents → one child
  Multilevel     Grandparent → parent → child
  Hierarchical   One parent → multiple children
  Hybrid         Combination of inheritance types

------------------------------------------------------------------------

## 7. Polymorphism

**Polymorphism** means "many forms." In programming, the same operation
or method name can behave differently depending on the object or the
arguments involved.

For example, `+` adds numbers but joins strings:

``` python
print(10 + 20)          # 30
print("Hello " + "Python")  # Hello Python
```

Two important concepts often taught under polymorphism are method
overloading and method overriding.

### Method overloading

Method overloading means using the same method name with different
parameter lists. Languages such as Java support this directly. **Python
does not support traditional method overloading by defining multiple
methods with the same name**: the latest definition replaces the
previous one.

In Python, similar behavior can be achieved using default arguments,
`*args`, or type-based logic.

**Example using default arguments:**

``` python
class Calculator:
    def add(self, a, b=0, c=0):
        return a + b + c


calc = Calculator()

print(calc.add(10, 20))
print(calc.add(10, 20, 30))
print(calc.add(10))
```

**Output:**

``` text
30
60
10
```

**Example using `*args`:**

``` python
class Calculator:
    def add(self, *numbers):
        return sum(numbers)


calc = Calculator()

print(calc.add(10, 20))
print(calc.add(10, 20, 30))
print(calc.add(1, 2, 3, 4, 5))
```

**Output:**

``` text
30
60
15
```

### Method overriding

Method overriding happens when a child class defines a method with the
same name as a method in its parent class. When called on the child
object, the child's implementation is used.

``` python
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()
```

**Output:**

``` text
Dog barks
Cat meows
```

The same method name, `sound()`, produces different behavior for
different objects.

### Overloading vs overriding

  -----------------------------------------------------------------------
  Method overloading                  Method overriding
  ----------------------------------- -----------------------------------
  Same method name with different     Child redefines a parent method
  parameter patterns                  

  Python does not provide traditional Supported in Python
  signature-based overloading         

  Can be approximated with defaults   Uses inheritance
  or `*args`                          

  Often about handling different      Often about specializing inherited
  input counts/types                  behavior
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 8. `issubclass()` and `super()`

### `issubclass()`

`issubclass()` is a built-in Python function. It checks whether a class
is a subclass of another class (or of any class in a tuple of classes).

**Syntax:**

``` python
issubclass(ChildClass, ParentClass)
```

It returns `True` or `False`.

``` python
class Animal:
    pass


class Dog(Animal):
    pass


class Vehicle:
    pass


print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))
print(issubclass(Dog, Vehicle))
```

**Output:**

``` text
True
False
False
```

Note: `issubclass()` expects class objects, not ordinary instances. Use
`isinstance()` when you want to check an object's type.

### `super()`

`super()` provides a way to call the next implementation of a method in
the method resolution order (MRO). It is commonly used by a child class
to extend a parent's initializer or method.

``` python
class Person:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, name, roll_number):
        super().__init__(name)
        self.roll_number = roll_number

    def show(self):
        super().show()
        print("Roll number:", self.roll_number)


student = Student("Aman", 101)
student.show()
```

**Output:**

``` text
Name: Aman
Roll number: 101
```

Here: - `super().__init__(name)` calls the next initializer in the MRO
and initializes `name`. - `super().show()` reuses the parent's `show()`
method. - The child class adds its own `roll_number` and extra display
behavior.

`super()` is especially important in multiple inheritance because it
follows the MRO rather than simply naming one specific parent class.

------------------------------------------------------------------------

## 9. Abstraction

**Abstraction** means showing only the essential features of an object
and hiding the internal implementation details.

Real-world example: when using an ATM, a user selects options such as
withdraw or check balance. The user does not need to know the internal
banking server logic, database queries, or transaction processing.

In code, abstraction helps define **what an object should do**, while
implementation details describe **how it does it**.

### Why use abstraction?

-   Reduces complexity for the user of a class.
-   Defines a common structure for related classes.
-   Separates required behavior from implementation details.
-   Makes large applications easier to extend and maintain.

In Python, abstraction is commonly implemented with the `abc` module and
abstract base classes.

------------------------------------------------------------------------

## 10. Abstract Class and Abstract Method

### What is an abstract class?

An **abstract class** is a class designed to act as a base for other
classes. It can define common behavior and require child classes to
implement particular methods.

In Python, abstract base classes are commonly created using `ABC` from
the `abc` module.

An abstract class cannot be instantiated while it has unimplemented
abstract methods.

### What is an abstract method?

An **abstract method** is a method declared in an abstract base class
using the `@abstractmethod` decorator. A concrete child class must
implement it before its objects can be created.

### Example

``` python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def description(self):
        print("This is a shape")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


rectangle = Rectangle(10, 5)
circle = Circle(7)

print("Rectangle area:", rectangle.area())
print("Circle area:", circle.area())
rectangle.description()
```

**Output:**

``` text
Rectangle area: 50
Circle area: 153.86
This is a shape
```

### What happens if we instantiate the abstract class?

``` python
shape = Shape()
```

Python raises a `TypeError` because `Shape` still has an abstract
method, `area()`, that has not been implemented.

### What happens if a child class does not implement the abstract method?

``` python
class Triangle(Shape):
    pass


triangle = Triangle()  # TypeError: abstract method area is not implemented
```

The child class must implement `area()` before it can be instantiated.

### Abstract class vs normal class

  -----------------------------------------------------------------------
  Abstract class                      Normal (concrete) class
  ----------------------------------- -----------------------------------
  Designed as a base/contract for     Can be used directly to create
  other classes                       objects

  May contain abstract methods and    Can contain regular methods
  implemented methods                 

  Cannot be instantiated while        Can be instantiated if its
  abstract methods remain             initializer permits it
  unimplemented                       

  Commonly created with `ABC`         Does not need to inherit from `ABC`
  -----------------------------------------------------------------------

### Abstract method vs normal method

  -----------------------------------------------------------------------
  Abstract method                     Normal method
  ----------------------------------- -----------------------------------
  Declared with `@abstractmethod`     No abstract decorator is required

  Requires concrete subclasses to     Can be inherited and used as-is
  provide an implementation           

  Defines required behavior           Provides actual behavior
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 11. Quick Revision

  -----------------------------------------------------------------------
  Topic                               Remember
  ----------------------------------- -----------------------------------
  Class                               Blueprint for creating objects

  Object                              Instance of a class

  `self`                              Reference to the current instance

  `del`                               Deletes a name, attribute, or item;
                                      does not guarantee immediate object
                                      destruction

  Encapsulation                       Bundles data and behavior and
                                      controls access to internal state

  `__init__()`                        Initializes a newly created object

  `__del__()`                         Finalizer; execution timing is not
                                      guaranteed

  Inheritance                         Reuses and extends another class

  Polymorphism                        Same interface/operation, different
                                      behavior

  Overloading                         Python approximates it with
                                      defaults or `*args`; no traditional
                                      duplicate-signature methods

  Overriding                          Child class provides its own
                                      version of an inherited method

  `issubclass()`                      Checks a class's inheritance
                                      relationship

  `super()`                           Calls the next implementation in
                                      the MRO

  Abstraction                         Hides implementation details and
                                      exposes essential behavior

  Abstract class                      Base class that can define required
                                      behavior

  Abstract method                     Method that concrete subclasses
                                      must implement
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 12. Practice Questions

Try answering these questions and writing the code yourself.

### Beginner

1.  What is OOP, and why do we use it?
2.  What is the difference between a class and an object?
3.  What are attributes and methods?
4.  What is the purpose of `self`?
5.  What does the `del` statement do?
6.  What is `__init__()`?
7.  What is the difference between a class attribute and an instance
    attribute?

### Intermediate

8.  What is encapsulation? Demonstrate it with a bank account example.
9.  What is the difference between public, protected-by-convention, and
    private-style attributes in Python?
10. Explain the five common types of inheritance with examples.
11. What is polymorphism?
12. Does Python support traditional method overloading? Explain how
    default arguments can provide similar behavior.
13. What is method overriding?
14. What is the difference between `issubclass()` and `isinstance()`?
15. Why and when do we use `super()`?
16. What is abstraction?
17. What is an abstract class?
18. What is the role of `ABC` and `@abstractmethod`?
19. Can an abstract class contain a normal method?
20. What happens if a child class does not implement all inherited
    abstract methods?

### Coding exercises

**Exercise 1: Student class**

Create a `Student` class with `name`, `roll_number`, and `marks`. Add a
method that displays all details. Create at least two objects.

**Exercise 2: Bank account**

Create a `BankAccount` class with a private-style balance attribute. Add
`deposit()`, `withdraw()`, and `get_balance()` methods. Reject zero or
negative transactions and withdrawals greater than the balance.

**Exercise 3: Inheritance**

Create a parent class `Vehicle` with a `start()` method. Create `Car`
and `Bike` child classes with their own methods. Demonstrate
hierarchical inheritance.

**Exercise 4: Method overriding**

Create a parent class `Notification` with a `send()` method. Override it
in `EmailNotification` and `SMSNotification`.

**Exercise 5: Abstract class**

Create an abstract class `Payment` with an abstract `pay(amount)`
method. Implement it in `CardPayment` and `UPIPayment`.

------------------------------------------------------------------------

## Final Note

The best way to understand OOP is to write each example, run it, change
the values, and observe the output. After completing the exercises, try
combining inheritance, encapsulation, polymorphism, and abstraction in
one small project---for example, a student management system or a
payment application.
