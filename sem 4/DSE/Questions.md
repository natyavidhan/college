Based on the provided syllabus and Previous Year Question Papers (PYQs), here is the comprehensive, topic-wise organized knowledge base of all extracted questions.

# Unit 1: Introduction to basic statistics and analysis

## Topic: Python Fundamentals & Data Types

- **Provide the output of following codes.** Given the value of string object s=3.1456 and c=“This is a long string that spans multiple lines” (i) fval= float(s) type(fval) (ii) bool(s) (iii) c.count('\n') _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(c)_
    
- **Consider a list seq=. Write a code to find the sum of elements of the value till element 5.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(d)_
    
- **Give output of the following code. Justify.** _(Note: These are variants of the same question testing tuple immutability)_ **Variant A:** (i) `val=['foo', 2,]` `val = (5, 4)` `print(val)` (ii) `var=(3, 5, (4,5))` `var = 'two'` `print(var)` _Source: Paper ID 1095 / Year 2022 / Semester V, Q 2(b)_ **Variant B:** Give output of the following code. Justify your answer. `var=(1, 2, (3,4))` `var='geet'` `print(var)` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 5(a)_
    
- **Given the following list of strings** `List1 = ['Amazon', 'Amazing Amazon', 'Apple', 'Microsoft', 'Apple is good for health', 'I like Microsoft']`. Using 'List1', generate the following dictionary 'Anydict' where key is the count of words in a string and value is the list of strings having that count. `Anydict={1:['Amazon', 'Apple', 'Microsoft'], 2: ['Amazing Amazon'], 3: ['I like Microsoft'], 4: ['Apple is good for health']}`. _Source: Paper ID 1095 / Year 2022 / Semester V, Q 3(a)_
    
- **What is the use of generator function? Write a generator function to print square of first n natural numbers where n is user input.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 4(a)_
    
- **What will be the output of the following codes?** (ii) `List = [str[::-1] for str in ('happy','go','lucky')]` `print(List)` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(b), Subpart (ii)_
    
- **Python is a strongly “typed” language. Comment.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(d)_
    
- **Differentiate between mutable and immutable objects.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(f)_
    
- **(i) Write a generator function to print Fibonacci numbers.** **(ii) What is the output of the following code :** `def simpleGeneratorFunc():` `yield 1` `yield 2` `x = simpleGeneratorFunc()` `print(next(x))` `print(next(x))` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 4(b)_
    
- **(ii) matrix =[[j for j in range(3)]for i in range(3)]** **print(matrix)** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(a), Subpart (ii)_
    

**Frequency Analysis**

- **Most repeated questions:** The immutability of tuples (`var = 'two'`) and the concept of Python Generator functions (`yield`, `next()`).
- **Frequently asked concepts:** Mutable vs. Immutable objects, Generators, List comprehensions, and basic String/Dictionary transformations.
- **Common derivations/numericals:** Output tracing of specific index manipulations and dictionary formations.
- **Trend analysis across years:** Consistent focus on the distinction between tuples and lists, alongside the application of generators and list comprehensions. Transitioning from generic loops to compact code logic over the years.

## Topic: Descriptive Statistics, Correlation and Covariance

- **(i) Find correlation between Monthly Income and Expenditure.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 5(a), Subpart (i)_
    
- **Using diagrams give example of each of the following data distributions :** (i) unimodal (ii) bimodal (iii) multimodal _Source: Paper ID 1673 / Year 2024 / Semester III, Q 4(a)_
    
- **(iv) Display statistical summary of the numerical attributes only.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 4(b), Subpart (iv)_
    
- **(iii) Compute the correlation and covariance between Hours_studied and Marks_obtained.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 3(a), Subpart (iii)_
    
- **Create a DataFrame of 8 rows and 8 columns containing random integers in the range of 1 to 10. Compute the correlation of each row with the preceding row.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 7(a)_
    

**Frequency Analysis**

- **Most repeated questions:** Finding the correlation between two specific numeric columns in a DataFrame.
- **Frequently asked concepts:** Statistical summary functions (`describe()`), data distribution diagrams (unimodal/bimodal), correlation, and covariance.
- **Common derivations/numericals:** Mathematical computation of correlation coefficients on generated or provided dummy data.
- **Trend analysis across years:** Earlier questions focused primarily on direct correlation calls, whereas 2024 questions introduce broader statistical plotting (distribution shapes) and complex DataFrame-row correlation.

---

# Unit 2: Array manipulation using Numpy

## Topic: Creating and Processing NumPy Arrays

- **Create an array num of size 2x3 filled with all zeros then insert [,] into array. Identify the shape of the array num.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(g)_
    
- **Find the output that will be produced on the execution of the following code snippet:** `a1 = np.zeros((2, 3))` `print(a1)` `a2 = [,]` `print(np.add(a1, a2))` `a1 = np.append(a1, a2, axis = 0)` `print(a1)` `print('Shape of array:', a1.shape)` _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(d)_
    
- **Construct a NumPy array, markSheet, to store marks obtained by 2 students in 3 subjects, where marks are between 60 and 100. Write Python statements to display the data type, shape and dimension of markSheet.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 2(b)_
    
- **Find the output that will be produced on the execution of the following code snippet:** `c1 = np.arange(0, 24, 2)` `c2 = c1.reshape((2, 6))` `print(c1, c2, sep = '\n')` `print(c2.reshape((3,4)))` `arr2[3, 3:] = 0` `print(c2)` `print(c1 * 2)` _Source: Paper ID 1673 / Year 2024 / Semester III, Q 5(a)_
    
- **Reshape the following array to dimension (2,6)** `[,,]` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(c)_
    

**Frequency Analysis**

- **Most repeated questions:** Operations determining array properties like `shape`, `dtype`, and `dimension`.
- **Frequently asked concepts:** `np.zeros()`, `np.arange()`, array arithmetic (`np.add()`, multiplication by scalar), and `reshape()`.
- **Common derivations/numericals:** Reshaping a flattened/1D array into various multi-dimensional matrices (e.g., 2x6, 3x4).
- **Trend analysis across years:** Reshape and size transformations have been ubiquitous across all semesters and years, demonstrating core importance.

## Topic: Indexing, Slicing, and Array Operations

- **Consider the given arr =. What will be the resulting array if these operations are performed arr[2:5], arr[-5: -1] and arr[::-2].** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(e)_
    
- **Consider a NumPy array, empSalary, containing salary of 10 employees. Write Python statements to do the following :** (i) Find total number of employees earning salary > 5000. (ii) Create a new array, incentive, to store incentives given to each employee where incentive is 10% of the salary. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(e)_
    
- **Find the output on the execution of the following code snippet :** `b1 = np.arange(6)` `b2 = np.array([,])` `print('i.\n', b1)` `print('ii.\n', b2)` `print('iii.\n', 2/b2)` `print('iv.\n', b1, b2)` `print('v.\n', b1[:1], b2[::2])` _Source: Paper ID 1673 / Year 2024 / Semester III, Q 3(b)_
    
- **What will be the output of the following codes?** (i) `import numpy as np` `arr = np.array([,])` `print(arr[1,-1], arr[-1:])` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(b), Subpart (i)_
    

**Frequency Analysis**

- **Most repeated questions:** Asking for the output of negative indexing and step-slicing (e.g., `arr[-1:]`, `arr[::-2]`).
- **Frequently asked concepts:** Advanced slicing (start:stop:step), boolean filtering (`salary > 5000`), and vectorized array arithmetic (`2/b2`, 10% calculation).
- **Common derivations/numericals:** Evaluating elements based on precise index traces.
- **Trend analysis across years:** NumPy questions remain heavily centered around syntax precision and understanding negative indexing logic.

---

# Unit 3: Data Manipulation using Pandas

## Topic: Data Structures (Series, DataFrame) and Basic Operations

- **(i) import pandas as pd** `obj3 = pd.Series(['wow', 'good', 'great'], index=)` `obj3.reindex(range(6), method='ffill')` `obj3` _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(a), Subpart (i)_
    
- **Write a code to read a CSV file with new delimiter as ‘;’ and line terminator as ‘\n’.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(h)_
    
- **Write a code to read the data from a csv file. Find the number of rows and columns in the data, replace missing values with zero, and remove duplicate values. Write the modified data back to the original file.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 3(b)_
    
- **Consider a data given below : [EMP ID, EMP NAME, SALARY]. Write a code for the following :** (i) Create a dataframe for the above data. (ii) Print elements of 2nd to 4th column of 3rd to 5th row. (iii) Print elements of all the columns for first two rows. _Source: Paper ID 1095 / Year 2022 / Semester V, Q 6(b)_
    
- **Consider the following dataframe, company, having details of employees of an organization : [Name, Age]. Using appropriate libraries, write Python statements to do the following and also show the output :** (i) Display the total number of distinct names of the employees. (ii) Compute the average age of the employees with the same name. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(b)_
    
- **Create a dataframe named section1 for the table section 1.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(c), Subpart (i)_
    
- **Consider the following dataframe, itemRate : [Item, Rate]. Write Python statements to do the following :** (i) Double the value of the column Rate of each item. (ii) Display the type of item with minimum rate. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 2(c)_
    
- **(i) Find names of students who got maximum marks.** **(ii) Find the average number of hours studied by the students.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 3(a), Subparts (i)(ii)_
    
- **Assume that the data given below is saved in an excel file ‘data.xlsx’ (with 4 columns Employee id, Department, Salary and Age): Write Python statements to do the following:** (i) Read data from the given excel file ‘data.xlsx’ into a dataframe, df1. Set Employee_id as the index of the df1. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 5(b), Subpart (i)_
    
- **Find the output that will be produced on the execution of the following code snippet :** (i) `s1 = pd.Series([5, 0, -4, 8]); print(s1); print(s1.rank())` (iii) `df1 = pd.DataFrame({'A':, 'B':})` `df2 = pd.DataFrame({'A':})` `print(df1); print(df2)` `df2['A'] = df1['A'] + 10` `print(df2); print(df2 > df1['B'].min())` _Source: Paper ID 1673 / Year 2024 / Semester III, Q 6(a)_
    
- **Given the following CSV file ‘employee.csv’ consisting of details of employees : Write Python statement(s) to do the following:** (a) Read data from the given CSV file ‘employee.csv’ into a dataframe empData. (b) Calculate and display the total salary for each role. (c) Display the total number of females along with their average salary. (e) Delete records with salary less than the average salary of all employees. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 7_
    
- **Give the output of the following code and identify the role of is_unique attribute in the code.** `import pandas as pd` `series = pd.Series()` `print(series)` `print("Is Unique: ", series.is_unique)` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(e)_
    
- **Write a program to create the given dataframe. [Table containing ID and Value headers with 'None' records]** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(g)_
    
- **Set the first column 'Id' as the row index of the given dataframe df.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(i) part 1_
    
- **(i) Provide the output of the following code :** `df = pd.DataFrame({'a':np.arange(1,7), 'b':np.arange(7,13), 'c':np.arange(12,18), 'd':np.arange(17,23), 'e':np.arange(23,29), 'f':np.arange(29,35)}, columns=['a', 'b', 'c', 'd', 'e','f'], index=['Svaksh', 'Sarah', 'Svaraj', 'Rivika', 'Rahul','Geet'])` `print(df)` `df.iloc[2:4,1,2]=np.NaN` `print(df)` `mapping = {'a': 'red', 'b': 'red', 'c': 'blue', 'd': 'blue', 'e': 'red', 'f': 'orange'}` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(j)_
    
- **Consider the following dataset to perform the following operations :** (i) Find all the rows where Age is greater than or equal to 12 and the Gender is male. (ii) If Age is greater than 20, then use the loc function to update Section with “S” and City with Pune. (iii) Select rows 1 to 2 with columns 2 to 3 using iloc. _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(k)_
    
- **What is the output of the following code :** `import pandas as pd` `fruits=['apple','orange','apple','apple']*2` `N=len(fruits)` `print(N)` `df=pd.DataFrame({'fruit':fruits,'basket_ID': np.arange(N),'count' : np.random.randint(3,15,size=N),'weight': np.random.uniform(0,4, size=N)})` `print(df)` `Fruit_cat=df['fruit'].astype('category')` `print(Fruit_cat)` `print(df.dtypes)` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(L)_
    
- **Write the code to read each row of a given csv file. Skip the header of the file while reading. Also print the number of rows and the field names.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 3(a)_
    

**Frequency Analysis**

- **Most repeated questions:** Operations focusing on CSV reading (`pd.read_csv`), filtering subsets based on conditions (e.g., specific age/gender), and `loc`/`iloc` bounds slicing.
- **Frequently asked concepts:** Series indexing, column mutation/computation (doubling rates, astype operations), row deletion based on statistics (e.g. deleting rows less than the average salary).
- **Common derivations/numericals:** Output evaluation for slicing (`iloc[2:4,1:2]`) and reading dataframes with attributes like `is_unique` or `.dtypes`.
- **Trend analysis across years:** Consistent focus on data retrieval (`read_csv`/`read_excel`) combined immediately with index manipulation and filtering out values. 2024 papers show a strong leaning towards `loc`/`iloc`.

## Topic: Handling Missing Data and Data Cleaning

- **Find the output that will be produced on the execution of the following code snippet :** `data = pd.DataFrame(,[np.NaN, 8, 10],[np.NaN, 12, np.NaN], [np.NaN, np.NaN, np.NaN]])` `print(data)` `print(data.dropna(thresh = 2))` `print(data.fillna(method = 'ffill', limit = 2))` _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(f)_
    
- **Find the output that will be produced on the execution of the following code snippet :** (ii) `data1 = pd.DataFrame({'One': ['a', 'b'] * 2 + ['b'], 'Two':})` `print(data1)` `data2 = data1.drop_duplicates(['One', 'Two'], keep='last')` `print(data1); print(data2)` _Source: Paper ID 1673 / Year 2024 / Semester III, Q 6(a), Subpart (ii)_
    
- **Given the following dataframe, provide the output for the following commands :** (i) df.dropna(thresh=2) (ii) df.dropna(how='all') (iii) df.dropna(how='all', axis=1) (iv) df.isnull() (v) df.isnull().values.any() _Source: Paper ID 4432 / Year 2024 / Semester V, Q 2(c)_
    
- **(i) Differentiate between ffill and bfill.** **(ii) Provide the output of the given code :** `import pandas as pd` `obj3 = pd.Series(['blue', 'purple', 'yellow'], index=)` `print(obj3.reindex(range(6), method='ffill'))` `print(obj3.reindex(range(6), method='bfill'))` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 3(b)_
    

**Frequency Analysis**

- **Most repeated questions:** How to use `.dropna(thresh=n)` and `.fillna(method='ffill')` correctly.
- **Frequently asked concepts:** Forward vs Backward fill (`ffill` vs `bfill`), thresh argument logic, and checking overall null properties (`isnull().values.any()`).
- **Common derivations/numericals:** Producing textual dataframe outputs when specific missing data lines are dropped based on varying `axis` and `how` parameters.
- **Trend analysis across years:** The concept of dropping vs keeping missing data continues to appear with rising complexity, combining arguments like `limit`, `how`, and `thresh`.

## Topic: Data Wrangling (Merging, Concatenating, Hierarchical Indexing)

- **Consider following piece of code and give the output.** `import pandas as pd` `a = pd.DataFrame({'id':, 'val': ['a', 'b', 'c', 'd']})` `b = pd.DataFrame({'id':, 'val': ['p', 'q', 'r', 's', 't', 'u']})` `c = pd.merge(a, b, on='id', how='right')` (i) How many ‘NaN’ values are in the dataframe ‘c’? (ii) Drop duplicate values from dataframe ‘b’ and keep the last duplicated value. _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(i)_
    
- **Create a dataframe with four rows and three columns and populate it with random values. Index of the rows are 'Utah', 'Ohio', 'Texas', 'Oregon' and column indexes are 'b', 'd', 'e'. Write a lambda function to compute the difference between the maximum and minimum of each column.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(f)_
    
- **(ii) Use map function to convert each value of Name into uppercase.** **(iii) Create a new data frame Info having a hierarchical index on columns Name and Gender.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 5(a), Subparts (ii)(iii)_
    
- **Consider the following code :** `import pandas as pd` `left = pd.DataFrame({'key1': ['foo', 'foo', 'bar'], 'key2': ['one', 'two', 'one'], 'lval':})` `right = pd.DataFrame({'key1':['foo', 'foo', 'bar', 'bar'], 'key2':['one', 'one', 'one', 'two'], 'rval':})` Provide output of the following : (i) pd.merge (left, right, on=['key1']) (ii) prop_cumsum=left.sort_values(by='key2', ascending=False).lval.cumsum() print(prop_cumsum) (iii) left.append(right) _Source: Paper ID 1095 / Year 2022 / Semester V, Q 6(a)_
    
- **Write Python statements to do the following :** (ii) Display details of all students of section 2 along with details of students of section 1 with the same Name. (iii) Display details of students with the same Name and RollNo in both sections. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(c), Subparts (ii)(iii)_
    
- **Consider the following dataframe, df:** `df = pd.DataFrame(np.arange(12).reshape(4, 3), index = [['North', 'North', 'South', 'South'],], columns = [['Delhi', 'Delhi', 'Chandigarh'], ['Green', 'Red', 'Green']])` Find the output that will be produced on the execution of the following code snippet : (i) print(df) (ii) df.index.names = ['key1', 'key2'] print(df) df1=df.swaplevel('key1', 'key2') print(df1) (iii) df2=df1.sort_index(level=0) print(df2) _Source: Paper ID 1673 / Year 2024 / Semester III, Q 2(a)_
    
- **Differentiate between Pandas.merge and pandas.concat.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 2(a), Subpart (ii)_
    
- **Write the code to merge the two given datasets using key1, key2.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 5(b)_
    

**Frequency Analysis**

- **Most repeated questions:** Merging two specific DataFrames using `.merge()` on specific keys (like 'id', or 'key1' and 'key2').
- **Frequently asked concepts:** Outer/Right joins, distinguishing between concat and merge, Swap levels in MultiIndex (Hierarchical indexing), mapping operations.
- **Common derivations/numericals:** Output traces of merging when keys are duplicated in left vs right dataframes resulting in cartesian products.
- **Trend analysis across years:** Hierarchical indexing features prominently as output tracing code in both 2022 and 2024 tests.

## Topic: Binning and Discretization

- **Consider the data array = [0.9296, 0.3164, 0.1839, 0.2046, 0.5677, 0.5955, 0.9645, 0.6532, 0.7489, 0.6536] of 10 floating-point values. Write code for following :** (i) Create 5 bins of the array using the cut method. (ii) Create 5 bins of the array using the qcut method. (iii) Create 5 bins of the array withprecision = 2 using cut method. Also explain the usage of parameter precision. _Source: Paper ID 1095 / Year 2022 / Semester V, Q 5(b)_
    
- **Consider an array, ages, consisting of age of 12 people. Using appropriate libraries, write code to :** (i) Create four bins of the array ages, using right side closed intervals (18−25], (25−35], (35−60], (60−100]. Name the categories as 'Youth', 'YoungAdult', 'MiddleAged' and 'Senior' respectively. Display the number of values in each category. (ii) Create four equal-sized categories of the array ages. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 6(b)_
    
- **Differentiate between qcut and cut methods.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 2(a), Subpart (i)_
    
- **Consider the following numeric grades (out of 4). Formulate bins for the given grades as per the following condition :** [Below 2.5: Very bad, Between 2.5 to 3: Bad, Between 3 to 3.25: Average, Between 3.25 to 3.5: Good, Between 3.5 to 3.75: Very good, Between 3.75 to 4: Excellent] _Source: Paper ID 4432 / Year 2024 / Semester V, Q 2(b)_
    

**Frequency Analysis**

- **Most repeated questions:** Contrasting `cut` and `qcut` functions computationally and theoretically.
- **Frequently asked concepts:** Custom interval arrays, adding string labels to cut intervals (`labels=` arg), right side inclusive properties (`right=True/False`), handling variable precision in labels (`precision=n`).
- **Common derivations/numericals:** Dividing an explicit list/array into discrete categorical bins.
- **Trend analysis across years:** Standard usage of bins transitioning into assigning business-logic labels (like 'Youth', 'Senior' or Grade strings) on the grouped categorical items.

## Topic: Time Series Handling

- **Generate DatetimeIndex of length 20 where each index will be Tuesday of the third week of a month starting from 10-Jan-2022.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(j)_
    
- **Consider the code given below :** `import pandas as pd` `from datetime import datetime` `dates = [datetime(2011,1,2),datetime(2011,1,5), datetime(2011,1,7),datetime(2011,1,8), datetime(2011,1,10),datetime(2011,1,12)]` `ts = pd.Series(np.random.randn(6), index=dates)` Provide output for the following code: (i) print (ts) (ii) print(ts + ts[::−1]) (iii) print (ts.index) _Source: Paper ID 1095 / Year 2022 / Semester V, Q 7(a)_
    
- **Write a code to convert string of date ‘2022-10-20’ to string of date ‘20/10/2022’.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 7(b)_
    
- **Provide output of the following code :** `rng=pd.date_range('2010-01-01',periods=12,freq='T')` `ts= pd.Series(np.arange(12), indexing=rng)` `print(ts)` `print(ts.resample('5min', closed= 'right').sum())` `print(ts.resample('5min', closed= 'right', label='right', loffeset= '-1s').sum())` `print(ts.resample('5min').ohlc())` _Source: Paper ID 1095 / Year 2022 / Semester V, Q 7(c)_
    
- **Provide code to create a time-series with two index labels- 2011/9/01 and 2011/9/02. Assign random values.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(a)_
    
- **Provide the output of the following code :** `from datetime import datetime, date, time` `dt = datetime(2011, 10, 29, 20, 30, 21)` `dt2 = datetime(2011, 11, 15, 22, 30)` `delta = dt2 - dt` `print(delta)` `print(type(delta))` `print(dt.replace(minute=0, second=0))` _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(h)_
    
- **Create a Timeseries Dataframe with date range 01-02-2022 to 30-02-2022 with 1 min frequency interval. The dataframe has two columns populated with random values.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 6(a)_
    
- **Identify the need to resample Timeseries data.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 6(b)_
    
- **Consider following dataset. [Datetime, value1, value2, value3]** (i) Resample for 10min with sum function for value1, mean for value2 and max for value3. (ii) Downsample data to 30s. _Source: Paper ID 4432 / Year 2024 / Semester V, Q 6(c)_
    

**Frequency Analysis**

- **Most repeated questions:** Operations executing Time Series Resampling (e.g., using `.sum()` or `.ohlc()` on `resample('5min')`).
- **Frequently asked concepts:** Generating index with `date_range`, frequency strings (`'T'`, `5min`), manipulating basic `datetime` formats, and `TimeDelta` variables.
- **Common derivations/numericals:** Output traces calculating precise offsets and bins defined by resample boundaries (`closed='right', label='right'`).
- **Trend analysis across years:** Continual emphasis on Downsampling/Upsampling mechanics, moving from strict output predicting (2022) to writing the specific resample aggregation mapping configurations (2024).

---

# Unit 4: Plotting and Visualization

## Topic: Matplotlib & Pandas Plotting

- **(iii) import pandas as pd; df=pd.DataFrame... Give the output for df.plot.bar().** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(a), Subpart (iii)_
    
- **Write a code program to draw a scatter plot comparing marks of Mathematics= and Science = subjects. Import the necessary libraries. Title the plot as ‘Marks Comparison’ and label y-axis as ‘Marks Scored’. Assign red color to mathematics marks points and blue color to science marks points.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 4(b)_
    
- **Given rainfall = captured for 5 days of a month, days =. Write code in Python to plot a line with days and rainfall as x and y axis respectively. Mark each point with a red circle of size 20. Add a title to the graph. (Make use of appropriate libraries.)** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(a)_
    
- **(iv) Plot the heatmap of columns Hours_studied and Marks_obtained of the dataframe Student.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 3(a), Subpart (iv)_
    
- **(v) Draw a boxplot of the sales.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 4(b), Subpart (v)_
    
- **(ii) Create a figure and add two subplots in it. In the first subplot, create a scatter plot between Salary and Age. Give labels to the x-axis as Salary and the y-axis as Age. Also, give a title to this plot. Discretize Salary into 3 equal bins. In the second subplot, draw a figure to visualize the count of the number of employees in each of these bins.** **(iii) Save the plotted figure to a file named 'Employees.png'.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 5(b), Subparts (ii)(iii)_
    
- **(d) Compare the highest and lowest salary for each gender using bar plot.** _Source: Paper ID 1673 / Year 2024 / Semester III, Q 7(d)_
    
- **Consider the following table that lists the last week Delhi’s AQI. [AQI, Date]** (i) Plot a line graph showing AQI (Air Quality Index) against date with line colour as red, line width as “4pixels” and dashed line style. (ii) Add title “Delhi AQI for last ten days”. (iii) Set label for x-axis “Date” and y-axis “AQI”. (iv) Show grids in the background. (v) Set marker as ‘*’. _Source: Paper ID 4432 / Year 2024 / Semester V, Q 7(b)_
    

**Frequency Analysis**

- **Most repeated questions:** Drawing a scatter plot or line graph and customizing parameters like `title`, `xlabel`, `ylabel`, and marker aesthetics.
- **Frequently asked concepts:** Defining basic colors, subplots manipulation, `.savefig()`, heatmaps for correlation visualisations, and utilizing basic `.plot.bar()` pandas integration.
- **Common derivations/numericals:** Formatting exact marker parameters (`color='red'`, `linestyle='dashed'`, `marker='*'`).
- **Trend analysis across years:** Visualization requirements have become significantly more descriptive, mandating specific visual features like markers, dashes, pixel widths, grid display, and multi-axes layouts compared to standard simple plots.

## Topic: Data Aggregation, GroupBy and Pivot Tables

- **What is a pivot table? Give one example.** _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(b)_
    
- **Consider dataframe df. [key and value setup] What will be the output of the following statements?** (ii) Write a code to group the dataframe using key. (iii) Multiply each group value by 2. _Source: Paper ID 1095 / Year 2022 / Semester V, Q 1(k), Subparts (ii)(iii)_
    
- **Consider a dataframe df as : [Table setup]. Provide the output for the following :** (ii) m1 = df['data1'].groupby([df['key1'], df['key2']]).mean(); print(m1) (iii) m2 = df['data1'].groupby (df['key1']).mean() (iv) pieces = dict(list(df.groupby('key1'))); pieces['b'] (v) for(k1,k2),group in df.groupby(['key1','key2']): print ((k1, k2)) print(group) _Source: Paper ID 1095 / Year 2022 / Semester V, Q 2(a)_
    
- **Consider the following dataframe, company [Name, Age]. Write Python statements to:** (i) Display the total number of distinct names of the employees. (ii) Compute the average age of the employees with the same name. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 1(b)_
    
- **Consider the following dataframe, company, showing details of sales done by salespersons in two quarters : Write Python statements to do the following :** (i) Find the maximum and minimum sales for Brazil. (ii) Display total sales for each country. (iii) Display the name of the salesperson with maximum average sales. _Source: Paper ID 1673 / Year 2024 / Semester III, Q 4(b), Subparts (i)(ii)(iii)_
    
- **Create a pivot table of df to display the total number of admissions as per 'Section' and 'Gender'.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(i), part 2_
    
- **(ii) Using the above dataframe, group df by mapping and find the sum.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 1(j), Subpart (ii)_
    
- **Consider following dataframe. [ord_no, purch_amt, ord_date, customer_id, salesman_id]. With respect to the above dataframe, write the code for the following :** (i) Group the data on the column ord_date and calculate the total purchase amount purch_amt year wise and month wise. (ii) Group the data on the column customer_id and create a list of order date ord_date for each group. (iii) Group on the columns customer_id, salesman_id and then sort sum of purch_amt within the groups. _Source: Paper ID 4432 / Year 2024 / Semester V, Q 4(a)_
    
- **Write the code to split the given dataset into groups based on customer_id and create a list of order date ord_date for each group.** _Source: Paper ID 4432 / Year 2024 / Semester V, Q 4(c)_
    

**Frequency Analysis**

- **Most repeated questions:** Grouping data by a specific column (or columns) and performing aggregate mathematical checks (mean/sum/count).
- **Frequently asked concepts:** The `groupby()` mechanic, iterating over a groupby object, transforming groups into dictionary lists (`dict(list(df.groupby()))`), multi-key aggregates, and structuring Pivot tables (`pd.pivot_table`).
- **Common derivations/numericals:** Output traces of multiple grouped indexes computing mean arrays.
- **Trend analysis across years:** Standard calculation logic has shifted towards handling aggregate mappings (like list generation of elements grouped by IDs) and extracting the `max` / `min` properties evaluated across aggregated groups.