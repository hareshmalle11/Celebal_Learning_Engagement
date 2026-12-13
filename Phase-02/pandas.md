# **Pandas**

## **1. Introduction to Pandas**

Pandas is an open-source Python library used for data manipulation, data analysis, and data cleaning. It provides powerful data structures that make it easier to work with structured data such as CSV files, Excel sheets, and database tables.

Pandas is widely used in data analytics, machine learning, and data science for preparing and analyzing datasets.

### **Main Features of Pandas**

1. Handles structured data in rows and columns.
2. Supports reading and writing CSV, Excel, JSON, and SQL data.
3. Provides functions for filtering, sorting, and transforming data.
4. Supports combining multiple datasets using merging and concatenation.
5. Provides aggregation and grouping operations.
6. Handles missing and duplicate values.
7. Supports statistical analysis and data exploration.

### **Installing and Importing Pandas**

```
pip install pandas
```

Import the library:

```
import pandas as pd
```

The alias `pd` is commonly used to access Pandas functions.

## **2. Pandas Data Structures**

Pandas mainly provides two important data structures:

1. Series
2. DataFrame

### **A. Series**

A Series is a one-dimensional labeled data structure that can store values of different data types.

It is similar to a single column in a table.

**Example:**

```
import pandas as pdmarks = pd.Series([85, 90, 78, 95])print(marks)
```

Output:

```
0    85
1    90
2    78
3    95
dtype: int64
```

Here, the left side represents the index, and the right side represents the values.

A Series can also have custom indexes:

```
marks = pd.Series(    [85, 90, 78],    index=["Ravi", "Priya", "Arun"])print(marks)
```

### **B. DataFrame**

A DataFrame is a two-dimensional labeled data structure consisting of rows and columns.

It is similar to a table in a relational database or an Excel worksheet.

A DataFrame can contain multiple columns with different data types.

**Example:**

```
import pandas as pddata = {    "Name": ["Ravi", "Priya", "Arun"],    "Age": [21, 22, 20],    "Marks": [85, 90, 78]}df = pd.DataFrame(data)print(df)
```

Output:

|   | Name  | Age | Marks |
| - | ----- | --- | ----- |
| 0 | Ravi  | 21  | 85    |
| 1 | Priya | 22  | 90    |
| 2 | Arun  | 20  | 78    |

Here:

- Each row represents a record.
- Each column represents an attribute.
- The index identifies each row.
- The column names describe the stored information.

### **Important DataFrame Operations**

**1. Viewing data**

```
df.head()       # First 5 rowsdf.tail()       # Last 5 rowsdf.head(3)      # First 3 rowsdf.sample(2)    # Random 2 rows
```

**2. Understanding the dataset**

```
df.shape        # Number of rows and columnsdf.columns      # Column namesdf.index        # Row indexdf.dtypes       # Data types of columnsdf.info()       # Dataset informationdf.describe()   # Statistical summary
```

**3. Selecting columns**

```
df["Name"]                 # Single columndf[["Name", "Marks"]]      # Multiple columns
```

**4. Selecting rows**

```
df.loc[0]       # Select row using labeldf.iloc[0]      # Select row using integer position
```

**Difference between loc and iloc:**

| loc                                  | iloc                                    |
| ------------------------------------ | --------------------------------------- |
| Label-based selection                | Position-based selection                |
| Uses row and column labels           | Uses integer positions                  |
| Includes the ending label in a slice | Excludes the ending position in a slice |

**5. Filtering data**

```
df[df["Marks"] > 80]
```

This returns only students whose marks are greater than 80.

Multiple conditions can be applied:

```
df[(df["Age"] > 20) & (df["Marks"] > 80)]
```

**6. Adding and modifying columns**

```
df["Grade"] = ["A", "A+", "B"]df["Marks"] = df["Marks"] + 5
```

**7. Deleting columns and rows**

```
df.drop("Age", axis=1, inplace=True)df.drop(0, axis=0, inplace=True)
```

- `axis=1` refers to columns.
- `axis=0` refers to rows.
- `inplace=True` modifies the existing DataFrame.

**8. Sorting data**

```
df.sort_values("Marks", ascending=False)
```

**9. Reading and writing files**

```
df = pd.read_csv("students.csv")df = pd.read_excel("students.xlsx")df.to_csv("output.csv", index=False)df.to_excel("output.xlsx", index=False)
```

## **3. Merging DataFrames**

Merging is the process of combining two or more DataFrames based on a common column or key.

It is similar to SQL JOIN operations.

For example, consider two datasets containing student details and department details.

**Student DataFrame**

```
students = pd.DataFrame({    "Student_ID": [101, 102, 103, 104],    "Name": ["Ravi", "Priya", "Arun", "Sneha"],    "Dept_ID": [1, 2, 1, 3]})
```

**Department DataFrame**

```
departments = pd.DataFrame({    "Dept_ID": [1, 2, 4],    "Department": ["AI&ML", "CSE", "ECE"]})
```

### **Types of Merging**

Pandas provides four commonly used merge types through the `how` parameter.

### **A. Inner Join**

Returns only the records that have matching keys in both DataFrames.

```
result = pd.merge(    students,    departments,    on="Dept_ID",    how="inner")print(result)
```

Output:

| Student_ID | Name  | Dept_ID | Department |
| ---------- | ----- | ------- | ---------- |
| 101        | Ravi  | 1       | AI&ML      |
| 102        | Priya | 2       | CSE        |
| 103        | Arun  | 1       | AI&ML      |

Department ID 3 is excluded because it does not exist in the department DataFrame.

### **B. Left Join**

Returns all records from the left DataFrame and matching records from the right DataFrame.

```
result = pd.merge(    students,    departments,    on="Dept_ID",    how="left")
```

Output:

| Student_ID | Name  | Dept_ID | Department |
| ---------- | ----- | ------- | ---------- |
| 101        | Ravi  | 1       | AI&ML      |
| 102        | Priya | 2       | CSE        |
| 103        | Arun  | 1       | AI&ML      |
| 104        | Sneha | 3       | NaN        |

All students are retained. The unmatched department is represented by `NaN`.

### **C. Right Join**

Returns all records from the right DataFrame and matching records from the left DataFrame.

```
result = pd.merge(    students,    departments,    on="Dept_ID",    how="right")
```

Output:

| Student_ID | Name  | Dept_ID | Department |
| ---------- | ----- | ------- | ---------- |
| 101        | Ravi  | 1       | AI&ML      |
| 103        | Arun  | 1       | AI&ML      |
| 102        | Priya | 2       | CSE        |
| NaN        | NaN   | 4       | ECE        |

All departments are retained, including departments without students.

### **D. Outer Join**

Returns all records from both DataFrames. Matching records are combined, and unmatched values are filled with `NaN`.

```
result = pd.merge(    students,    departments,    on="Dept_ID",    how="outer")
```

Output:

| Student_ID | Name  | Dept_ID | Department |
| ---------- | ----- | ------- | ---------- |
| 101        | Ravi  | 1       | AI&ML      |
| 103        | Arun  | 1       | AI&ML      |
| 102        | Priya | 2       | CSE        |
| 104        | Sneha | 3       | NaN        |
| NaN        | NaN   | 4       | ECE        |

### **Comparison of Merge Types**

| Merge Type | Records Returned                            |
| ---------- | ------------------------------------------- |
| Inner      | Only matching records                       |
| Left       | All left records and matching right records |
| Right      | All right records and matching left records |
| Outer      | All records from both DataFrames            |

### **Important Parameters in merge()**

```
pd.merge(    df1,    df2,    on="ID",    how="inner",    suffixes=("_left", "_right"))
```

- `on`: Common column used for merging.
- `how`: Type of join.
- `left_on`: Key column from the left DataFrame.
- `right_on`: Key column from the right DataFrame.
- `suffixes`: Names added to duplicate column names.

If the key columns have different names:

```
pd.merge(    df1,    df2,    left_on="Student_ID",    right_on="ID",    how="inner")
```

## **4. GroupBy Operations**

GroupBy is used to divide data into groups based on one or more columns and perform calculations on each group.

It follows the **Split–Apply–Combine** approach:

1. Split: Divide the dataset into groups.
2. Apply: Perform calculations on each group.
3. Combine: Combine the results into a new output.

Consider the following dataset:

```
import pandas as pddata = {    "Name": ["Ravi", "Priya", "Arun", "Sneha", "Kiran"],    "Department": ["AI", "CSE", "AI", "CSE", "AI"],    "Salary": [40000, 50000, 45000, 55000, 42000]}df = pd.DataFrame(data)
```

### **A. Grouping by a Single Column**

```
result = df.groupby("Department")["Salary"].mean()print(result)
```

Output:

```
Department
AI     42333.33
CSE    52500.00
```

This calculates the average salary for each department.

### **B. Common GroupBy Functions**

| Function  | Purpose                       |
| --------- | ----------------------------- |
| sum()     | Calculates the total          |
| mean()    | Calculates the average        |
| min()     | Finds the minimum             |
| max()     | Finds the maximum             |
| count()   | Counts non-null values        |
| size()    | Counts rows in each group     |
| std()     | Calculates standard deviation |
| median()  | Calculates the median         |
| nunique() | Counts distinct values        |

**Examples:**

```
df.groupby("Department")["Salary"].sum()df.groupby("Department")["Salary"].max()df.groupby("Department")["Salary"].min()df.groupby("Department")["Salary"].count()
```

### **C. Grouping by Multiple Columns**

Data can be grouped using more than one column.

```
result = df.groupby(    ["Department", "Name"])["Salary"].sum()
```

This creates groups based on the combination of Department and Name.

### **D. Applying Multiple Aggregations**

The `agg()` function allows multiple calculations to be performed simultaneously.

```
result = df.groupby("Department")["Salary"].agg(    ["sum", "mean", "max", "min", "count"])print(result)
```

Output:

| Department | sum    | mean     | max   | min   | count |
| ---------- | ------ | -------- | ----- | ----- | ----- |
| AI         | 127000 | 42333.33 | 45000 | 40000 | 3     |
| CSE        | 105000 | 52500    | 55000 | 50000 | 2     |

### **E. GroupBy with Multiple Columns**

```
result = df.groupby("Department").agg(    Total_Salary=("Salary", "sum"),    Average_Salary=("Salary", "mean"),    Employee_Count=("Name", "count"))
```

This produces a summary containing total salary, average salary, and employee count for each department.

### **Applications of GroupBy**

- Calculating department-wise salaries.
- Finding category-wise sales.
- Calculating monthly revenue.
- Counting customers by city.
- Finding average marks by subject.

## **5. Pivot Tables**

A pivot table is used to summarize and reorganize data based on selected rows, columns, and values.

It helps analyze large datasets by presenting summarized information in a table format.

Pandas provides the `pivot_table()` function to create pivot tables.

Consider the following sales dataset:

```
data = {    "Region": ["North", "North", "South", "South", "North", "South"],    "Product": ["Laptop", "Mobile", "Laptop", "Mobile", "Laptop", "Mobile"],    "Sales": [50000, 20000, 60000, 30000, 40000, 25000]}df = pd.DataFrame(data)
```

### **A. Basic Pivot Table**

```
result = pd.pivot_table(    df,    values="Sales",    index="Region",    aggfunc="sum")print(result)
```

Output:

| Region | Sales  |
| ------ | ------ |
| North  | 110000 |
| South  | 115000 |

This calculates the total sales for each region.

### **B. Pivot Table with Rows and Columns**

```
result = pd.pivot_table(    df,    values="Sales",    index="Region",    columns="Product",    aggfunc="sum")print(result)
```

Output:

| Region | Laptop | Mobile |
| ------ | ------ | ------ |
| North  | 90000  | 20000  |
| South  | 60000  | 55000  |

This displays product-wise sales across different regions.

### **C. Multiple Aggregation Functions**

```
result = pd.pivot_table(    df,    values="Sales",    index="Region",    columns="Product",    aggfunc=["sum", "mean"])
```

This calculates both total and average sales for every region and product combination.

### **D. Handling Missing Combinations with fill_value**

```
result = pd.pivot_table(    df,    values="Sales",    index="Region",    columns="Product",    aggfunc="sum",    fill_value=0)
```

Missing combinations are represented as zero.

### **Important Parameters**

| Parameter  | Purpose                             |
| ---------- | ----------------------------------- |
| values     | Column to summarize                 |
| index      | Column used for rows                |
| columns    | Column used for table columns       |
| aggfunc    | Aggregation function                |
| fill_value | Replaces missing output values      |
| margins    | Adds row and column totals          |
| dropna     | Controls handling of missing values |

For example:

```
pd.pivot_table(    df,    values="Sales",    index="Region",    columns="Product",    aggfunc="sum",    fill_value=0,    margins=True)
```

The `margins=True` option adds an overall total row and column.

### **Difference Between GroupBy and Pivot Table**

| GroupBy                               | Pivot Table                                             |
| ------------------------------------- | ------------------------------------------------------- |
| Groups data based on selected columns | Rearranges data into a summary table                    |
| Mainly used for aggregation           | Used for aggregation and cross-tabulation               |
| Produces Series or DataFrame results  | Produces a structured DataFrame                         |
| Useful for calculations by groups     | Useful for comparing categories across rows and columns |

## **6. Handling Null Values in Pandas**

Real-world datasets often contain missing or null values because of incomplete records, data collection errors, or unavailable information.

Pandas represents missing values using `NaN`, `None`, or `NaT`, depending on the data type.

Handling missing values is an important part of data cleaning and preprocessing.

Consider the following dataset:

```
data = {    "Name": ["Ravi", "Priya", "Arun", "Sneha"],    "Age": [21, None, 23, 22],    "Salary": [40000, 50000, None, 60000],    "City": ["Hyderabad", "Chennai", None, "Delhi"]}df = pd.DataFrame(data)
```

### **A. Detecting Missing Values**

Pandas provides the following functions:

**isnull()**

Returns `True` for missing values and `False` for available values.

```
df.isnull()
```

**notnull()**

Returns `True` for available values and `False` for missing values.

```
df.notnull()
```

**Checking the total number of missing values:**

```
df.isnull().sum()
```

This calculates the number of missing values in each column.

**Checking whether any missing values exist:**

```
df.isnull().any()
```

**Checking the total missing values in the entire DataFrame:**

```
df.isnull().sum().sum()
```

### **B. Removing Missing Values**

The `dropna()` function removes rows or columns containing missing values.

**1. Removing rows containing null values**

```
df.dropna()
```

**2. Removing columns containing null values**

```
df.dropna(axis=1)
```

**3. Removing rows where all values are null**

```
df.dropna(how="all")
```

**4. Removing rows based on a particular column**

```
df.dropna(subset=["Age"])
```

**5. Removing rows with fewer than two non-null values**

```
df.dropna(thresh=2)
```

The `thresh` parameter specifies the minimum number of non-null values required to retain a row or column.

### **C. Filling Missing Values**

The `fillna()` function replaces missing values with specified values.

**1. Replacing missing values with a fixed value**

```
df["Age"] = df["Age"].fillna(0)
```

**2. Replacing missing values with the mean**

```
df["Age"] = df["Age"].fillna(df["Age"].mean())
```

The mean is commonly used for numerical data when it is appropriate for the distribution.

**3. Replacing missing values with the median**

```
df["Salary"] = df["Salary"].fillna(df["Salary"].median())
```

The median is useful when numerical data contains outliers or is skewed.

**4. Replacing missing values with the mode**

```
df["City"] = df["City"].fillna(df["City"].mode()[0])
```

The mode is the most frequently occurring value and is commonly used for categorical data.

### **D. Forward Fill and Backward Fill**

These methods fill missing values using nearby available values.

**Forward Fill (ffill):**

Uses the previous available value.

```
df["Age"] = df["Age"].ffill()
```

**Backward Fill (bfill):**

Uses the next available value.

```
df["Age"] = df["Age"].bfill()
```

These methods are especially useful for time-series data when carrying forward or backward an observation is meaningful.

### **E. Interpolation**

Interpolation estimates missing numerical values using surrounding observations.

```
df["Salary"] = df["Salary"].interpolate()
```

For example, if a series contains:

```
100, NaN, 300
```

Linear interpolation estimates the missing value as 200.

### **F. Replacing Specific Values**

The `replace()` function replaces specified values.

```
df["City"] = df["City"].replace("Unknown", "Hyderabad")
```

This is useful when missing or invalid information is represented by text instead of actual null values.

### **Comparison of Null Handling Methods**

| Method        | Purpose                            |
| ------------- | ---------------------------------- |
| isnull()      | Identifies missing values          |
| notnull()     | Identifies non-missing values      |
| dropna()      | Removes missing records            |
| fillna()      | Replaces missing values            |
| ffill()       | Fills using previous values        |
| bfill()       | Fills using next values            |
| interpolate() | Estimates missing numerical values |
| replace()     | Replaces specified values          |

### **Choosing the Right Method**

- Use `dropna()` when missing records are few and can safely be removed.
- Use mean imputation when numerical data is reasonably distributed and the mean is representative.
- Use median imputation when data contains outliers or is skewed.
- Use mode imputation for categorical values.
- Use forward fill or backward fill for suitable sequential or time-series data.
- Use interpolation when estimating missing numerical values from neighboring observations is reasonable.

The method should be selected based on the dataset and the reason for missing information. Replacing every missing value with zero is not always appropriate because zero may represent a meaningful value.

## **7. Important Additional Pandas Operations**

The following operations are commonly used during data cleaning and analysis.

### **Removing Duplicate Records**

```
df.drop_duplicates()
```

Removes duplicate rows.

```
df.drop_duplicates(subset=["Name"])
```

Removes duplicates based on the Name column.

### **Changing Data Types**

```
df["Age"] = df["Age"].astype("int64")
```

Converts a column into the specified data type. This conversion requires the values to be compatible with the target type.

### **Renaming Columns**

```
df.rename(    columns={"Name": "Student_Name"},    inplace=True)
```

### **Applying Functions**

```
df["Salary"] = df["Salary"].apply(lambda x: x * 1.10)
```

Increases each salary by 10%.

### **Concatenating DataFrames**

Concatenation combines DataFrames along rows or columns.

```
result = pd.concat([df1, df2], axis=0)
```

Combines rows.

```
result = pd.concat([df1, df2], axis=1)
```

Combines columns.

**Difference between merge and concat:**

- `merge()` combines DataFrames using common keys, similar to SQL joins.
- `concat()` combines DataFrames along rows or columns.

## **8. Summary of Important Pandas Functions**

| Operation               | Pandas Function     |
| ----------------------- | ------------------- |
| Create DataFrame        | `pd.DataFrame()`    |
| Read CSV                | `pd.read_csv()`     |
| Display first rows      | `head()`            |
| Display last rows       | `tail()`            |
| Dataset information     | `info()`            |
| Statistical summary     | `describe()`        |
| Select rows by label    | `loc[]`             |
| Select rows by position | `iloc[]`            |
| Filter records          | Boolean indexing    |
| Merge DataFrames        | `pd.merge()`        |
| Concatenate DataFrames  | `pd.concat()`       |
| Group records           | `groupby()`         |
| Aggregate values        | `agg()`             |
| Create pivot table      | `pd.pivot_table()`  |
| Detect missing values   | `isnull()`          |
| Remove missing values   | `dropna()`          |
| Fill missing values     | `fillna()`          |
| Remove duplicates       | `drop_duplicates()` |
| Sort values             | `sort_values()`     |
| Change data type        | `astype()`          |

