# NumPy for Data Analysis -- Complete Hinglish Guide

## 1. Introduction to Data Analysis

### What is Data Analysis?

Data Analysis ek process hai jisme raw data ko collect, clean, organize,
transform aur analyze kiya jata hai, taaki useful information aur
meaningful conclusions mil sakein.

Example: Ek shop ke paas daily sales ka data hai. Data Analysis ki help
se pata lagaya ja sakta hai: - Kis product ki sales sabse zyada hai? -
Kis month mein sales kam hui? - Average daily sales kitni hain? - Kaunse
products par zyada focus karna chahiye?

### Why is Data Analysis important?

-   Data ke basis par better decisions lene ke liye.
-   Patterns aur trends identify karne ke liye.
-   Errors aur unusual values detect karne ke liye.
-   Business performance samajhne ke liye.
-   Future planning aur forecasting mein help ke liye.

### How does Data Analysis work?

Ek common workflow:

1.  **Data Collection:** CSV, Excel, database, APIs ya other sources se
    data lena.
2.  **Data Cleaning:** Missing values, duplicate records aur incorrect
    values handle karna.
3.  **Data Preparation:** Data ko suitable format mein convert karna.
4.  **Data Analysis:** Calculations, comparisons aur statistical
    analysis karna.
5.  **Visualization:** Charts aur graphs ke through results samajhna.
6.  **Interpretation:** Results se useful conclusions nikalna.

Python mein Data Analysis ke liye commonly NumPy, Pandas, Matplotlib aur
Seaborn libraries use hoti hain.

------------------------------------------------------------------------

## 2. Introduction to NumPy

### What is NumPy?

NumPy ka full form **Numerical Python** hai. Ye Python ki ek library hai
jo numerical calculations aur arrays ke saath efficiently kaam karne ke
liye use hoti hai.

NumPy ka main object `ndarray` hai, jo one-dimensional, two-dimensional
aur multi-dimensional arrays store kar sakta hai.

### Why use NumPy?

Normal Python lists ke comparison mein NumPy arrays numerical operations
ke liye generally faster aur memory-efficient hote hain.

NumPy ke important benefits:

-   Large numerical data par fast calculations.
-   Mathematical aur statistical functions.
-   Multi-dimensional arrays.
-   Indexing aur slicing.
-   Array reshaping aur combining.
-   Linear algebra aur random number operations.
-   Pandas, SciPy aur Machine Learning libraries ke saath integration.

### How to import NumPy?

``` python
import numpy as np
```

`np` NumPy ka commonly used short alias hai.

### Python List vs NumPy Array

``` python
# Python list
numbers_list = [10, 20, 30, 40]

# NumPy array
import numpy as np
numbers_array = np.array([10, 20, 30, 40])

print(numbers_list)
print(numbers_array)
```

NumPy array par direct mathematical operation:

``` python
numbers = np.array([10, 20, 30, 40])

print(numbers + 5)
# [15 25 35 45]

print(numbers * 2)
# [20 40 60 80]
```

Python list ke saath `numbers_list * 2` karne par list repeat hoti hai,
jabki NumPy array ke saath har element multiply hota hai.

------------------------------------------------------------------------

## 3. Installation of Jupyter Notebook

### What is Jupyter Notebook?

Jupyter Notebook ek interactive environment hai jahan Python code,
output, text, equations aur visualizations ko ek hi notebook file mein
likh aur run kar sakte hain.

Notebook file ka extension `.ipynb` hota hai.

### Why use Jupyter Notebook?

-   Code ko small cells mein execute kar sakte hain.
-   Har cell ka output turant dekh sakte hain.
-   Data Analysis aur visualization ke liye useful hai.
-   Code ke saath notes aur explanations bhi likh sakte hain.
-   Experiments aur step-by-step analysis easy ho jata hai.

### How to install Jupyter Notebook?

**Step 1: Python install karein**

Python ko official website se install karein: https://www.python.org/

Installation ke baad terminal ya command prompt mein check karein:

``` bash
python --version
```

Kuch systems par command `python3 --version` hoti hai.

**Step 2: Jupyter Notebook install karein**

``` bash
pip install notebook
```

Agar `pip` command work na kare, to try karein:

``` bash
python -m pip install notebook
```

**Step 3: NumPy install karein**

``` bash
pip install numpy
```

**Step 4: Jupyter Notebook launch karein**

``` bash
jupyter notebook
```

Command run karne ke baad browser mein Jupyter interface open ho sakta
hai.

### How to create a notebook?

1.  Jupyter home page par required folder open karein.
2.  **New** par click karein.
3.  Python kernel select karein.
4.  Code cell mein Python code likhein.
5.  `Shift + Enter` press karke cell execute karein.

Example:

``` python
import numpy as np

arr = np.array([10, 20, 30])
print(arr)
```

------------------------------------------------------------------------

## 4. Working with Google Colab

### What is Google Colab?

Google Colab ek cloud-based notebook environment hai. Ismein browser ke
through Python code likh aur execute kar sakte hain. Local machine par
Jupyter install karna compulsory nahi hai.

Website: https://colab.research.google.com/

### Why use Google Colab?

-   Installation ke bina browser mein Python run kar sakte hain.
-   Google Drive ke saath integration.
-   Notebook easily share kar sakte hain.
-   Supported plans aur availability ke according CPU, GPU ya TPU
    runtime mil sakta hai.
-   Data Analysis aur Machine Learning experiments ke liye useful.

### How to use Google Colab?

1.  Google Colab website open karein.
2.  Google account se sign in karein.
3.  **New Notebook** select karein.
4.  Code cell mein Python code likhein.
5.  Run button ya `Shift + Enter` press karein.

Example:

``` python
import numpy as np

data = np.array([5, 10, 15, 20])

print(data)
print(data.mean())
```

### Google Drive se file access karna

``` python
from google.colab import drive
drive.mount('/content/drive')
```

Authorization complete hone ke baad Drive files ko notebook se access
kiya ja sakta hai.

------------------------------------------------------------------------

## 5. Jupyter Extension in VS Code

### What is the Jupyter Extension?

Visual Studio Code (VS Code) mein Jupyter extension ki help se `.ipynb`
notebooks create, open aur execute kar sakte hain.

### Why use it?

-   Python scripts aur notebooks ek hi editor mein manage kar sakte
    hain.
-   Code cells ko individually run kar sakte hain.
-   Variables aur outputs inspect kar sakte hain.
-   VS Code ke editor, terminal aur debugging features ka use kar sakte
    hain.

### How to set it up?

1.  VS Code install karein: https://code.visualstudio.com/
2.  VS Code open karein.
3.  Extensions panel open karein (`Ctrl + Shift + X`).
4.  **Python** extension search karke install karein.
5.  **Jupyter** extension search karke install karein.
6.  `.ipynb` file create ya open karein.
7.  Kernel select karein, jaise installed Python environment.
8.  Code cell run karein.

Example:

``` python
import numpy as np

values = np.array([12, 18, 25, 30])

print("Total:", np.sum(values))
print("Average:", np.mean(values))
```

------------------------------------------------------------------------

## 6. Creation of NumPy Arrays

### What is an Array?

Array ek data structure hai jisme multiple values ko organized form mein
store kiya jata hai.

NumPy arrays ke common dimensions:

-   **0-D Array:** Single value.
-   **1-D Array:** One-dimensional sequence.
-   **2-D Array:** Rows aur columns wali structure.
-   **3-D Array:** Multiple 2-D arrays ka collection.

### How to create arrays?

NumPy import karein:

``` python
import numpy as np
```

**1. 0-D Array**

``` python
arr = np.array(10)

print(arr)
print(arr.ndim)  # 0
```

**2. 1-D Array**

``` python
arr = np.array([10, 20, 30, 40])

print(arr)
print(arr.ndim)  # 1
```

**3. 2-D Array**

``` python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr)
print(arr.ndim)  # 2
```

**4. 3-D Array**

``` python
arr = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(arr)
print(arr.ndim)  # 3
```

### Useful array creation functions

``` python
np.zeros((2, 3))       # 2 rows, 3 columns; all values 0
np.ones((2, 3))        # all values 1
np.full((2, 2), 7)     # all values 7
np.eye(3)              # 3 x 3 identity matrix
np.arange(1, 10, 2)    # 1, 3, 5, 7, 9
np.linspace(0, 10, 5)  # 0 se 10 ke beech 5 equally spaced values
```

### Array properties

``` python
arr = np.array([[10, 20, 30], [40, 50, 60]])

print(arr.ndim)   # Dimensions
print(arr.shape)  # (2, 3): 2 rows, 3 columns
print(arr.size)   # Total elements: 6
print(arr.dtype)  # Data type
```

------------------------------------------------------------------------

## 7. Indexing and Slicing of NumPy Arrays

### What is Indexing?

Indexing ka use array ke kisi particular element ko access karne ke liye
hota hai. Python mein indexing `0` se start hoti hai.

### Why use Indexing?

Jab kisi array mein se specific value read ya update karni ho, tab
indexing use hoti hai.

### 1-D Array Indexing

``` python
arr = np.array([10, 20, 30, 40, 50])

print(arr[0])   # 10
print(arr[2])   # 30
print(arr[-1])  # 50
```

Value update karna:

``` python
arr[1] = 99
print(arr)
# [10 99 30 40 50]
```

### 2-D Array Indexing

2-D array mein `[row_index, column_index]` use hota hai.

``` python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr[0, 1])  # 20
print(arr[1, 2])  # 60
```

### What is Slicing?

Slicing ka use array ke ek part ya range ko access karne ke liye hota
hai.

Syntax:

``` python
array[start:stop:step]
```

-   `start`: Starting index; default 0.
-   `stop`: Ending index; stop index include nahi hota.
-   `step`: Kitne gap se values select karni hain; default 1.

### 1-D Slicing

``` python
arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[1:4])   # [20 30 40]
print(arr[:3])    # [10 20 30]
print(arr[::2])   # [10 30 50]
print(arr[::-1])  # Reverse order
```

### 2-D Slicing

``` python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[0:2, 1:3])
```

Output:

``` text
[[20 30]
 [50 60]]
```

Is example mein first two rows aur columns ke index 1 se 2 tak select
hue hain.

**Important:** Basic NumPy slicing aksar original array ka view return
karti hai. View mein changes original array ko bhi affect kar sakte
hain. Independent copy chahiye ho to `.copy()` use karein.

``` python
part = arr[0:2, 0:2].copy()
```

------------------------------------------------------------------------

## 8. Mathematical Operations on NumPy Arrays

### What are Mathematical Operations?

NumPy arrays par arithmetic calculations jaise addition, subtraction,
multiplication, division aur power apply karna mathematical operations
kehlata hai.

### Why use them?

Large datasets ke har element par calculations efficiently perform kar
sakte hain, bina manually loops likhe.

### How to perform operations?

``` python
a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print(a + b)   # [12 24 35]
print(a - b)   # [ 8 16 25]
print(a * b)   # [20 80 150]
print(a / b)   # [5. 5. 6.]
print(a ** 2)  # [100 400 900]
print(a % b)   # Remainder
```

### Scalar operations

``` python
arr = np.array([10, 20, 30])

print(arr + 5)
print(arr * 3)
print(arr / 10)
```

### Useful mathematical functions

``` python
arr = np.array([4, 9, 16, 25])

print(np.sqrt(arr))  # Square root
print(np.square(arr))
print(np.abs([-5, -2, 3]))
print(np.round([2.345, 4.678], 2))
print(np.exp([1, 2]))
print(np.log([1, 10]))
```

------------------------------------------------------------------------

## 9. Combining and Splitting Arrays

### What is Combining?

Do ya zyada arrays ko ek array mein join karna combining kehlata hai.

### Why combine arrays?

-   Different data sources ko merge karne ke liye.
-   Rows ya columns add karne ke liye.
-   Related numerical data ko ek structure mein organize karne ke liye.

### How to combine arrays?

**1. `np.concatenate()`**

``` python
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

result = np.concatenate((a, b))
print(result)
# [10 20 30 40 50 60]
```

2-D arrays:

``` python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6]])

print(np.concatenate((a, b), axis=0))
```

`axis=0` rows ke direction mein combine karta hai. `axis=1` columns ke
direction mein combine karta hai, aur uske liye row counts same hone
chahiye.

**2. `np.vstack()` -- Vertical Stack**

``` python
a = np.array([1, 2])
b = np.array([3, 4])

print(np.vstack((a, b)))
```

**3. `np.hstack()` -- Horizontal Stack**

``` python
print(np.hstack((a, b)))
# [1 2 3 4]
```

### What is Splitting?

Ek array ko multiple smaller arrays mein divide karna splitting kehlata
hai.

### Why split arrays?

-   Data ko smaller parts mein process karne ke liye.
-   Dataset ko sections mein divide karne ke liye.
-   Different parts par separate operations perform karne ke liye.

### How to split arrays?

``` python
arr = np.array([10, 20, 30, 40, 50, 60])

parts = np.split(arr, 3)

print(parts)
```

Output:

``` text
[array([10, 20]), array([30, 40]), array([50, 60])]
```

`np.split()` mein equal-sized sections required hote hain. Unequal
sections ke liye `np.array_split()` use kar sakte hain.

``` python
arr = np.array([10, 20, 30, 40, 50])

parts = np.array_split(arr, 3)
print(parts)
```

2-D arrays ke liye:

``` python
arr = np.array([
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8]
])

print(np.vsplit(arr, 2))
print(np.hsplit(arr, 2))
```

------------------------------------------------------------------------

## 10. Search, Sort, Aggregating and Statistical Functions

### A. Searching in Arrays

**What is Searching?**

Array mein kisi particular value ya condition ko satisfy karne wale
elements ke index find karna searching hai.

**Why use it?**

Required values locate karne, conditions check karne aur data filter
karne ke liye.

**How to use `np.where()`?**

``` python
arr = np.array([10, 25, 30, 45, 50])

result = np.where(arr == 30)
print(result)
# (array([2]),)
```

Condition ke basis par indexes:

``` python
print(np.where(arr > 30))
```

`np.isin()` se check karna ki values given collection mein present hain
ya nahi:

``` python
arr = np.array([10, 20, 30, 40, 50])

print(np.isin(arr, [20, 40]))
# [False  True False  True False]
```

### B. Sorting Arrays

**What is Sorting?**

Array ke elements ko ascending ya descending order mein arrange karna
sorting hai.

**Why use it?**

Minimum/maximum values samajhne, ranking aur data organization ke liye.

**How to sort?**

``` python
arr = np.array([50, 10, 40, 20, 30])

print(np.sort(arr))
# [10 20 30 40 50]

print(np.sort(arr)[::-1])
# [50 40 30 20 10]
```

2-D array:

``` python
arr = np.array([
    [30, 10, 20],
    [60, 40, 50]
])

print(np.sort(arr, axis=0))  # Column-wise
print(np.sort(arr, axis=1))  # Row-wise
```

### C. Aggregating Functions

**What is Aggregation?**

Multiple values ko summarize karke ek single result nikalna aggregation
kehlata hai.

**Why use it?**

Large dataset ka total, average, minimum aur maximum quickly calculate
karne ke liye.

``` python
sales = np.array([100, 200, 150, 300, 250])

print(np.sum(sales))   # 1000
print(np.min(sales))   # 100
print(np.max(sales))   # 300
print(np.mean(sales))  # 200.0
print(np.prod([2, 3, 4]))  # 24
```

### D. Statistical Functions

Statistical functions data ka distribution aur variation samajhne mein
help karte hain.

``` python
marks = np.array([60, 70, 80, 90, 100])

print(np.mean(marks))    # Average
print(np.median(marks))  # Middle value
print(np.std(marks))     # Standard deviation
print(np.var(marks))     # Variance
print(np.percentile(marks, 50))  # 50th percentile
```

### Axis ka concept

2-D array mein `axis` decide karta hai ki operation kis direction mein
perform hoga.

``` python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(np.sum(arr, axis=0))  # Column-wise sum: [50 70 90]
print(np.sum(arr, axis=1))  # Row-wise sum: [60 150]
print(np.sum(arr))          # Total sum: 210
```

-   `axis=0`: Rows ke across operation, result column-wise.
-   `axis=1`: Columns ke across operation, result row-wise.
-   `axis=None` (default): Entire array par operation.

------------------------------------------------------------------------

## 11. Filtering Arrays -- Boolean Indexing

### What is Filtering?

Kisi condition ke basis par array se selected elements extract karna
filtering kehlata hai.

### Why use filtering?

-   Required records select karne ke liye.
-   Threshold se above/below values find karne ke liye.
-   Data cleaning aur analysis ke liye.

### How to filter?

``` python
arr = np.array([10, 20, 30, 40, 50])

result = arr[arr > 25]

print(result)
# [30 40 50]
```

Yahan `arr > 25` ek Boolean array banata hai:

``` python
print(arr > 25)
# [False False True True True]
```

NumPy sirf un positions ki values return karta hai jahan condition
`True` hoti hai.

### Multiple conditions

-   AND ke liye `&` use karein.
-   OR ke liye `|` use karein.
-   NOT ke liye `~` use karein.
-   Har condition ko parentheses mein likhein.

``` python
arr = np.array([10, 20, 30, 40, 50, 60])

# Values 20 se badi aur 50 se chhoti
print(arr[(arr > 20) & (arr < 50)])
# [30 40]

# Values 20 se chhoti ya 50 se badi
print(arr[(arr < 20) | (arr > 50)])
# [10 60]
```

### Filtering 2-D arrays

``` python
arr = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

print(arr[arr > 30])
# [40 50 60]
```

------------------------------------------------------------------------

## 12. Masking Arrays

### What is Masking?

Masking mein Boolean condition ke through array ke selected elements ko
identify kiya jata hai. Boolean mask `True` aur `False` values ka array
hota hai.

Boolean indexing mein mask ko directly use karke values select karte
hain. Mask ko alag variable mein store karke multiple operations mein
reuse bhi kar sakte hain.

### Why use Masking?

-   Specific values ko identify karne ke liye.
-   Invalid ya unwanted values ko exclude karne ke liye.
-   Data cleaning aur conditional replacement ke liye.

### How to create a mask?

``` python
arr = np.array([10, 20, 30, 40, 50])

mask = arr > 25

print(mask)
# [False False True True True]

print(arr[mask])
# [30 40 50]
```

### Masking se values replace karna

``` python
arr = np.array([10, 20, 30, 40, 50])

mask = arr > 30
arr[mask] = 0

print(arr)
# [10 20 30 0 0]
```

### `np.where()` se conditional replacement

``` python
marks = np.array([35, 75, 25, 90, 50])

result = np.where(marks >= 40, "Pass", "Fail")

print(result)
# ['Fail' 'Pass' 'Fail' 'Pass' 'Pass']
```

**Difference:** Boolean indexing values ko select karta hai.
`np.where(condition, x, y)` condition ke according `x` ya `y` choose
karta hai.

------------------------------------------------------------------------

## 13. Reshaping Arrays

### What is Reshaping?

Array ke elements ko change kiye bina uski dimensions ya shape change
karna reshaping kehlata hai.

### Why use Reshaping?

-   Data ko required format mein arrange karne ke liye.
-   1-D data ko rows aur columns mein convert karne ke liye.
-   Machine Learning models ke expected input shape ke according data
    prepare karne ke liye.

### How to reshape?

``` python
arr = np.array([1, 2, 3, 4, 5, 6])

new_arr = arr.reshape(2, 3)

print(new_arr)
```

Output:

``` text
[[1 2 3]
 [4 5 6]]
```

Yahan 6 elements ko 2 rows aur 3 columns mein arrange kiya gaya hai.

### Reshape with `-1`

NumPy ek dimension automatically calculate kar sakta hai.

``` python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

print(arr.reshape(2, -1))
# 2 rows, columns automatically calculate
```

### Flattening an Array

Multi-dimensional array ko 1-D array mein convert karna flattening
kehlata hai.

``` python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr.flatten())
# [1 2 3 4 5 6]
```

`flatten()` copy return karta hai. `ravel()` generally view return karne
ki koshish karta hai, jab possible ho.

### Important Rule

Reshape karte waqt total elements same rehne chahiye.

Example:

``` python
arr = np.array([1, 2, 3, 4, 5, 6])

arr.reshape(2, 3)  # Valid: 2 x 3 = 6
# arr.reshape(4, 2)  # Invalid: 4 x 2 = 8
```

------------------------------------------------------------------------

## 14. Broadcasting Arrays

### What is Broadcasting?

Broadcasting NumPy ka mechanism hai jiske through different shapes ke
arrays par arithmetic operations perform kiye ja sakte hain, jab unki
shapes compatible hoti hain.

Simple words mein, NumPy smaller array ko logically expand karke larger
array ke saath operation perform karta hai. Usually actual data copy
karna required nahi hota.

### Why use Broadcasting?

-   Har row ya column par same calculation apply karne ke liye.
-   Loops ke bina numerical operations perform karne ke liye.
-   Different but compatible array shapes ke saath calculations karne ke
    liye.

### How does Broadcasting work?

**Example 1: Array and Scalar**

``` python
arr = np.array([10, 20, 30])

print(arr + 5)
# [15 25 35]
```

Scalar `5` har element ke saath add hota hai.

**Example 2: 1-D and 2-D Array**

``` python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

values = np.array([1, 2, 3])

print(arr + values)
```

Output:

``` text
[[11 22 33]
 [41 52 63]]
```

`values` ki shape `(3,)` hai aur `arr` ki shape `(2, 3)` hai. NumPy 1-D
array ko logically har row par apply karta hai.

### Broadcasting Rules

NumPy shapes ko right side se compare karta hai. Do dimensions
compatible tab hoti hain jab:

1.  Dono dimensions equal hon, ya
2.  Unmein se ek dimension `1` ho.

Agar dimensions compatible nahi hain, to broadcasting error aata hai.

Examples:

  Shape A    Shape B    Result
  ---------- ---------- -----------------------------
  `(2, 3)`   `(3,)`     Compatible; result `(2, 3)`
  `(2, 3)`   `(1, 3)`   Compatible; result `(2, 3)`
  `(2, 3)`   `(2, 1)`   Compatible; result `(2, 3)`
  `(2, 3)`   `(2,)`     Not compatible

### Example 3: Column and Row Broadcasting

``` python
a = np.array([
    [10],
    [20]
])  # Shape: (2, 1)

b = np.array([1, 2, 3])  # Shape: (3,)

print(a + b)
```

Output:

``` text
[[11 12 13]
 [21 22 23]]
```

Yahan `(2, 1)` aur `(3,)` broadcast hokar `(2, 3)` result banate hain.

------------------------------------------------------------------------

## 15. Mini Project -- Sales Data Analysis using NumPy

Is mini project mein ek small sales dataset par NumPy ke different
concepts apply karenge.

### Dataset

``` python
import numpy as np

# Daily sales of 5 products
sales = np.array([1200, 1500, 900, 1800, 1600])

products = np.array([
    "Laptop",
    "Mobile",
    "Keyboard",
    "Monitor",
    "Mouse"
])
```

### 1. Display data

``` python
print("Products:", products)
print("Sales:", sales)
```

### 2. Total and average sales

``` python
print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
```

### 3. Highest and lowest sales

``` python
print("Maximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
```

### 4. Product with highest sales

``` python
index = np.argmax(sales)

print("Top Product:", products[index])
print("Sales:", sales[index])
```

### 5. Filter products with sales above 1200

``` python
mask = sales > 1200

print("Products:", products[mask])
print("Sales:", sales[mask])
```

### 6. Increase all sales by 10%

``` python
updated_sales = sales * 1.10

print(updated_sales)
```

### 7. Sort sales

``` python
print(np.sort(sales))
```

### 8. Reshape sales data

``` python
reshaped_sales = sales.reshape(5, 1)

print(reshaped_sales)
print(reshaped_sales.shape)
```

------------------------------------------------------------------------

## 16. Practice Questions

1.  NumPy kya hai aur Data Analysis mein iska use kyun hota hai?
2.  Python list aur NumPy array mein kya difference hai?
3.  Jupyter Notebook aur Google Colab mein kya difference hai?
4.  NumPy mein 0-D, 1-D aur 2-D arrays create karein.
5.  `np.zeros()`, `np.ones()`, `np.arange()` aur `np.linspace()` ka use
    karein.
6.  Ek 1-D array create karke positive aur negative indexing perform
    karein.
7.  2-D array mein se second row aur third column ka element access
    karein.
8.  Array ko slicing ke through reverse karein.
9.  Do arrays par addition, subtraction, multiplication aur division
    perform karein.
10. Do 2-D arrays ko `concatenate()` aur `vstack()` se combine karein.
11. Ek array ko equal aur unequal parts mein split karein.
12. `np.where()` ka use karke 50 se greater values ke indexes find
    karein.
13. Array ko ascending aur descending order mein sort karein.
14. Ek array ka sum, mean, median, standard deviation aur variance
    calculate karein.
15. Boolean indexing se 40 se greater values filter karein.
16. Boolean mask create karke selected values ko zero se replace karein.
17. 1-D array ko 2-D array mein reshape karein.
18. Broadcasting ka use karke 2-D array ki har row mein ek 1-D array add
    karein.

------------------------------------------------------------------------

## 17. Quick Revision -- Important NumPy Functions

  -----------------------------------------------------------------------
  Function                            Purpose
  ----------------------------------- -----------------------------------
  `np.array()`                        Array create karna

  `np.zeros()`                        Zero-filled array

  `np.ones()`                         One-filled array

  `np.full()`                         Given value se array fill karna

  `np.arange()`                       Range-based array

  `np.linspace()`                     Equally spaced values

  `np.shape()`                        Array ka shape

  `np.ndim()`                         Number of dimensions

  `np.concatenate()`                  Arrays combine karna

  `np.vstack()`                       Vertical stacking

  `np.hstack()`                       Horizontal stacking

  `np.split()`                        Array split karna

  `np.array_split()`                  Unequal sections mein split

  `np.where()`                        Condition ke basis par
                                      indexes/values

  `np.sort()`                         Array sort karna

  `np.sum()`                          Sum calculate karna

  `np.mean()`                         Average calculate karna

  `np.median()`                       Median calculate karna

  `np.min()`                          Minimum value

  `np.max()`                          Maximum value

  `np.std()`                          Standard deviation

  `np.var()`                          Variance

  `np.percentile()`                   Percentile calculate karna

  `np.reshape()`                      Array ka shape change karna

  `np.flatten()`                      1-D form mein convert karna
                                      (method: `arr.flatten()`)
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 18. Conclusion

NumPy Python mein numerical computing aur Data Analysis ki foundation
libraries mein se ek hai. Is guide mein arrays create karna, indexing,
slicing, mathematical operations, combining, splitting, searching,
sorting, aggregation, filtering, masking, reshaping aur broadcasting
cover kiya gaya hai.

In concepts ko small arrays par practice karne ke baad real-world
datasets par apply karna easy ho jata hai. Data Analysis workflow mein
NumPy ke baad Pandas, Matplotlib aur Seaborn jaise tools seekhna useful
rahega.

**Official Documentation:** https://numpy.org/doc/
