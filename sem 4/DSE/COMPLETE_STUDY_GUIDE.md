# DSE Sem 4 - Complete Study Guide

**Course:** Data Science Elective - Semester 4  
**Focus:** Data Analysis and Visualization using Python  
**Total Content:** 4 Units, 7 Assignments, 6 Previous Year Papers  
**Last Updated:** May 2026

---

## Table of Contents

1. [Overview](#overview)
2. [Unit 1: Introduction to Basic Statistics and Analysis](#unit-1-introduction-to-basic-statistics-and-analysis)
3. [Unit 2: Array Manipulation Using NumPy](#unit-2-array-manipulation-using-numpy)
4. [Unit 3: Data Manipulation Using Pandas](#unit-3-data-manipulation-using-pandas)
5. [Unit 4: Plotting and Visualization](#unit-4-plotting-and-visualization)
6. [Question Patterns and Problem Types](#question-patterns-and-problem-types)
7. [Assignment Structure](#assignment-structure)
8. [Exam Patterns and Trends](#exam-patterns-and-trends)
9. [Key Concepts for Success](#key-concepts-for-success)
10. [Study Strategy](#study-strategy)

---

## Overview

### What is DSE Sem 4?

**DSE Sem 4** (Data Science Elective - Semester 4) is a comprehensive, hands-on course that teaches students practical data science skills. The course emphasizes learning how to:

- Collect and prepare data
- Perform statistical analysis
- Manipulate arrays and DataFrames using Python libraries
- Clean and wrangle data
- Perform exploratory data analysis (EDA)
- Create professional data visualizations
- Analyze real-world datasets

### Course Philosophy

The course follows a **practical, hands-on approach** with emphasis on:
- Writing working code to solve real problems
- Understanding data manipulation at scale
- Creating meaningful visualizations
- Analyzing real datasets to extract insights

### Key Python Libraries

1. **NumPy** - Array operations and numerical computing
2. **Pandas** - Data manipulation and analysis (50% of course focus)
3. **Matplotlib** - Core visualization library
4. **Seaborn** - Statistical visualization built on Matplotlib

---

## Unit 1: Introduction to Basic Statistics and Analysis

### 1.1 Fundamentals of Data Analysis and Types of Data

#### Data Distributions

**Unimodal Distribution**
- Single peak in the distribution
- Most common value is the mode
- Example: Heights of adult males typically follow a single peak

**Bimodal Distribution**
- Two distinct peaks in the distribution
- Two modes present
- Example: Plant heights could be bimodal if two species are mixed

**Multimodal Distribution**
- Three or more distinct peaks
- Multiple modes
- Example: Test scores across multiple classes

#### Sampling Methods

**Simple Random Sampling**
- Every element has equal probability of selection
- No bias in selection
- Use when: Population is homogeneous and easily accessible
- Python: `np.random.choice()` with `replace=False`

**Stratified Sampling**
- Divide population into strata (groups)
- Sample proportionally from each stratum
- Use when: Population has distinct subgroups
- Ensures representation from all groups

**Systematic Sampling**
- Select every k-th element from sorted population
- k = Total Population Size / Sample Size
- Use when: Population is ordered
- Simple to implement

**Cluster Sampling**
- Divide population into clusters
- Randomly select entire clusters
- Use when: Population is geographically dispersed
- Cost-effective for large populations

#### Data Classification

**Qualitative vs Quantitative**

| Aspect | Qualitative | Quantitative |
|--------|------------|-------------|
| Nature | Descriptive | Numerical |
| Examples | Colors, categories, names | Heights, prices, counts |
| Measurement | Cannot be measured directly | Measurable in units |
| Analysis | Thematic, categorical | Statistical, mathematical |

**Data Types by Measurement Level**

1. **Nominal Data**
   - Categories without any order
   - Examples: Colors (red, blue, green), Genres (action, comedy, drama)
   - Operations: Counting, mode, chi-square test
   - Encoding: One-hot encoding for ML

2. **Ordinal Data**
   - Ordered categories with meaningful sequence
   - Examples: Ratings (poor, fair, good, excellent), Education (high school, bachelor, master)
   - Operations: Median, percentiles, Spearman correlation
   - Cannot assume equal intervals between values

3. **Interval Data**
   - Numerical with equal intervals between values
   - No true zero point (zero doesn't mean absence)
   - Examples: Temperature in Celsius (-10°C to 10°C), IQ scores
   - Operations: Mean, standard deviation, Pearson correlation
   - Cannot multiply or divide meaningfully

4. **Ratio Data**
   - Numerical with equal intervals AND a true zero point
   - Zero indicates absence of the property
   - Examples: Weight (0 kg means no weight), Income (0 means no income)
   - Operations: All statistical operations valid
   - Can multiply and divide meaningfully (2kg is twice 1kg)

#### Data Analysis Process Steps

```
1. DATA COLLECTION
   ↓
2. DATA CLEANING & PREPARATION
   ├─ Handle missing values
   ├─ Remove duplicates
   ├─ Fix data type issues
   └─ Handle outliers
   ↓
3. DATA EXPLORATION & ANALYSIS
   ├─ Descriptive statistics
   ├─ Correlation analysis
   ├─ Distribution analysis
   └─ Grouping & aggregation
   ↓
4. DATA VISUALIZATION
   ├─ Create plots
   ├─ Identify patterns
   └─ Communicate findings
   ↓
5. INTERPRETATION & REPORTING
   ├─ Draw conclusions
   ├─ Make recommendations
   └─ Document findings
```

### 1.2 Correlation and Covariance

#### Covariance

**Definition:** Measure of how two variables change together

**Formula:**
```
Cov(X, Y) = Σ[(Xi - mean_X) × (Yi - mean_Y)] / (n - 1)
```

**Interpretation:**
- **Positive covariance:** Both variables increase together
- **Negative covariance:** One increases while other decreases
- **Zero covariance:** No linear relationship
- **Limitation:** Magnitude depends on variable scales

**Covariance Matrix:**
- Square matrix showing covariances between all variable pairs
- Diagonal contains variances of each variable
- Symmetric matrix (Cov(X,Y) = Cov(Y,X))

**Python Example:**
```python
import numpy as np
import pandas as pd

data = {'X': [1, 2, 3, 4, 5], 'Y': [2, 4, 5, 4, 6]}
df = pd.DataFrame(data)
cov_matrix = df.cov()
# or
cov_xy = np.cov(df['X'], df['Y'])
```

#### Pearson Correlation Coefficient

**Definition:** Standardized measure of linear relationship between two variables

**Formula:**
```
r = Cov(X, Y) / (σX × σY)
where σ is standard deviation
```

**Range:** -1 to +1

**Interpretation:**
- **r = 1:** Perfect positive correlation
- **r = -1:** Perfect negative correlation
- **r = 0:** No linear correlation
- **r = 0.7 to 0.9:** Strong correlation
- **r = 0.3 to 0.7:** Moderate correlation
- **r = 0 to 0.3:** Weak correlation

**Scatter Plot Patterns:**
```
Strong Positive (r ≈ 0.9):    Weak Negative (r ≈ -0.3):
    Y                              Y
    ^                              ^
    |   *                          |  *   *
    |    *                         |   *
    |     *                        |    * *
    |      *                       |     *
    +--------> X                   +--------> X

No Correlation (r ≈ 0):
    Y
    ^
    |  * *  *
    | *   *
    |  * * *
    |    *
    +--------> X
```

**Python Example:**
```python
import pandas as pd

# Pearson correlation
correlation = df.corr()  # Returns correlation matrix
corr_xy = df['X'].corr(df['Y'])  # Single correlation

# Using NumPy
r = np.corrcoef(df['X'], df['Y'])[0, 1]
```

#### Difference Between Correlation and Covariance

| Aspect | Covariance | Correlation |
|--------|-----------|------------|
| Range | -∞ to +∞ | -1 to +1 |
| Standardized | No | Yes (scaled by std dev) |
| Interpretability | Difficult (units dependent) | Easy (scale-free) |
| Magnitude Meaning | Depends on data scale | Standard interpretation |
| Use Case | Mathematical calculations | Data exploration, comparison |

### 1.3 Python Basics and Built-in Structures

#### Data Types and Mutability

**Immutable Objects (Cannot be changed after creation):**
```python
# Strings
s = "hello"
# s[0] = 'H'  # Error!
s = "Hello"  # Must reassign

# Tuples
t = (1, 2, 3)
# t[0] = 5  # Error!

# Numbers
x = 5
x = 6  # Actually creates new object, doesn't modify
```

**Mutable Objects (Can be changed after creation):**
```python
# Lists
lst = [1, 2, 3]
lst[0] = 5  # Works! lst = [5, 2, 3]

# Dictionaries
d = {'a': 1, 'b': 2}
d['a'] = 10  # Works!

# Sets
s = {1, 2, 3}
s.add(4)  # Works!
```

#### Generator Functions and yield

**Purpose:** Create functions that produce values one at a time (lazy evaluation)

**Advantages:**
- Memory efficient (doesn't store all values at once)
- Can represent infinite sequences
- Allows pausing and resuming execution

**Syntax:**
```python
def number_generator(n):
    for i in range(n):
        yield i  # Pause here, return i

# Usage
gen = number_generator(5)
print(next(gen))  # Output: 0
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2

# Or iterate over it
for num in number_generator(3):
    print(num)  # Output: 0, 1, 2
```

**Real-world Example:**
```python
def fibonacci_generator(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

# Generate first 10 Fibonacci numbers
for fib in fibonacci_generator(10):
    print(fib)  # 0 1 1 2 3 5 8 13 21 34
```

#### List Comprehensions

**Syntax:**
```python
[expression for item in iterable if condition]
```

**Examples:**
```python
# Create list of squares
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# Filter even numbers
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# Nested comprehension
matrix = [[x*y for x in range(3)] for y in range(3)]
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]

# String manipulation
words = ["hello", "world"]
caps = [w.upper() for w in words]  # ['HELLO', 'WORLD']
```

#### String Operations

**Common Methods:**
```python
s = "  Hello World  "

# Case conversion
s.upper()          # "  HELLO WORLD  "
s.lower()          # "  hello world  "
s.capitalize()     # "  hello world  " (only first char)
s.title()          # "  Hello World  " (capitalize each word)

# Trimming whitespace
s.strip()          # "Hello World" (both ends)
s.lstrip()         # "Hello World  " (left end)
s.rstrip()         # "  Hello World" (right end)

# Searching and replacing
s.find("World")    # Index of first occurrence
s.count("l")       # Count occurrences
s.replace("World", "Python")  # Replace all occurrences

# Splitting and joining
"a,b,c".split(",")           # ['a', 'b', 'c']
"-".join(['a', 'b', 'c'])   # 'a-b-c'

# Checking content
"hello".isalpha()      # True
"123".isdigit()        # True
"abc123".isalnum()     # True
```

#### Dictionary Operations

**Creation and Access:**
```python
# Create dictionary
d = {'name': 'John', 'age': 30, 'city': 'NYC'}

# Access values
d['name']              # 'John'
d.get('name')          # 'John' (safer, returns None if missing)
d.get('country', 'USA')  # 'USA' (default value if missing)

# Add/modify entries
d['country'] = 'USA'   # Adds new key or updates existing
d.update({'age': 31, 'state': 'NY'})  # Update multiple

# Remove entries
del d['age']           # Delete specific key
d.pop('city')          # Remove and return value
d.clear()              # Remove all entries

# Iterate
for key in d:          # Iterate over keys
    print(key, d[key])

for key, value in d.items():  # Iterate over key-value pairs
    print(key, value)

# Get all keys, values
d.keys()               # Dictionary keys view
d.values()             # Dictionary values view
d.items()              # Key-value pairs view

# Check membership
'name' in d            # True
'country' in d         # True/False depending on addition
```

---

## Unit 2: Array Manipulation Using NumPy

### 2.1 Creating NumPy Arrays and Data Types

#### NumPy Array Structure

**ndarray (N-dimensional array):**
```python
import numpy as np

# 1D array (vector)
arr1d = np.array([1, 2, 3, 4, 5])
# shape: (5,)

# 2D array (matrix)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
# shape: (2, 3)

# 3D array
arr3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
# shape: (2, 2, 2)
```

#### Array Creation Methods

**np.array() - From Python list:**
```python
np.array([1, 2, 3, 4])                    # [1 2 3 4]
np.array([[1, 2], [3, 4]])                # [[1 2]
                                          #  [3 4]]
```

**np.arange() - Create array with range of values:**
```python
np.arange(5)                  # [0 1 2 3 4]
np.arange(2, 10)              # [2 3 4 5 6 7 8 9]
np.arange(0, 10, 2)           # [0 2 4 6 8]
np.arange(0, 1, 0.1)          # [0.  0.1 0.2 ... 0.9]
```

**np.linspace() - Create evenly spaced values:**
```python
np.linspace(0, 10, 5)         # [ 0.   2.5  5.   7.5 10. ]
np.linspace(0, 1, 11)         # [0.  0.1 0.2 ... 0.9 1. ]
```

**np.zeros() and np.ones() - Fill with constant:**
```python
np.zeros(5)                   # [0. 0. 0. 0. 0.]
np.zeros((2, 3))              # [[0. 0. 0.]
                              #  [0. 0. 0.]]

np.ones(4)                    # [1. 1. 1. 1.]
np.ones((2, 3), dtype=int)   # [[1 1 1]
                              #  [1 1 1]]
```

**np.full() - Fill with specific value:**
```python
np.full(5, 7)                 # [7 7 7 7 7]
np.full((2, 3), 3.14)         # [[3.14 3.14 3.14]
                              #  [3.14 3.14 3.14]]
```

**np.eye() - Identity matrix:**
```python
np.eye(3)                     # [[1. 0. 0.]
                              #  [0. 1. 0.]
                              #  [0. 0. 1.]]

np.eye(3, k=1)                # [[0. 1. 0.]
                              #  [0. 0. 1.]
                              #  [0. 0. 0.]]
```

**np.random.rand() - Random uniform [0, 1):**
```python
np.random.rand(5)             # Random values between 0-1
np.random.rand(2, 3)          # 2x3 matrix of random values
```

**np.random.randint() - Random integers:**
```python
np.random.randint(0, 10, 5)   # 5 random integers from 0-9
np.random.randint(1, 7, (2, 3))  # 2x3 matrix of dice rolls
```

#### Data Type Management

**Check and Set Data Types:**
```python
arr = np.array([1, 2, 3])
arr.dtype                     # dtype('int64')

# Convert data type
arr_float = arr.astype(float)     # [1. 2. 3.]
arr_float.dtype               # dtype('float64')

# Specify dtype at creation
np.array([1, 2, 3], dtype=float)      # [1. 2. 3.]
np.array([1.5, 2.5], dtype=int)       # [1 2]
np.zeros(5, dtype=bool)               # [False False False...]
```

**Common Data Types:**
```python
int32, int64      # Integer types
float32, float64  # Floating point types
bool              # Boolean
complex128        # Complex numbers
object            # Python objects
string_, unicode_ # String types
```

#### Array Properties

```python
arr = np.arange(24).reshape(2, 3, 4)

# Shape - dimensions of array
arr.shape                     # (2, 3, 4)

# Number of dimensions
arr.ndim                      # 3

# Total number of elements
arr.size                      # 24

# Memory usage in bytes
arr.nbytes                    # 192 (24 * 8 bytes for int64)

# Data type
arr.dtype                     # dtype('int64')

# Itemsize - bytes per element
arr.itemsize                  # 8 (for int64)
```

### 2.2 Indexing, Slicing, and Array Operations

#### Indexing Techniques

**Positive Indexing:**
```python
arr = np.array([10, 20, 30, 40, 50])
arr[0]                        # 10
arr[2]                        # 30
arr[-1]                       # 50 (last element)
arr[-2]                       # 40 (second last)

# 2D array
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
arr2d[0, 0]                   # 1
arr2d[0]                      # [1 2 3] (first row)
arr2d[1, 2]                   # 6
```

**Boolean Indexing:**
```python
arr = np.array([1, 2, 3, 4, 5])

# Create boolean mask
mask = arr > 2
# [False False  True  True  True]

arr[mask]                     # [3 4 5]
arr[arr > 2]                  # [3 4 5] (combined)

# Multiple conditions
arr[(arr > 2) & (arr < 5)]   # [3 4]

# Using np.where()
result = np.where(arr > 2, arr, 0)  # [0 0 3 4 5]
# (condition, value_if_true, value_if_false)
```

**Fancy Indexing:**
```python
arr = np.arange(10)
indices = [1, 3, 5, 7]
arr[indices]                  # [1 3 5 7]

# Using array of indices
arr[[2, 4, 6]]                # [2 4 6]
```

#### Slicing Operations

**1D Slicing:**
```python
arr = np.arange(10)  # [0 1 2 3 4 5 6 7 8 9]

arr[2:5]              # [2 3 4] (start:stop, stop excluded)
arr[2:]                # [2 3 4 5 6 7 8 9]
arr[:5]                # [0 1 2 3 4]
arr[::2]               # [0 2 4 6 8] (step=2)
arr[::-1]              # [9 8 7 6 5 4 3 2 1 0] (reverse)
arr[1::2]              # [1 3 5 7 9]
```

**2D Slicing:**
```python
arr2d = np.arange(12).reshape(3, 4)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

arr2d[1:3, 1:3]       # [[5 6] [9 10]] (rows 1-2, cols 1-2)
arr2d[0, :]           # [0 1 2 3] (first row)
arr2d[:, 2]           # [2 6 10] (third column)
arr2d[::2, ::2]       # [[0 2] [8 10]] (every 2nd row/col)
```

**Views vs Copies:**
```python
arr = np.arange(10)

# View (shallow copy) - changes affect original
view = arr[2:5]
view[0] = 999
# arr is now [0 1 999 3 4 5 6 7 8 9]

# Copy (deep copy) - changes don't affect original
copy = arr[2:5].copy()
copy[0] = 999
# arr is unchanged
```

#### Array Manipulations

**Reshape - Change dimensions:**
```python
arr = np.arange(12)
reshaped = arr.reshape(3, 4)
# [[0 1 2 3]
#  [4 5 6 7]
#  [8 9 10 11]]

# Flatten to 1D
flattened = reshaped.flatten()  # [0 1 2 3 4 5 6 7 8 9 10 11]
# or
flattened = reshaped.ravel()    # Same but view instead of copy
```

**Transpose:**
```python
arr = np.array([[1, 2, 3], [4, 5, 6]])
arr.T
# [[1 4]
#  [2 5]
#  [3 6]]

# Or using method
arr.transpose()               # Same result
```

**Swapping Axes:**
```python
arr = np.arange(24).reshape(2, 3, 4)
# Swap axes 0 and 1
np.swapaxes(arr, 0, 1)       # Shape becomes (3, 2, 4)
```

#### Statistical Operations

**Aggregate Functions:**
```python
arr = np.array([1, 2, 3, 4, 5, 6])

# Basic statistics
np.mean(arr)                  # 3.5
np.median(arr)                # 3.5
np.std(arr)                   # Standard deviation
np.var(arr)                   # Variance
np.min(arr)                   # 1
np.max(arr)                   # 6
np.sum(arr)                   # 21
np.prod(arr)                  # 720 (1*2*3*4*5*6)
```

**With axis parameter (2D arrays):**
```python
arr2d = np.array([[1, 2, 3], [4, 5, 6]])

np.mean(arr2d, axis=0)        # [2.5 3.5 4.5] (mean per column)
np.mean(arr2d, axis=1)        # [2. 5.] (mean per row)
np.sum(arr2d, axis=0)         # [5 7 9]
np.sum(arr2d, axis=1)         # [6 15]
```

**Covariance and Correlation:**
```python
X = np.array([1, 2, 3, 4, 5])
Y = np.array([2, 4, 5, 4, 6])

# Covariance matrix
cov_matrix = np.cov(X, Y)
# [[2.5  1.5]
#  [1.5  1.7]]

# Correlation coefficient
corr_matrix = np.corrcoef(X, Y)
# [[1.         0.77124946]
#  [0.77124946 1.        ]]
```

### 2.3 Advanced Array Operations

**Conditional Array Creation:**
```python
# Create array based on condition
arr = np.arange(10)
new_arr = arr[arr > 5]        # [6 7 8 9]

# Using np.where() for conditional values
result = np.where(arr > 5, arr * 2, arr)
# [0 1 2 3 4 5 12 14 16 18]
```

**Element-wise Operations:**
```python
arr1 = np.array([1, 2, 3])
arr2 = np.array([10, 20, 30])

arr1 + arr2                   # [11 22 33]
arr1 * arr2                   # [10 40 90]
np.sqrt(arr1)                 # [1. 1.41... 1.73...]
np.exp(arr1)                  # [2.718... 7.389... 20.085...]
np.log(arr2)                  # [2.302... 2.995... 3.401...]
```

**Broadcasting:**
```python
arr = np.arange(12).reshape(3, 4)
scalar = 2
arr * scalar                  # Multiply all elements by 2

# Broadcasting with different shapes
row = np.array([1, 2, 3, 4])
col = np.array([[1], [2], [3]])
result = row + col            # Each row is added to col values
```

---

## Unit 3: Data Manipulation Using Pandas

### 3.1 Series, DataFrame, and Index Objects

#### Pandas Series

**Creating Series:**
```python
import pandas as pd

# From list
s = pd.Series([1, 2, 3, 4, 5])
# Index automatically: 0, 1, 2, 3, 4

# With custom index
s = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])

# From dictionary
s = pd.Series({'a': 1, 'b': 2, 'c': 3})
```

**Series Operations:**
```python
s = pd.Series([10, 20, 15, 25, 30], index=['a', 'b', 'c', 'd', 'e'])

# Basic info
s.index                       # Index(['a', 'b', 'c', 'd', 'e'])
s.values                      # [10 20 15 25 30]
s.dtype                       # dtype('int64')

# Accessing elements
s['a']                        # 10
s[0]                          # 10
s[[0, 2, 4]]                  # [10 15 30]
s[s > 15]                     # [20 25 30]
```

**Series Methods:**

- **rank() - Assign ranks to values:**
```python
s = pd.Series([40, 10, 30, 20])
s.rank()                      # [4. 1. 3. 2.]
s.rank(method='average')      # Handle ties with average rank
s.rank(method='first')        # Handle ties with order of appearance
s.rank(method='max')          # Handle ties with maximum rank
```

- **idxmin() and idxmax() - Find index of min/max:**
```python
s = pd.Series([40, 10, 30, 20], index=['a', 'b', 'c', 'd'])
s.idxmin()                    # 'b' (index of minimum value 10)
s.idxmax()                    # 'a' (index of maximum value 40)
```

- **sort_index() - Sort by index:**
```python
s = pd.Series([40, 10, 30, 20], index=['d', 'b', 'c', 'a'])
s.sort_index()
# a    20
# b    10
# c    30
# d    40
```

- **sort_values() - Sort by values:**
```python
s = pd.Series([40, 10, 30, 20], index=['a', 'b', 'c', 'd'])
s.sort_values()
# b    10
# d    20
# c    30
# a    40
```

#### Pandas DataFrame

**Creating DataFrames:**
```python
# From dictionary
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['NYC', 'LA', 'Chicago']
})

# From list of lists
df = pd.DataFrame([
    ['Alice', 25, 'NYC'],
    ['Bob', 30, 'LA'],
    ['Charlie', 35, 'Chicago']
], columns=['name', 'age', 'city'])

# From NumPy array
arr = np.arange(12).reshape(3, 4)
df = pd.DataFrame(arr, columns=['A', 'B', 'C', 'D'])
```

**DataFrame Properties:**
```python
# View data
df.head()                     # First 5 rows
df.tail(3)                    # Last 3 rows
df.shape                      # (3, 3)
df.columns                    # Index(['name', 'age', 'city'])
df.index                      # RangeIndex(start=0, stop=3, step=1)

# Data info
df.info()                     # Data types, non-null count
df.describe()                 # Summary statistics (mean, std, min, max)

# Accessing columns
df['name']                    # Series
df[['name', 'age']]           # DataFrame with selected columns

# Accessing rows
df.loc[0]                     # Series (first row)
df.iloc[0]                    # Series (first row by position)
```

#### Index Operations

**Set Index:**
```python
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35]
}, index=['A', 'B', 'C'])

# Change index
df.set_index('name')          # 'name' becomes index

df_reset = df.reset_index()   # Remove index, make it a column
```

**Rename Index:**
```python
df.rename(index={'A': 'Person1', 'B': 'Person2'})
df.rename(columns={'age': 'Age'})
```

**Reindex - Restructure:**
```python
s = pd.Series([1, 2, 3], index=['a', 'b', 'c'])

# Add new indices
s.reindex(['a', 'b', 'c', 'd', 'e'])
# a    1.0
# b    2.0
# c    3.0
# d    NaN
# e    NaN

# Fill forward
s.reindex(['a', 'b', 'c', 'd', 'e'], method='ffill')
# a    1
# b    2
# c    3
# d    3
# e    3
```

**Hierarchical Indexing (MultiIndex):**
```python
# Create MultiIndex
arrays = [['a', 'a', 'b', 'b'], [1, 2, 1, 2]]
index = pd.MultiIndex.from_arrays(arrays, names=['letter', 'number'])
df = pd.DataFrame({'value': [10, 20, 30, 40]}, index=index)

# Access MultiIndex
df.loc['a']                   # All rows with first level 'a'
df.loc[('a', 1)]              # Specific row
df.loc['a', 1]                # Same as above
```

### 3.2 Loading and Accessing Data

**Reading CSV Files:**
```python
# Basic read
df = pd.read_csv('file.csv')

# With custom delimiter
df = pd.read_csv('file.tsv', delimiter='\t')
df = pd.read_csv('file.txt', delimiter='|')

# Read specific rows
df = pd.read_csv('file.csv', nrows=100)  # First 100 rows

# Skip rows
df = pd.read_csv('file.csv', skiprows=5)  # Skip first 5 rows

# Specify index column
df = pd.read_csv('file.csv', index_col='id')

# Handle header
df = pd.read_csv('file.csv', header=0)    # Default
df = pd.read_csv('file.csv', header=None) # No header
```

**Reading Excel Files:**
```python
# Basic read
df = pd.read_excel('file.xlsx', sheet_name='Sheet1')

# Read specific sheet by index
df = pd.read_excel('file.xlsx', sheet_name=0)

# Read all sheets
all_sheets = pd.read_excel('file.xlsx', sheet_name=None)

# Read specific columns
df = pd.read_excel('file.xlsx', usecols=['A', 'B', 'C'])
```

**Data Access Methods:**

- **loc[] - Label-based selection:**
```python
df.loc[0]                     # First row (by index label)
df.loc['2020-01-01']          # Row with that date index
df.loc[0, 'name']             # Specific cell
df.loc[0:2, 'name':'age']     # Rows 0-2, columns name to age
df.loc[df['age'] > 30]        # Boolean indexing
```

- **iloc[] - Integer position-based selection:**
```python
df.iloc[0]                    # First row (by position)
df.iloc[0, 0]                 # First cell
df.iloc[0:3, 1:3]             # Rows 0-2, columns 1-2
df.iloc[df['age'] > 30]       # Works with boolean arrays
```

- **Boolean Indexing:**
```python
df[df['age'] > 30]            # Rows where age > 30
df[(df['age'] > 30) & (df['city'] == 'NYC')]  # Multiple conditions
df[df['name'].isin(['Alice', 'Bob'])]         # Check membership
```

### 3.3 Data Wrangling (Missing Data, Reindexing, Merging)

#### Handling Missing Data

**Identifying Missing Data:**
```python
df = pd.DataFrame({
    'A': [1, 2, np.nan, 4],
    'B': [5, np.nan, 7, 8],
    'C': [9, 10, 11, 12]
})

df.isnull()                   # Boolean DataFrame showing NaN locations
df.notnull()                  # Inverse

df.isnull().sum()             # Count NaN per column
df.isnull().sum().sum()       # Total NaN count
```

**Dropping Missing Data:**
```python
# Drop rows with any NaN
df.dropna()
# Drop rows where all values are NaN
df.dropna(how='all')

# Drop rows with at least 2 non-NaN values
df.dropna(thresh=2)

# Drop columns with any NaN
df.dropna(axis=1)

# Drop specific columns
df.dropna(subset=['A'])       # Drop rows with NaN in column A
```

**Filling Missing Data:**
```python
# Fill with constant value
df.fillna(0)                  # Replace NaN with 0
df.fillna('Unknown')          # Replace with string

# Forward fill (propagate last valid value forward)
df.fillna(method='ffill')     # or bfill='forward'

# Backward fill (propagate next valid value backward)
df.fillna(method='bfill')

# Limited forward fill
df.fillna(method='ffill', limit=1)  # Fill max 1 NaN forward

# Fill per column with different values
df.fillna({'A': 0, 'B': 999})

# Interpolate (useful for time series)
df.interpolate(method='linear')
```

#### Merging and Joining

**pd.merge() - Database-style joins:**
```python
df1 = pd.DataFrame({
    'key': ['a', 'b', 'c', 'd'],
    'value1': [1, 2, 3, 4]
})

df2 = pd.DataFrame({
    'key': ['a', 'b', 'c', 'e'],
    'value2': [10, 20, 30, 40]
})

# Inner join (default) - only common keys
pd.merge(df1, df2, on='key', how='inner')
# key  value1  value2
# a       1      10
# b       2      20
# c       3      30

# Outer join - all keys
pd.merge(df1, df2, on='key', how='outer')
# Includes key 'd' and 'e' with NaN

# Left join - keep all from df1
pd.merge(df1, df2, on='key', how='left')
# Keeps 'd' with NaN

# Right join - keep all from df2
pd.merge(df1, df2, on='key', how='right')
# Keeps 'e' with NaN

# Merge on different column names
pd.merge(df1, df2, left_on='key1', right_on='key2')

# Merge on index
pd.merge(df1, df2, left_index=True, right_index=True)
```

**pd.concat() - Combine along axis:**
```python
df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})

# Concatenate vertically (stack rows)
pd.concat([df1, df2], axis=0)      # Default
# Rows from both DataFrames stacked

# Concatenate horizontally (side by side)
pd.concat([df1, df2], axis=1)
# Columns from both DataFrames side by side

# Ignore index and create new
pd.concat([df1, df2], ignore_index=True)
# Index becomes 0, 1, 2, 3
```

#### Hierarchical Indexing Operations

**Stack - Reshape from columns to rows:**
```python
df = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6]
}, index=['x', 'y', 'z'])

df.stack()
# x  A    1
#    B    4
# y  A    2
#    B    5
# z  A    3
#    B    6
```

**Unstack - Reshape from rows to columns:**
```python
s = pd.Series(
    [1, 4, 2, 5, 3, 6],
    index=pd.MultiIndex.from_product([['x', 'y', 'z'], ['A', 'B']])
)

s.unstack()
# A  B
# x  1  4
# y  2  5
# z  3  6
```

### 3.4 Discretization and Binning

**pd.cut() - Fixed-width bins:**
```python
data = [1, 5, 10, 15, 20, 25, 30]

# Bin into 3 equal-width bins
cut_result = pd.cut(data, bins=3)
# (0.97, 10.0]    <- category labels
# (10.0, 20.0]
# (20.0, 30.0]

# Specify exact bin edges
cut_result = pd.cut(data, bins=[0, 10, 20, 30])
# (0, 10], (10, 20], (20, 30]

# Add custom labels
cut_result = pd.cut(data, bins=[0, 10, 20, 30], 
                    labels=['Low', 'Medium', 'High'])
```

**pd.qcut() - Quantile-based bins:**
```python
data = [1, 5, 10, 15, 20, 25, 30]

# Divide into quantiles (equal number of items per bin)
qcut_result = pd.qcut(data, q=3)
# (0.999, 10.0]    <- approximately 1/3 of data
# (10.0, 20.0]     <- approximately 1/3 of data
# (20.0, 30.0]     <- approximately 1/3 of data

# Specify quantiles
qcut_result = pd.qcut(data, q=[0, 0.25, 0.5, 0.75, 1.0])

# Custom labels
qcut_result = pd.qcut(data, q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])
```

**Binning Object Properties:**
```python
# .codes - numeric representation of categories
bin_result.codes                # [0 0 1 1 2 2 2]

# .categories - category labels
bin_result.categories           # Index([...])

# Get the actual category
bin_result[0]                   # (0.97, 10.0] or 'Low'
```

### 3.5 Data Aggregation and Grouping

**GroupBy Basics:**
```python
df = pd.DataFrame({
    'group': ['A', 'A', 'B', 'B', 'C'],
    'value': [10, 20, 30, 40, 50]
})

# Create GroupBy object
grouped = df.groupby('group')

# Iterate over groups
for name, group_df in grouped:
    print(name)
    print(group_df)

# Get specific group
grouped.get_group('A')
```

**Aggregation Functions:**
```python
# Single aggregation
df.groupby('group')['value'].mean()      # Average per group
df.groupby('group')['value'].sum()       # Sum per group
df.groupby('group')['value'].std()       # Std dev per group
df.groupby('group')['value'].count()     # Count per group

# Multiple aggregations at once
df.groupby('group')['value'].agg(['mean', 'sum', 'std'])

# Custom aggregation
df.groupby('group')['value'].agg(lambda x: x.max() - x.min())

# Different functions for different columns
df.groupby('group').agg({
    'value': 'mean',
    'other_col': 'sum'
})
```

**Multiple Column Grouping:**
```python
df = pd.DataFrame({
    'group1': ['A', 'A', 'B', 'B', 'A'],
    'group2': ['X', 'Y', 'X', 'Y', 'X'],
    'value': [10, 20, 30, 40, 15]
})

# Group by two columns
df.groupby(['group1', 'group2'])['value'].mean()
# group1  group2
# A       X        12.5
#         Y        20.0
# B       X        30.0
#         Y        40.0
```

**Statistical Operations:**
```python
# Correlation matrix
df.corr()                     # Pearson correlation all columns
df.corr(method='spearman')    # Spearman correlation

# Covariance matrix
df.cov()

# Value counts
df['column'].value_counts()   # Count unique values
df['column'].value_counts(normalize=True)  # As proportions
```

### 3.6 Pivot Tables and Cross Tabulation

**pd.pivot_table() - Reshape data:**
```python
df = pd.DataFrame({
    'date': ['2020-01-01', '2020-01-01', '2020-01-02', '2020-01-02'],
    'category': ['A', 'B', 'A', 'B'],
    'value': [10, 20, 30, 40]
})

# Create pivot table
pivot = pd.pivot_table(
    df,
    values='value',           # Column to aggregate
    index='date',             # Row labels
    columns='category',       # Column labels
    aggfunc='sum'             # Aggregation function
)
# category  A   B
# date
# 2020-01-01  10  20
# 2020-01-02  30  40

# Multiple aggregation functions
pivot = pd.pivot_table(
    df,
    values='value',
    index='date',
    columns='category',
    aggfunc=['sum', 'mean']
)

# Add margins (totals)
pivot = pd.pivot_table(
    df,
    values='value',
    index='date',
    columns='category',
    aggfunc='sum',
    margins=True
)
```

**pd.crosstab() - Frequency table:**
```python
df = pd.DataFrame({
    'gender': ['M', 'F', 'M', 'F', 'M'],
    'education': ['HS', 'HS', 'College', 'College', 'College']
})

# Create crosstab
crosstab = pd.crosstab(df['gender'], df['education'])
# education  College  HS
# gender
# F               1   1
# M               2   1

# With margins
pd.crosstab(df['gender'], df['education'], margins=True)
# Adds row and column totals
```

### 3.7 Time Series Data

**Creating DatetimeIndex:**
```python
# From date_range
dates = pd.date_range('2020-01-01', periods=5)
# 2020-01-01, 2020-01-02, 2020-01-03, 2020-01-04, 2020-01-05

# With frequency
dates = pd.date_range('2020-01', periods=12, freq='M')  # Monthly

# Create series with date index
s = pd.Series([1, 2, 3, 4, 5], index=dates)

# Parse string dates
df['date'] = pd.to_datetime(df['date'])
```

**Frequency Strings:**
```python
'T' or 'min'  # Minute
'H'           # Hour
'D'           # Day
'W'           # Week
'M'           # Month
'Q'           # Quarter
'Y'           # Year
'B'           # Business day
'H'           # Hourly
```

**Resampling - Aggregate time series:**
```python
ts = pd.Series(
    range(10),
    index=pd.date_range('2020-01-01', periods=10, freq='D')
)

# Resample to weekly (sum values in each week)
ts.resample('W').sum()

# Resample to monthly (mean)
ts.resample('M').mean()

# Downsample to 2-day periods
ts.resample('2D').mean()

# Upsample (fill missing values)
ts.resample('H').ffill()      # Forward fill

# Using ohlc (open, high, low, close)
ts.resample('W').ohlc()       # Stock-like aggregation

# Custom aggregation during resample
ts.resample('W').agg(['sum', 'mean', 'std'])
```

**Resampling Parameters:**
```python
# closed parameter - which end of interval is closed
ts.resample('M', closed='left').sum()   # [start, end)
ts.resample('M', closed='right').sum()  # (start, end]

# label parameter - where to label the interval
ts.resample('M', label='left').sum()    # Left edge
ts.resample('M', label='right').sum()   # Right edge
```

---

## Unit 4: Plotting and Visualization

### 4.1 Matplotlib Fundamentals

**Creating Figures and Subplots:**

```python
import matplotlib.pyplot as plt

# Simple plot
plt.plot([1, 2, 3, 4])
plt.show()

# Create figure and axis
fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4])

# Create figure with multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
# Creates 2x2 grid of subplots
# axes[0, 0] - top left
# axes[0, 1] - top right
# axes[1, 0] - bottom left
# axes[1, 1] - bottom right

# Using fig.add_subplot()
fig = plt.figure(figsize=(10, 8))
ax1 = fig.add_subplot(2, 2, 1)  # 2x2 grid, position 1
ax2 = fig.add_subplot(2, 2, 2)  # Position 2
```

**Basic Plot Types:**

```python
# Line plot
plt.plot([1, 2, 3], [1, 4, 9], label='y=x²')
plt.plot([1, 2, 3], [1, 2, 3], label='y=x')
plt.legend()

# Scatter plot
plt.scatter([1, 2, 3, 4], [1, 4, 9, 16], color='red', s=100)

# Bar plot
plt.bar(['A', 'B', 'C'], [10, 24, 36])

# Horizontal bar
plt.barh(['A', 'B', 'C'], [10, 24, 36])

# Histogram
plt.hist([1, 1, 2, 2, 2, 3, 3, 3, 3, 4], bins=5)

# Pie chart
plt.pie([30, 25, 20, 15, 10], labels=['A', 'B', 'C', 'D', 'E'])

# Box plot
plt.boxplot([[1, 2, 3, 4, 5], [2, 3, 4, 5, 6]])

# Density plot (KDE)
s = pd.Series(np.random.randn(100))
s.plot(kind='density')
```

**Customization:**

```python
fig, ax = plt.subplots(figsize=(10, 6))

# Title and labels
ax.set_title('Sales over Time', fontsize=16, fontweight='bold')
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Sales ($)', fontsize=12)

# Plot styles
ax.plot([1, 2, 3, 4], [1, 4, 9, 16], 
        linestyle='--',          # Line style
        linewidth=2,             # Line width
        marker='o',              # Marker style
        markersize=8,            # Marker size
        color='red',             # Color
        alpha=0.7,               # Transparency (0-1)
        label='Data')

# Legend
ax.legend(loc='upper left', fontsize=10)

# Axis limits
ax.set_xlim(0, 5)
ax.set_ylim(0, 20)

# Grid
ax.grid(True, alpha=0.3)

# Tick marks and labels
ax.set_xticks([0, 1, 2, 3, 4])
ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr'], rotation=45)
```

**Saving Plots:**

```python
# Save to file
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
plt.savefig('plot.pdf')
plt.savefig('plot.jpg')

# Options
# dpi - resolution (dots per inch)
# bbox_inches='tight' - remove extra whitespace
# transparent=True - transparent background
```

**Advanced Features - Patches:**

```python
from matplotlib.patches import Rectangle, Circle, Polygon

fig, ax = plt.subplots()

# Draw rectangle
rect = Rectangle((1, 1), 2, 3, fill=True, color='blue', alpha=0.5)
ax.add_patch(rect)

# Draw circle
circle = Circle((5, 5), 1, fill=False, color='red', linewidth=2)
ax.add_patch(circle)

# Draw polygon
polygon = Polygon([(0, 0), (2, 0), (2, 2), (0, 2)], 
                  fill=True, color='green', alpha=0.5)
ax.add_patch(polygon)

ax.set_xlim(-1, 8)
ax.set_ylim(-1, 8)
plt.show()
```

### 4.2 Pandas Plotting

```python
import pandas as pd

df = pd.DataFrame({
    'A': np.random.randn(100),
    'B': np.random.randn(100),
    'C': np.random.randn(100)
})

# Line plot (default)
df.plot()
df.plot.line()

# Bar plot
df.plot.bar()
df.plot.barh()

# Scatter plot
df.plot.scatter(x='A', y='B')

# Histogram
df.plot.hist(bins=20)

# Box plot
df.plot.box()

# Area plot
df.plot.area()

# Density plot
df.plot.density()

# Customization
df.plot(figsize=(12, 6), title='My Plot', style='--o')

# Multiple plots per figure
fig, axes = plt.subplots(2, 2)
df['A'].plot(ax=axes[0, 0])
df['B'].plot(ax=axes[0, 1])
df['C'].plot(ax=axes[1, 0])
```

### 4.3 Seaborn and Advanced Visualization

```python
import seaborn as sns

# Set style
sns.set_style("darkgrid")
sns.set_palette("husl")

# Scatter plot with regression
sns.scatterplot(data=df, x='A', y='B', hue='category', size='value')
sns.regplot(data=df, x='A', y='B')

# Kernel density plot
sns.kdeplot(data=df, x='A', y='B')

# Heatmap (correlation matrix)
sns.heatmap(df.corr(), annot=True, cmap='coolwarm', center=0)

# Pairplot (all relationships)
sns.pairplot(df)

# Box plot
sns.boxplot(data=df, x='category', y='value')

# Violin plot
sns.violinplot(data=df, x='category', y='value')

# Count plot
sns.countplot(data=df, x='category')
```

---

## Question Patterns and Problem Types

### Pattern 1: Output Prediction Questions

**Frequency:** Very High (appears in most exams)

**Example 1: NumPy Array Slicing**
```python
arr = np.arange(20).reshape(4, 5)
# [[0  1  2  3  4]
#  [5  6  7  8  9]
#  [10 11 12 13 14]
#  [15 16 17 18 19]]

Q: What is arr[1:3, 2:4]?
# Answer: [[ 7  8]
#          [12 13]]
```

**Example 2: Pandas Series Operations**
```python
s = pd.Series([40, 10, 30, 20], index=['d', 'b', 'c', 'a'])

Q: What is s.rank(method='first')?
# Answer: d    4.0
#         b    1.0
#         c    3.0
#         a    2.0
```

### Pattern 2: Missing Data Handling

**Frequency:** Very High

**Example:**
```python
df = pd.DataFrame({
    'A': [1, 2, np.nan, 4],
    'B': [5, np.nan, 7, 8],
    'C': [9, 10, 11, 12]
})

Q: What is df.dropna(thresh=2).shape?
# Answer: (2, 3) - only rows with at least 2 non-null values

Q: What is df.fillna(method='ffill')?
# Answer: 
#    A    B   C
# 0  1.0  5   9
# 1  2.0  5  10
# 2  2.0  7  11
# 3  4.0  8  12
```

### Pattern 3: GroupBy and Aggregation

**Frequency:** High

**Example:**
```python
df = pd.DataFrame({
    'group': ['A', 'A', 'B', 'B', 'A'],
    'value': [10, 20, 30, 40, 15]
})

Q: What is df.groupby('group')['value'].mean()?
# Answer: group
#         A    15.0
#         B    35.0
```

### Pattern 4: DataFrame Operations

**Frequency:** Very High

**Example:**
```python
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'salary': [50000, 60000, 70000]
})

Q: What is df[df['age'] > 27]?
# Answer:
#      name  age  salary
# 1    Bob   30   60000
# 2  Charlie  35   70000
```

### Pattern 5: Data Merging and Joining

**Frequency:** High

**Example:**
```python
df1 = pd.DataFrame({'key': ['a', 'b', 'c'], 'val1': [1, 2, 3]})
df2 = pd.DataFrame({'key': ['a', 'b', 'd'], 'val2': [10, 20, 40]})

Q: What is pd.merge(df1, df2, on='key', how='outer')?
# Answer:
#   key  val1  val2
# 0   a   1.0   10
# 1   b   2.0   20
# 2   c   3.0  NaN
# 3   d   NaN   40
```

### Pattern 6: Visualization with Formatting

**Frequency:** High (recent exams)

**Example:**
```python
Q: Write code to create a scatter plot with:
   - Title: "Age vs Salary"
   - X label: "Age"
   - Y label: "Salary ($)"
   - Different colors for each department
   - Save as 'plot.png'

Answer:
plt.figure(figsize=(10, 6))
for dept in df['department'].unique():
    data = df[df['department'] == dept]
    plt.scatter(data['age'], data['salary'], label=dept, s=100)
plt.title('Age vs Salary', fontsize=14)
plt.xlabel('Age')
plt.ylabel('Salary ($)')
plt.legend()
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
```

### Pattern 7: Time Series Operations

**Frequency:** Medium (2022-2024)

**Example:**
```python
ts = pd.Series(range(365), index=pd.date_range('2020-01-01', periods=365))

Q: What is ts.resample('M').mean()?
# Answer: Monthly average of the series

Q: What is ts.resample('M', closed='left').sum()?
# Answer: Sum for each month with left-closed intervals
```

### Pattern 8: Binning and Discretization

**Frequency:** Medium to High (2023-2025)

**Example:**
```python
data = pd.Series([5, 10, 15, 20, 25, 30])

Q: What is pd.cut(data, bins=3, labels=['Low', 'Med', 'High'])?
# Answer: 
# 0     Low
# 1     Low
# 2     Med
# 3     Med
# 4     High
# 5     High

Q: What is pd.qcut(data, q=2).codes?
# Answer: [0 0 0 1 1 1] (approximately equal bins)
```

### Pattern 9: Real-World Dataset Analysis

**Frequency:** Medium

**Example - Iris Dataset:**
```python
Q: Write code to:
1. Load iris dataset
2. Filter setosa species
3. Calculate mean sepal length
4. Create scatter plot of sepal length vs sepal width

Answer:
from sklearn.datasets import load_iris
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target_names[iris.target]

setosa = df[df['species'] == 'setosa']
print(setosa['sepal length (cm)'].mean())

plt.scatter(setosa['sepal length (cm)'], setosa['sepal width (cm)'])
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.title('Iris Setosa')
plt.show()
```

### Pattern 10: Conceptual Questions

**Frequency:** Medium

**Examples:**
1. What is the difference between `cut()` and `qcut()`?
2. Explain hierarchical indexing in pandas
3. When would you use `merge()` vs `concat()`?
4. What does the `axis` parameter do in NumPy?
5. Explain views vs copies in NumPy arrays

---

## Assignment Structure

### Assignment 1: NumPy Programs (7 parts)

1. Create arrays with different methods
2. Perform array manipulations and slicing
3. Statistical calculations
4. Covariance and correlation matrices
5. Array reshaping and transposing
6. Boolean indexing and conditional operations
7. Broadcasting and element-wise operations

### Assignment 2: Pandas Series (3 parts)

1. Create Series with custom indices
2. Ranking operations (rank, idxmin, idxmax)
3. Sorting and filtering Series

### Assignment 3: DataFrame Operations (7 parts)

1. Create DataFrames from various sources
2. Handle missing data (dropna, fillna)
3. Column and row operations
4. Correlation and covariance analysis
5. Binning data with cut() and qcut()
6. GroupBy aggregations
7. Pivot tables

### Assignment 4: Excel File Merging (4 parts)

1. Read multiple Excel files
2. Inner join operations
3. Symmetric difference
4. Concatenation and hierarchical indexing

### Assignment 5: Iris Dataset Analysis (9 parts)

1. Load and explore dataset
2. Statistical analysis per species
3. Correlation analysis
4. Visualization of relationships
5. Outlier detection
6. Distribution analysis
7. Groupby operations
8. Advanced filtering
9. Summary statistics

### Assignment 6: Titanic Dataset Analysis (9 parts)

1. Data cleaning and missing value handling
2. Data type conversions
3. Binning age groups
4. Survival analysis by class
5. Gender-based analysis
6. Correlation with survival
7. Visualization of patterns
8. GroupBy operations
9. Multi-condition filtering

### Assignment 7: Family Income Analysis (5 parts)

1. Load income data
2. GroupBy analysis by family size
3. Statistical aggregations
4. Filtering and sorting
5. Creating summary statistics

---

## Exam Patterns and Trends

### Year-wise Analysis

| Feature | 2022 (Sem V) | 2023 (GE) | 2024 (Sem III/V) | 2025 (GE) |
|---------|-------------|----------|-----------------|-----------|
| Output Prediction | Very High | Medium | High | Medium |
| Pandas DataFrame | High | Medium | High | High |
| NumPy Operations | High | Medium | High | Medium |
| Visualization | Medium | Medium | High | High |
| Time Series | High | Low | High | Low |
| Pivot Tables | Medium | Low | Medium | High |
| Statistical Concepts | Medium | Medium | High | High |
| Real-world Datasets | High | Low | High | Medium |
| Conceptual Questions | Medium | Low | High | High |
| Code Writing | High | Medium | High | High |

### Key Observations

1. **Increasing Focus on Practical Coding**
   - Questions shifted from theory to code execution
   - Emphasis on output prediction and debugging

2. **Pandas Dominates Recent Papers**
   - 50-60% of questions involve Pandas operations
   - Missing data handling is consistently tested
   - GroupBy and pivot operations very important

3. **Visualization Skills Emphasized**
   - Matplotlib and Seaborn questions increasing
   - Focus on customization (colors, labels, legends)
   - Multiple subplot layouts common

4. **Real-world Dataset Analysis**
   - Iris and Titanic datasets appear frequently
   - Multi-step analysis tasks requiring all skills
   - Interpretation and conclusion questions

5. **GE vs Sem Papers**
   - GE papers (Generic Elective) tend to be easier
   - Sem papers include more advanced concepts
   - Recent trend: GE papers becoming more challenging

---

## Key Concepts for Success

### 1. Understanding Data Types and Structures

**NumPy:**
- Homogeneous, fixed-size arrays
- Efficient for numerical operations
- Broadcasting for element-wise operations
- Views vs copies critical for memory efficiency

**Pandas:**
- Heterogeneous, labeled data structures
- Series (1D) and DataFrames (2D+)
- Alignment based on labels, not position
- Index is fundamental to operations

### 2. Missing Data Handling

This is the **most important skill** for data analysis:
- Identify missing values: `.isnull()`, `.notnull()`
- Drop strategically: `.dropna(how=, thresh=, subset=)`
- Fill appropriately: `.fillna()`, forward/backward fill
- Context matters: Don't blindly fill or drop

### 3. GroupBy Operations

The **split-apply-combine** paradigm:
1. Split: Divide data into groups
2. Apply: Perform operation on each group
3. Combine: Put results back together
- Most powerful Pandas operation
- Used in almost every real analysis

### 4. Data Merging Strategy

Understanding different join types:
- **Inner**: Only matching keys (intersection)
- **Outer**: All keys (union)
- **Left**: Keep all from first DataFrame
- **Right**: Keep all from second DataFrame

### 5. Visualization Best Practices

- **Choose appropriate plot type** for data type
- **Always include** title, labels, legend
- **Use color meaningfully** (not just pretty)
- **Customize for readability** (fonts, sizes)
- **Save for reports** (high DPI, tight bbox)

### 6. Statistical Foundations

- **Mean, median, mode** - central tendency
- **Standard deviation, variance** - spread
- **Correlation** - relationship between variables
- **Distribution** - how data is spread
- **Sampling** - getting representative subset

---

## Study Strategy

### Phase 1: Foundation (1-2 weeks)

1. **Python Basics**
   - Master data types (tuples, lists, dicts)
   - Understand mutability and references
   - Practice generators and comprehensions
   - Study `yield` statement

2. **Statistics Fundamentals**
   - Understand data types (nominal, ordinal, interval, ratio)
   - Learn sampling methods
   - Study distributions and correlations
   - Focus on concepts, not formulas

### Phase 2: Libraries (2-3 weeks)

1. **NumPy Deep Dive**
   - Create arrays all 6 methods
   - Master indexing, slicing, fancy indexing
   - Understand broadcasting
   - Practice statistical functions
   - **Focus:** Output prediction, views vs copies

2. **Pandas Foundation**
   - Create Series and DataFrames
   - Understand indexing (loc, iloc)
   - Master missing data handling
   - Learn GroupBy operations
   - **Focus:** Data manipulation, real datasets

### Phase 3: Advanced Operations (1-2 weeks)

1. **Pandas Advanced**
   - Merging and joining
   - Pivot tables and crosstabs
   - Time series operations
   - Hierarchical indexing
   - **Focus:** Complex multi-step operations

2. **Visualization**
   - Matplotlib fundamentals
   - Customization techniques
   - Pandas plotting
   - Seaborn statistical plots
   - **Focus:** Creating publication-quality plots

### Phase 4: Integration (1 week)

1. **Complete Assignments**
   - All 7 assignments from course materials
   - Practice all types of operations
   - Focus on output prediction

2. **Previous Year Papers**
   - Solve all 6 PYQ papers (2022-2025)
   - Identify patterns
   - Time yourself for exam conditions
   - Review mistakes thoroughly

### Phase 5: Revision (3-5 days)

1. **Key Concepts Review**
   - Focus on high-frequency patterns
   - Quick reference sheets
   - Common mistakes
   - Edge cases

2. **Practice Problems**
   - Specific weak areas
   - Time management
   - Code speed and accuracy

### Study Tips

1. **Write Code Daily**
   - Type out every example
   - Don't copy-paste
   - Experiment with variations

2. **Use Reference Materials**
   - Hands-On Data Analysis with Pandas (2021)
   - Python for Data Analysis (Wes McKinney)
   - Course notes and assignments

3. **Focus on Understanding**
   - Know the "why" not just the "how"
   - Understand edge cases
   - Learn common errors

4. **Practice Output Prediction**
   - This is exam's most common question type
   - Can you predict output without running?
   - Understand parameter effects

5. **Time Management**
   - Practice with time limits
   - Know what's most important
   - Learn shortcut operations

6. **Group Study**
   - Explain concepts to others
   - Debug together
   - Share resources

---

## Common Mistakes to Avoid

### NumPy

1. **Confusing views and copies**
   - Slicing creates views (changes original)
   - Use `.copy()` for deep copy

2. **Broadcasting errors**
   - Understand shape requirements
   - Check shapes before operations

3. **Data type assumptions**
   - Don't assume int64 by default
   - Specify dtype explicitly

4. **Indexing mistakes**
   - Remember: negative indexing works
   - 0-based indexing

### Pandas

1. **Assuming position instead of label**
   - Use `.loc[]` for labels
   - Use `.iloc[]` for position
   - Default index is 0, 1, 2...

2. **Missing data mishandling**
   - Don't blindly drop all NaN
   - Consider impact on analysis
   - Document your choices

3. **GroupBy confusion**
   - Understand split-apply-combine
   - Know what columns are in result
   - Watch for MultiIndex in result

4. **Forgetting about NaN in calculations**
   - Many operations propagate NaN
   - Use `skipna=True` when needed

5. **Index alignment issues**
   - Pandas aligns by index
   - Reset index when needed
   - Be careful with append/concat

### Visualization

1. **Unreadable plots**
   - No title or labels
   - Too small/unclear
   - Poor color choices

2. **Inappropriate plot types**
   - Pie charts for many categories
   - Line plot for categorical data
   - Histograms confused with bar plots

3. **Not saving properly**
   - Low DPI/resolution
   - Extra whitespace
   - Wrong format for use

---

## Quick Reference Commands

### NumPy
```python
np.array([1,2,3])
np.arange(10)
np.linspace(0,1,11)
np.zeros((3,4))
np.random.rand(5)
arr.reshape(3,4)
arr.T / arr.transpose()
arr[1:5, 2:4]
np.mean(arr), np.std(arr)
np.corrcoef(x, y)
```

### Pandas
```python
pd.Series([1,2,3])
pd.DataFrame({'A': [1,2,3]})
df.head()
df.describe()
df.isnull().sum()
df.dropna()
df.fillna(value)
df.groupby('col').mean()
pd.merge(df1, df2, on='key')
pd.concat([df1, df2])
df.pivot_table()
df.plot()
```

### Visualization
```python
plt.plot([1,2,3])
plt.scatter(x, y)
plt.bar(x, y)
plt.hist(data)
plt.title('Title')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.savefig('plot.png')
sns.heatmap(df.corr())
sns.scatterplot(data=df, x='A', y='B')
```

---

## Final Tips for Exam Success

1. **Read questions carefully** - Understand what's being asked
2. **Show working** - Partial credit for approach
3. **Check data types** - Common source of errors
4. **Use comments** - Make code readable
5. **Test with simple data** - Verify logic first
6. **Don't overthink** - Often simpler than it looks
7. **Manage time** - Allocate based on marks
8. **Review answers** - Catch silly mistakes
9. **Know shortcuts** - But understand them first
10. **Practice, practice, practice** - More than you think needed

---

**Good luck with your DSE Sem 4 examination! Remember: Understanding the concepts is more important than memorizing code. Practice consistently, and you'll excel!**
