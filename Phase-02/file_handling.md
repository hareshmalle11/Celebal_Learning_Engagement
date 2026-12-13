# **File Handling in Python**

File handling means **reading data from files and writing data into files** using Python.

Python commonly works with different file formats:

1. **CSV** – Stores tabular data in rows and columns.
2. **JSON** – Stores data in a structured key-value format.
3. **Parquet** – Stores tabular data in a compressed, column-oriented format.

Let's understand each one.

## **1. CSV files**

CSV stands for **Comma-Separated Values**.

It stores data in rows, with each value separated by a comma.

Example: `students.csv`

```
id,name,age,marks
1,Haresh,21,85
2,Gokul,22,90
3,Rithesh,21,78
```

### **Reading a CSV file**

Python provides the built-in `csv` module.

```
import csvwith open("students.csv", "r") as file:    reader = csv.DictReader(file)    for row in reader:        print(row)
```

Output:

```
{'id': '1', 'name': 'Haresh', 'age': '21', 'marks': '85'}{'id': '2', 'name': 'Gokul', 'age': '22', 'marks': '90'}{'id': '3', 'name': 'Rithesh', 'age': '21', 'marks': '78'}
```

**Important points:**

- `open()` opens the file.
- `"r"` means read mode.
- `csv.DictReader()` reads each row as a dictionary.
- `with` automatically closes the file after the operation.
- CSV values are read as strings by default.

### **Writing to a CSV file**

```
import csvstudents = [    ["id", "name", "age"],    [1, "Haresh", 21],    [2, "Gokul", 22]]with open("output.csv", "w", newline="") as file:    writer = csv.writer(file)    writer.writerows(students)
```

This creates `output.csv` with the given rows.

- `"w"` means write mode. It creates a file or overwrites an existing file.
- `writerows()` writes multiple rows.
- `newline=""` prevents unwanted blank rows, particularly on Windows.

If you want to add data without deleting existing content, use `"a"` (append mode).

### **Using Pandas with CSV**

For data analysis, Pandas is commonly used because it makes working with tabular data easier.

```
import pandas as pddf = pd.read_csv("students.csv")print(df.head())
```

Writing:

```
df.to_csv("output.csv", index=False)
```

`index=False` prevents Pandas from writing its row index as an extra column.

## **2. JSON files**

JSON stands for **JavaScript Object Notation**.

It stores structured data using key-value pairs. It supports objects, arrays, strings, numbers, booleans and null values.

Example: `student.json`

```
{
    "id": 1,
    "name": "Haresh",
    "age": 21,
    "skills": ["Python", "SQL", "Spark"]
}
```

### **Reading a JSON file**

Python provides the built-in `json` module.

```
import jsonwith open("student.json", "r") as file:    data = json.load(file)print(data)print(data["name"])print(data["skills"])
```

Output:

```
{'id': 1, 'name': 'Haresh', 'age': 21, 'skills': ['Python', 'SQL', 'Spark']}Haresh['Python', 'SQL', 'Spark']
```

**Important:** `json.load()` reads JSON data from a file and converts it into Python objects.

Common conversions:

| JSON type    | Python type      |
| ------------ | ---------------- |
| Object       | Dictionary       |
| Array        | List             |
| String       | String           |
| Number       | Integer or float |
| true / false | True / False     |
| null         | None             |

### **Writing to a JSON file**

```
import jsonstudent = {    "id": 1,    "name": "Haresh",    "age": 21,    "skills": ["Python", "SQL"]}with open("output.json", "w") as file:    json.dump(student, file, indent=4)
```

- `json.dump()` writes Python data into a JSON file.
- `indent=4` formats the JSON to make it readable.

### `load()`**&#x20;vs&#x20;**`loads()`**&#x20;and&#x20;**`dump()`**&#x20;vs&#x20;**`dumps()`

These four methods are important.

| Method         | Purpose                                |
| -------------- | -------------------------------------- |
| `json.load()`  | Read JSON from a file                  |
| `json.loads()` | Convert a JSON string into Python data |
| `json.dump()`  | Write Python data into a file as JSON  |
| `json.dumps()` | Convert Python data into a JSON string |

Example of `loads()`:

```
import jsonjson_data = '{"name": "Haresh", "age": 21}'data = json.loads(json_data)print(data["name"])
```

Output: `Haresh`

## **3. Parquet files**

Parquet is a **columnar storage file format** commonly used in big data processing.

Unlike CSV, which stores data row by row, Parquet stores data in a column-oriented structure.

For example, consider this table:

| ID | Name    | Age |
| -- | ------- | --- |
| 1  | Haresh  | 21  |
| 2  | Gokul   | 22  |
| 3  | Rithesh | 21  |

In CSV, records are stored row by row.

In Parquet, values are organized by columns, making it efficient to read only the columns required.

**CSV – Row-oriented representation**

```
1, Haresh, 21
2, Gokul, 22
3, Rithesh, 21
```

**Parquet – Column-oriented concept**

```
ID:   1, 2, 3
Name: Haresh, Gokul, Rithesh
Age:  21, 22, 21
```

Conceptual representation, not the actual binary Parquet file structure.

### **Why use Parquet?**

- **Columnar storage:** Reads only the required columns instead of entire rows.
- **Compression:** Usually takes less storage space than CSV.
- **Efficient queries:** Useful when analyzing large datasets.
- **Schema support:** Stores information about column names and data types.

### **Reading a Parquet file**

Pandas supports Parquet through libraries such as `pyarrow` or `fastparquet`.

Install the required library:

```
pip install pandas pyarrow
```

Read the file:

```
import pandas as pddf = pd.read_parquet("students.parquet")print(df.head())
```

You can also read only selected columns:

```
df = pd.read_parquet(    "students.parquet",    columns=["name", "age"])
```

This avoids loading unnecessary columns.

### **Writing a Parquet file**

```
import pandas as pddata = {    "id": [1, 2, 3],    "name": ["Haresh", "Gokul", "Rithesh"],    "age": [21, 22, 21]}df = pd.DataFrame(data)df.to_parquet("students.parquet", index=False)
```

This creates a Parquet file from the DataFrame.

## **4. Difference between CSV, JSON and Parquet**

| Feature         | CSV                          | JSON                       | Parquet                       |
| --------------- | ---------------------------- | -------------------------- | ----------------------------- |
| Structure       | Rows and columns             | Key-value structure        | Columnar                      |
| Data types      | Mostly read as strings       | Supports multiple types    | Preserves schema and types    |
| Storage         | Usually larger               | Depends on structure       | Usually compact               |
| Readability     | Human-readable               | Human-readable             | Binary, not directly readable |
| Best suited for | Simple tabular data exchange | Structured and nested data | Large-scale analytics         |
| Python support  | `csv`, Pandas                | `json`, Pandas             | Pandas, PyArrow               |

## **5. Important file modes in Python**

When using `open()`, these are the common modes:

| Mode   | Meaning                               |
| ------ | ------------------------------------- |
| `"r"`  | Read an existing file                 |
| `"w"`  | Write; overwrite existing content     |
| `"a"`  | Append data to the end                |
| `"x"`  | Create a new file; error if it exists |
| `"rb"` | Read in binary mode                   |
| `"wb"` | Write in binary mode                  |

**One important concept:**

```
with open("data.txt", "r") as file:    content = file.read()
```

The `with` statement is called a context manager. It ensures that the file is closed automatically, even if an error occurs during processing.

**Remember these three points:**

- CSV: Use `csv` or `pd.read_csv()` / `df.to_csv()`.
- JSON: Use `json.load()` / `json.dump()`.
- Parquet: Use `pd.read_parquet()` / `df.to_parquet()`.

Parquet is particularly useful when working with large analytical datasets, while CSV and JSON are common for exchanging data between applications.