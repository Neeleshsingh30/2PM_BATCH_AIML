

# Python Pandas – Complete Learning Guide (Hinglish)

## 1. Introduction to Pandas

### What is Pandas?

Pandas Python ki ek powerful library hai jo data manipulation, data cleaning, data analysis aur data processing ke liye use hoti hai.

Pandas ka use karke hum large datasets ko easily handle kar sakte hain.

Pandas mainly do data structures provide karta hai:

1. Series – One-dimensional data.
2. DataFrame – Two-dimensional tabular data.

### Why use Pandas?

- Large datasets ko handle karne ke liye.
- Missing values ko manage karne ke liye.
- Data cleaning aur preprocessing ke liye.
- Data analysis aur summarization ke liye.
- CSV, Excel aur JSON files read/write karne ke liye.
- Data ko filter, sort, group aur merge karne ke liye.

### How to install Pandas?

```bash
pip install pandas
```

### Import Pandas

```python
import pandas as pd
```

Yahan `pd` Pandas ka short alias hai.

---

## 2. Series & DataFrame

Pandas mein mainly do data structures hote hain.

### A. Series

**What:** Series ek one-dimensional labelled array hota hai. Isme values ke saath index bhi hota hai.

**Why:** Jab hume single column ya one-dimensional data store aur analyze karna hota hai, tab Series use karte hain.

**How:**

```python
import pandas as pd

marks = pd.Series([85, 90, 78, 95, 88])

print(marks)
```

Output:

```text
0    85
1    90
2    78
3    95
4    88
dtype: int64
```

Custom Index:

```python
marks = pd.Series(
    [85, 90, 78],
    index=["A", "B", "C"]
)

print(marks)
```

Output:

```text
A    85
B    90
C    78
dtype: int64
```

Access Series Values:

```python
print(marks["A"])
print(marks.iloc[1])
```

Output:

```text
85
90
```

### B. DataFrame

**What:** DataFrame ek two-dimensional labelled data structure hai, jo rows aur columns ke format mein data store karta hai.

**Why:** Jab hume multiple columns aur records ke saath tabular data handle karna hota hai, tab DataFrame use karte hain.

**How:**

```python
data = {
    "Name": ["Amit", "Rahul", "Priya"],
    "Age": [22, 24, 21],
    "Marks": [85, 90, 95]
}

df = pd.DataFrame(data)

print(df)
```

Output:

```text
    Name  Age  Marks
0   Amit   22     85
1  Rahul   24     90
2  Priya   21     95
```

### Difference between Series and DataFrame

| Series | DataFrame |
|---|---|
| One-dimensional | Two-dimensional |
| Single labelled column | Multiple labelled columns |
| One axis (index) | Two axes (rows and columns) |
| Single column data | Tabular data |

---

## 3. Creation of DataFrames

DataFrame create karne ke multiple methods hain.

### A. Using Dictionary

```python
data = {
    "Name": ["Amit", "Neha", "Raj"],
    "Age": [22, 23, 24],
    "City": ["Surat", "Mumbai", "Delhi"]
}

df = pd.DataFrame(data)

print(df)
```

### B. Using List of Lists

```python
data = [
    ["Amit", 22, "Surat"],
    ["Neha", 23, "Mumbai"],
    ["Raj", 24, "Delhi"]
]

df = pd.DataFrame(
    data,
    columns=["Name", "Age", "City"]
)

print(df)
```

### C. Using List of Dictionaries

```python
data = [
    {"Name": "Amit", "Age": 22},
    {"Name": "Neha", "Age": 23},
    {"Name": "Raj", "Age": 24}
]

df = pd.DataFrame(data)

print(df)
```

### D. Using NumPy Array

```python
import numpy as np

arr = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

df = pd.DataFrame(
    arr,
    columns=["A", "B"]
)

print(df)
```

---

## 4. Exploring Data (Series and DataFrame)

Data analysis start karne se pehle dataset ko explore karna important hota hai.

Example Dataset:

```python
import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha", "Raj"],
    "Age": [22, 24, 21, 23, 25],
    "Salary": [25000, 30000, 28000, 35000, 40000],
    "Department": ["IT", "HR", "IT", "Sales", "HR"]
}

df = pd.DataFrame(data)
```

### Important Functions

**1. head()**

Starting ke records display karta hai.

```python
df.head()
df.head(3)
```

**2. tail()**

Last ke records display karta hai.

```python
df.tail()
df.tail(2)
```

**3. shape**

Rows aur columns ki count return karta hai.

```python
df.shape
```

Output:

```text
(5, 4)
```

**4. columns**

Column names show karta hai.

```python
df.columns
```

**5. index**

DataFrame ka index show karta hai.

```python
df.index
```

**6. dtypes**

Har column ka data type batata hai.

```python
df.dtypes
```

**7. info()**

Dataset ki complete basic information deta hai.

```python
df.info()
```

**8. describe()**

Numerical columns ka statistical summary deta hai.

```python
df.describe()
```

**9. value_counts()**

Series mein unique values ki frequency count karta hai.

```python
df["Department"].value_counts()
```

**10. unique() and nunique()**

```python
df["Department"].unique()
df["Department"].nunique()
```

- `unique()` – Unique values return karta hai.
- `nunique()` – Unique values ki total count return karta hai.

---

## 5. Operations on DataFrames

DataFrame par different operations perform kar sakte hain.

### A. Selecting Columns

```python
df["Name"]
```

Multiple columns:

```python
df[["Name", "Salary"]]
```

### B. Selecting Rows using loc

`loc` label-based selection ke liye use hota hai.

```python
df.loc[0]
```

Multiple rows:

```python
df.loc[0:2]
```

Specific rows and columns:

```python
df.loc[0:2, ["Name", "Salary"]]
```

### C. Selecting Rows using iloc

`iloc` integer-position-based selection ke liye use hota hai.

```python
df.iloc[0]
df.iloc[0:3]
df.iloc[0:3, 0:2]
```

### D. Adding a New Column

```python
df["Bonus"] = df["Salary"] * 0.10

print(df)
```

### E. Updating a Column

```python
df["Age"] = df["Age"] + 1
```

### F. Deleting a Column

```python
df.drop("Bonus", axis=1, inplace=True)
```

### G. Deleting a Row

```python
df.drop(0, axis=0, inplace=True)
```

Note:

- `axis=0` means rows.
- `axis=1` means columns.
- `inplace=True` original DataFrame ko modify karta hai.

---

## 6. Read and Write CSV, JSON and Excel Files

Real-world data mostly external files mein available hota hai.

Pandas different file formats ko read aur write kar sakta hai.

### A. CSV Files

CSV ka full form Comma Separated Values hai.

**Read CSV:**

```python
df = pd.read_csv("data.csv")

print(df)
```

**Write CSV:**

```python
df.to_csv("output.csv", index=False)
```

`index=False` index column ko file mein save hone se rokta hai.

### B. JSON Files

JSON ka full form JavaScript Object Notation hai.

**Read JSON:**

```python
df = pd.read_json("data.json")

print(df)
```

**Write JSON:**

```python
df.to_json(
    "output.json",
    orient="records",
    indent=4
)
```

### C. Excel Files

Excel files ko handle karne ke liye `openpyxl` install kar sakte hain.

```bash
pip install openpyxl
```

**Read Excel:**

```python
df = pd.read_excel("data.xlsx")
```

Specific sheet:

```python
df = pd.read_excel(
    "data.xlsx",
    sheet_name="Sheet1"
)
```

**Write Excel:**

```python
df.to_excel(
    "output.xlsx",
    index=False
)
```

---

## 7. Handling Missing Values, Duplicates and Data Types

Data cleaning Pandas ka important part hai.

### A. Handling Missing Values

Missing values ka matlab hai dataset mein kuch values available nahi hain.

Pandas generally missing values ko `NaN` ya `NA` ke form mein represent karta hai.

Example:

```python
data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha"],
    "Age": [22, None, 21, 23],
    "Salary": [25000, 30000, None, 35000]
}

df = pd.DataFrame(data)

print(df)
```

**1. isnull()**

Missing values identify karta hai.

```python
df.isnull()
```

**2. isnull().sum()**

Har column mein missing values count karta hai.

```python
df.isnull().sum()
```

**3. dropna()**

Missing values wali rows remove karta hai.

```python
df.dropna()
```

**4. fillna()**

Missing values replace karta hai.

```python
df["Age"] = df["Age"].fillna(
    df["Age"].mean()
)
```

Salary mein missing values ko 0 se replace karna:

```python
df["Salary"] = df["Salary"].fillna(0)
```

**5. Forward Fill**

Previous value se missing value fill karta hai.

```python
df.ffill()
```

**6. Backward Fill**

Next available value se missing value fill karta hai.

```python
df.bfill()
```

### B. Handling Duplicates

Duplicate records ka matlab same record ka multiple times present hona.

**Identify duplicates:**

```python
df.duplicated()
```

**Count duplicates:**

```python
df.duplicated().sum()
```

**Remove duplicates:**

```python
df.drop_duplicates(inplace=True)
```

Specific column ke basis par:

```python
df.drop_duplicates(
    subset=["Name"],
    keep="first"
)
```

`keep="first"` first occurrence ko retain karta hai.

### C. Handling Data Types

Data types batate hain ki column mein kis type ka data stored hai.

Common Pandas data types:

| Data Type | Meaning |
|---|---|
| int64 | Integer |
| float64 | Decimal |
| object | Text or mixed data |
| string | Text |
| bool | True / False |
| datetime64 | Date and Time |
| category | Categorical data |

Check Data Types:

```python
df.dtypes
```

Convert Data Types:

```python
df["Age"] = df["Age"].astype("int64")
```

Convert to String:

```python
df["Name"] = df["Name"].astype("string")
```

Convert invalid numerical values safely:

```python
df["Salary"] = pd.to_numeric(
    df["Salary"],
    errors="coerce"
)
```

`errors="coerce"` invalid values ko missing values mein convert kar deta hai.

---

## 8. Handling Dates and Times Using Pandas

Pandas date aur time data ko process karne ke liye useful functions provide karta hai.

### A. Convert Column into Datetime

```python
data = {
    "Name": ["Amit", "Rahul", "Priya"],
    "Joining_Date": [
        "2025-01-10",
        "2025-02-15",
        "2025-03-20"
    ]
}

df = pd.DataFrame(data)

df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"]
)

print(df.dtypes)
```

### B. Extract Date Components

```python
df["Year"] = df["Joining_Date"].dt.year

df["Month"] = df["Joining_Date"].dt.month

df["Day"] = df["Joining_Date"].dt.day

df["Day_Name"] = df["Joining_Date"].dt.day_name()

print(df)
```

### C. Find Current Date

```python
today = pd.Timestamp.today()

print(today)
```

### D. Calculate Date Difference

```python
df["Days"] = (
    pd.Timestamp.today() - df["Joining_Date"]
).dt.days

print(df)
```

### E. Date Filtering

```python
filtered = df[
    df["Joining_Date"] > "2025-02-01"
]

print(filtered)
```

### F. Date Range

```python
dates = pd.date_range(
    start="2025-01-01",
    end="2025-01-10",
    freq="D"
)

print(dates)
```

---

## 9. Summarizing and Visualizing Data

Data summarization se dataset ke important patterns aur statistics samajh aate hain.

### A. Statistical Summary

```python
df.describe()
```

### B. Mean

Average value calculate karta hai.

```python
df["Salary"].mean()
```

Formula:

Mean = Sum of all values / Number of values

### C. Median

Sorted data ki middle value hoti hai.

```python
df["Salary"].median()
```

### D. Mode

Most frequently occurring value.

```python
df["Salary"].mode()
```

### E. Standard Deviation

Data values kitni spread hain, ye batata hai.

```python
df["Salary"].std()
```

### F. Variance

Values ka mean se squared deviation ka average.

```python
df["Salary"].var()
```

### G. Minimum and Maximum

```python
df["Salary"].min()

df["Salary"].max()
```

### H. Data Visualization

Pandas Matplotlib ke through basic visualizations support karta hai.

Install:

```bash
pip install matplotlib
```

**1. Bar Chart**

```python
df["Department"].value_counts().plot(
    kind="bar",
    title="Department Count"
)
```

**2. Histogram**

```python
df["Salary"].plot(
    kind="hist",
    bins=5,
    title="Salary Distribution"
)
```

**3. Line Chart**

```python
df["Salary"].plot(
    kind="line",
    title="Salary Trend"
)
```

**4. Box Plot**

```python
df["Salary"].plot(
    kind="box",
    title="Salary Distribution"
)
```

Display graph:

```python
import matplotlib.pyplot as plt

plt.show()
```

---

## 10. Sorting, Filtering and Aggregation

### A. Sorting

Sorting ka matlab data ko ascending ya descending order mein arrange karna.

**Ascending Order:**

```python
df.sort_values(
    by="Salary",
    ascending=True
)
```

**Descending Order:**

```python
df.sort_values(
    by="Salary",
    ascending=False
)
```

**Multiple Column Sorting:**

```python
df.sort_values(
    by=["Department", "Salary"],
    ascending=[True, False]
)
```

### B. Filtering

Condition ke basis par records select karna filtering kehlata hai.

**Single Condition:**

```python
df[df["Salary"] > 30000]
```

**Multiple Conditions using AND:**

```python
df[
    (df["Salary"] > 25000) &
    (df["Age"] > 22)
]
```

**Multiple Conditions using OR:**

```python
df[
    (df["Department"] == "IT") |
    (df["Department"] == "HR")
]
```

**Using isin():**

```python
df[
    df["Department"].isin(["IT", "HR"])
]
```

**Using between():**

```python
df[
    df["Salary"].between(25000, 35000)
]
```

### C. Aggregation

Aggregation ka matlab multiple values ko summarize karke single result obtain karna.

```python
df["Salary"].sum()

df["Salary"].mean()

df["Salary"].max()

df["Salary"].min()

df["Salary"].count()
```

Multiple aggregations:

```python
df["Salary"].agg([
    "sum",
    "mean",
    "min",
    "max"
])
```

---

## 11. How to Merge and Join Data Using Pandas

Merge aur Join ka use multiple DataFrames ko combine karne ke liye hota hai.

Example:

```python
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Amit", "Rahul", "Priya"]
})

df2 = pd.DataFrame({
    "ID": [1, 2, 4],
    "Salary": [25000, 30000, 35000]
})
```

### A. Inner Merge

Sirf matching records return karta hai.

```python
pd.merge(
    df1,
    df2,
    on="ID",
    how="inner"
)
```

### B. Left Merge

Left DataFrame ke saare records aur matching right records return karta hai.

```python
pd.merge(
    df1,
    df2,
    on="ID",
    how="left"
)
```

### C. Right Merge

Right DataFrame ke saare records return karta hai.

```python
pd.merge(
    df1,
    df2,
    on="ID",
    how="right"
)
```

### D. Outer Merge

Dono DataFrames ke saare records return karta hai.

```python
pd.merge(
    df1,
    df2,
    on="ID",
    how="outer"
)
```

### E. Join

Join generally index ke basis par DataFrames combine karta hai.

```python
df1_index = df1.set_index("ID")

df2_index = df2.set_index("ID")

result = df1_index.join(
    df2_index,
    how="inner"
)

print(result)
```

### Merge vs Join

| Merge | Join |
|---|---|
| Common columns ya keys ke basis par combine | Default mein index ke basis par combine |
| `pd.merge()` use hota hai | `DataFrame.join()` use hota hai |
| Different join types support karta hai | Different join types support karta hai |

---

## 12. Pivoting

Pivoting ka use data ko reshape karne aur summary table banane ke liye hota hai.

Example:

```python
data = {
    "Department": [
        "IT", "IT", "HR", "HR"
    ],
    "Gender": [
        "Male", "Female", "Male", "Female"
    ],
    "Salary": [
        30000, 35000, 25000, 28000
    ]
}

df = pd.DataFrame(data)
```

### A. pivot()

Rows aur columns ko reshape karta hai.

```python
result = df.pivot(
    index="Department",
    columns="Gender",
    values="Salary"
)

print(result)
```

Output:

```text
Gender       Female  Male
Department
HR            28000  25000
IT            35000  30000
```

Note: `pivot()` mein index-column combination unique hona chahiye.

### B. pivot_table()

Duplicate combinations ko aggregation ke through handle karta hai.

```python
result = pd.pivot_table(
    df,
    index="Department",
    columns="Gender",
    values="Salary",
    aggfunc="mean"
)

print(result)
```

### Difference

- `pivot()` – Reshaping without aggregation.
- `pivot_table()` – Reshaping with aggregation.

---

## 13. Re-Indexing & Altering Labels

### A. Re-Indexing

Re-indexing ka matlab DataFrame ka index change karna ya naya index assign karna.

```python
df = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Priya"],
    "Marks": [85, 90, 95]
})

df = df.set_index("Name")

print(df)
```

Reset Index:

```python
df = df.reset_index()

print(df)
```

Custom Index:

```python
df.index = [101, 102, 103]

print(df)
```

### B. Renaming Columns

```python
df.rename(
    columns={
        "Name": "Student_Name",
        "Marks": "Total_Marks"
    },
    inplace=True
)
```

### C. Renaming Index

```python
df.rename(
    index={0: "First", 1: "Second"}
)
```

### D. Changing All Column Labels

```python
df.columns = ["Name", "Score"]
```

---

## 14. GroupBy() & Transform()

### A. GroupBy()

GroupBy ka use same category ke records ko group karke analysis perform karne ke liye hota hai.

Example:

```python
data = {
    "Department": [
        "IT", "IT", "HR", "HR", "Sales"
    ],
    "Salary": [
        30000, 35000, 25000, 28000, 40000
    ]
}

df = pd.DataFrame(data)
```

**1. Group by Department:**

```python
df.groupby("Department")
```

**2. Average Salary:**

```python
df.groupby("Department")["Salary"].mean()
```

**3. Total Salary:**

```python
df.groupby("Department")["Salary"].sum()
```

**4. Multiple Aggregations:**

```python
df.groupby("Department")["Salary"].agg(
    ["mean", "sum", "min", "max", "count"]
)
```

**5. Group by Multiple Columns:**

```python
df.groupby(
    ["Department", "Salary"]
).size()
```

### B. Transform()

Transform ka use group-level calculation ko original DataFrame ki har corresponding row par return karne ke liye hota hai.

Example:

```python
df["Department_Avg"] = (
    df.groupby("Department")["Salary"]
    .transform("mean")
)

print(df)
```

Output:

```text
  Department  Salary  Department_Avg
0         IT   30000         32500.0
1         IT   35000         32500.0
2         HR   25000         26500.0
3         HR   28000         26500.0
4      Sales   40000         40000.0
```

### GroupBy vs Transform

| GroupBy | Transform |
|---|---|
| Groups data | Group-based calculation karta hai |
| Aggregation se fewer rows mil sakti hain | Original rows ke equal output deta hai |
| Department-wise average | Har row mein department average |

---

## 15. Handle Categorical Variables

Categorical variables aise variables hote hain jo limited categories ya groups represent karte hain.

Examples:

- Gender: Male, Female
- Department: IT, HR, Sales
- City: Surat, Mumbai, Delhi
- Rating: Good, Average, Poor

### A. Create Categorical Data

```python
data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha"],
    "Department": ["IT", "HR", "IT", "Sales"]
}

df = pd.DataFrame(data)

df["Department"] = df["Department"].astype(
    "category"
)

print(df.dtypes)
```

### B. Check Categories

```python
df["Department"].cat.categories
```

### C. Add New Categories

```python
df["Department"] = (
    df["Department"].cat.add_categories(["Finance"])
)
```

### D. Remove Unused Categories

```python
df["Department"] = (
    df["Department"].cat.remove_unused_categories()
)
```

### E. Convert Categorical Data into Numerical Data

One-Hot Encoding:

```python
encoded_df = pd.get_dummies(
    df,
    columns=["Department"],
    dtype=int
)

print(encoded_df)
```

Example:

| Department | Department_HR | Department_IT | Department_Sales |
|---|---:|---:|---:|
| IT | 0 | 1 | 0 |
| HR | 1 | 0 | 0 |
| Sales | 0 | 0 | 1 |

---

## 16. Perform Categorical Analysis

Categorical analysis ka use category-wise frequency, distribution aur relationship analyze karne ke liye hota hai.

Example:

```python
data = {
    "Department": [
        "IT", "HR", "IT", "Sales",
        "HR", "IT", "Sales"
    ]
}

df = pd.DataFrame(data)
```

### A. Frequency Count

```python
df["Department"].value_counts()
```

### B. Percentage Distribution

```python
df["Department"].value_counts(
    normalize=True
) * 100
```

### C. Category Count

```python
df["Department"].nunique()
```

### D. Cross Tabulation

Do categorical variables ke beech relationship check karne ke liye.

```python
data = {
    "Department": [
        "IT", "IT", "HR", "HR", "Sales"
    ],
    "Gender": [
        "Male", "Female", "Male", "Female", "Male"
    ]
}

df = pd.DataFrame(data)

result = pd.crosstab(
    df["Department"],
    df["Gender"]
)

print(result)
```

### E. Categorical Visualization

```python
df["Department"].value_counts().plot(
    kind="bar",
    title="Department Distribution"
)

import matplotlib.pyplot as plt

plt.show()
```

---

## 17. Compare and Order Categories

Pandas mein categorical values ko specific order mein arrange aur compare kar sakte hain.

Example:

```python
data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha"],
    "Performance": [
        "Good", "Excellent", "Average", "Poor"
    ]
}

df = pd.DataFrame(data)
```

### A. Define Ordered Categories

```python
categories = [
    "Poor",
    "Average",
    "Good",
    "Excellent"
]

df["Performance"] = pd.Categorical(
    df["Performance"],
    categories=categories,
    ordered=True
)

print(df)
```

### B. Sort Categories

```python
df.sort_values(
    by="Performance"
)
```

Output order:

```text
Poor
Average
Good
Excellent
```

### C. Compare Categories

```python
df["Performance"] > "Average"
```

Output Boolean values return karega.

Note: Ordered categorical data mein comparison defined category order ke basis par hota hai.

### D. Check Ordered Status

```python
df["Performance"].cat.ordered
```

---

## 18. Rename Categories

Categorical values ke existing labels change karne ke liye `rename_categories()` use hota hai.

Example:

```python
data = {
    "Department": [
        "IT", "HR", "Sales", "IT"
    ]
}

df = pd.DataFrame(data)

df["Department"] = df["Department"].astype(
    "category"
)
```

### A. Rename Categories

```python
df["Department"] = (
    df["Department"].cat.rename_categories({
        "IT": "Information Technology",
        "HR": "Human Resources",
        "Sales": "Sales Department"
    })
)

print(df)
```

### B. Rename Using List

```python
df["Department"] = (
    df["Department"].cat.rename_categories([
        "Human Resources",
        "Information Technology",
        "Sales Department"
    ])
)
```

List ka order existing category order ke according hona chahiye.

### C. Difference Between Rename and Replace

**Using replace():**

```python
df["Department"] = df["Department"].replace({
    "IT": "Technology",
    "HR": "Human Resources"
})
```

**Using rename_categories():**

```python
df["Department"] = (
    df["Department"].cat.rename_categories({
        "IT": "Technology"
    })
)
```

Difference:

- `replace()` normal values ko replace kar sakta hai.
- `rename_categories()` specifically categorical labels rename karta hai aur categorical structure maintain karta hai.

---

# Complete Pandas Practice Workflow

Neeche ek practical workflow diya gaya hai jisme Pandas ke important concepts ko combine kiya gaya hai.

### Step 1: Import Libraries

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```

### Step 2: Create Dataset

```python
data = {
    "Employee": [
        "Amit", "Rahul", "Priya", "Neha",
        "Raj", "Amit"
    ],

    "Department": [
        "IT", "HR", "IT", "Sales",
        "HR", "IT"
    ],

    "Age": [
        22, 24, 21, 23, None, 22
    ],

    "Salary": [
        25000, 30000, 28000,
        35000, 40000, 25000
    ],

    "Joining_Date": [
        "2025-01-10",
        "2025-02-15",
        "2025-03-20",
        "2025-04-10",
        "2025-05-15",
        "2025-01-10"
    ]
}

df = pd.DataFrame(data)

print(df)
```

### Step 3: Explore Dataset

```python
print(df.head())

print(df.shape)

print(df.info())

print(df.describe())
```

### Step 4: Handle Missing Values

```python
df["Age"] = df["Age"].fillna(
    df["Age"].median()
)
```

### Step 5: Remove Duplicates

```python
df = df.drop_duplicates()
```

### Step 6: Convert Date Column

```python
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"]
)
```

### Step 7: Extract Date Components

```python
df["Year"] = df["Joining_Date"].dt.year

df["Month"] = df["Joining_Date"].dt.month
```

### Step 8: Filter Data

```python
high_salary = df[df["Salary"] > 30000]

print(high_salary)
```

### Step 9: Sort Data

```python
df = df.sort_values(
    by="Salary",
    ascending=False
)
```

### Step 10: GroupBy Analysis

```python
result = df.groupby(
    "Department"
)["Salary"].mean()

print(result)
```

### Step 11: Visualize Data

```python
df.groupby("Department")["Salary"].mean().plot(
    kind="bar",
    title="Average Salary by Department"
)

plt.ylabel("Average Salary")
plt.show()
```

### Step 12: Save Final Dataset

```python
df.to_csv(
    "cleaned_employee_data.csv",
    index=False
)

df.to_excel(
    "cleaned_employee_data.xlsx",
    index=False
)
```

---

# Important Pandas Functions – Quick Revision

| Function | Purpose |
|---|---|
| `read_csv()` | CSV read karna |
| `read_excel()` | Excel read karna |
| `read_json()` | JSON read karna |
| `to_csv()` | CSV save karna |
| `to_excel()` | Excel save karna |
| `head()` | Starting records |
| `tail()` | Last records |
| `info()` | Dataset information |
| `describe()` | Statistical summary |
| `shape` | Rows and columns count |
| `isnull()` | Missing values identify |
| `fillna()` | Missing values fill |
| `dropna()` | Missing values remove |
| `drop_duplicates()` | Duplicate records remove |
| `astype()` | Data type convert |
| `sort_values()` | Sorting |
| `groupby()` | Group-wise analysis |
| `transform()` | Group-wise calculation with original row alignment |
| `merge()` | DataFrames combine |
| `join()` | Index-based DataFrame combination |
| `pivot()` | Reshape data |
| `pivot_table()` | Reshape with aggregation |
| `value_counts()` | Frequency count |
| `crosstab()` | Categorical relationship |
| `rename()` | Labels rename |
| `reset_index()` | Index reset |
| `set_index()` | New index set |

# Conclusion

Pandas Python ki ek essential library hai jo Data Analysis aur Data Science workflows mein use hoti hai.

Pandas seekhne ke baad aap:

1. Different file formats se data read kar sakte hain.
2. Data cleaning aur preprocessing perform kar sakte hain.
3. Missing aur duplicate values handle kar sakte hain.
4. Data ko filter, sort aur aggregate kar sakte hain.
5. Multiple datasets merge aur join kar sakte hain.
6. GroupBy aur Transform se advanced analysis kar sakte hain.
7. Categorical data ko analyze aur manipulate kar sakte hain.
8. Data visualization ke through insights understand kar sakte hain.

**Practice Tip:** Har topic ke code ko Jupyter Notebook ya Google Colab mein execute karein aur output observe karein. Sirf syntax yaad karne ke bajay different datasets par functions apply karke practice karein.

