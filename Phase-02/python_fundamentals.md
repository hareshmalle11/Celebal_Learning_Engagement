# **Python Fundamentals – Complete Explanation**

These are the core Python fundamentals you should understand before moving into Data Engineering, PySpark, and writing production-level data pipelines.

We will cover five topics:

1. Data Types
2. Control Flow
3. Functions
4. Comprehensions
5. Exception Handling

I'll explain each with simple examples, practical use cases, and important points you should remember.

# **1. Data Types in Python**

A data type tells Python what kind of value a variable stores and what operations can be performed on it.

For example:

```
name = "Haresh"age = 22salary = 45000.50is_working = True
```

Here, each variable stores a different type of data.

## **1.1 Numeric data types**

Python provides three main numeric types.

**1. Integer (**`int`**)**

Stores whole numbers without decimal points.

```
age = 22employees = 150temperature = -5print(type(age))  # <class 'int'>
```

Common operations:

```
a = 10b = 3print(a + b)   # 13print(a - b)   # 7print(a * b)   # 30print(a / b)   # 3.333...print(a // b)  # 3print(a % b)   # 1print(a ** b)  # 1000
```

Understand these two particularly:

- `/` – Normal division, returns a float.
- `//` – Floor division, returns the quotient rounded down.

**2. Float (**`float`**)**

Stores decimal numbers.

```
price = 99.50percentage = 85.75distance = 12.5print(type(price))  # float
```

Used for prices, measurements, percentages, and calculations.

**3. Complex (**`complex`**)**

Stores numbers with real and imaginary parts.

```
number = 3 + 4jprint(number.real)  # 3.0print(number.imag)  # 4.0
```

Not commonly needed in normal data engineering work.

## **1.2 String (**`str`**)**

A string stores text.

```
name = "Haresh"company = 'Celebal Technologies'message = """Welcome to Python"""
```

Important string operations:

```
name = "haresh"print(name.upper())       # HARESHprint(name.lower())       # hareshprint(name.capitalize())  # Hareshprint(len(name))          # 6print(name.replace("h", "H"))
```

**String indexing**

Every character has an index starting from zero.

```
name = "Python"print(name[0])   # Pprint(name[1])   # yprint(name[-1])  # n
```

**String slicing**

Used to extract a portion of a string.

```
language = "Python"print(language[0:3])  # Pytprint(language[2:])   # thonprint(language[:4])   # Pythprint(language[::-1]) # nohtyP
```

Remember:

`string[start:end:step]`

The ending index is excluded.

**String formatting (f-strings)**

Useful when combining variables with text.

```
name = "Haresh"age = 22message = f"My name is {name} and I am {age} years old."print(message)
```

In data pipelines, strings are frequently used for filenames, column names, dates, and messages.

## **1.3 Boolean (**`bool`**)**

A Boolean stores only two values:

- `True`
- `False`

```
is_valid = Trueis_completed = Falseprint(type(is_valid))  # bool
```

Commonly used in conditions.

```
age = 22if age >= 18:    print("Eligible")else:    print("Not eligible")
```

**Important: Truthy and Falsy values**

Python treats certain values as False when used in conditions.

| Value     | Boolean result |
| --------- | -------------- |
| `0`       | False          |
| `""`      | False          |
| `[]`      | False          |
| `{}`      | False          |
| `None`    | False          |
| `1`       | True           |
| `"Hello"` | True           |
| `[1, 2]`  | True           |

Example:

```
data = []if data:    print("Data available")else:    print("No data available")
```

Output: `No data available`

This is useful when checking whether a dataset, list, or dictionary contains data.

## **1.4 None (**`NoneType`**)**

`None` represents the absence of a value.

It is different from:

- `0` – A numerical value.
- `""` – An empty string.
- – An empty list.

Example:

```
result = Noneprint(result)        # Noneprint(type(result))  # <class 'NoneType'>
```

You can check it using:

```
if result is None:    print("No result available")
```

Why is this important?

Imagine a database column containing missing values. When Python processes that data, missing values may sometimes be represented as `None`.

## **1.5 Type conversion (Type Casting)**

Type casting means converting one data type into another.

```
age = "22"age = int(age)print(age + 5)  # 27
```

Common conversions:

```
int("100")        # 100float("12.5")     # 12.5str(100)          # "100"list("Python")    # ['P', 'y', 't', 'h', 'o', 'n']tuple([1, 2, 3])  # (1, 2, 3)set([1, 2, 2])    # {1, 2}
```

Important: Not every conversion is possible.

```
number = int("Hello")
```

This produces a `ValueError` because `"Hello"` cannot be converted into an integer.

**Practical data engineering example:**

Suppose you read customer information from a CSV file.

```
age = "25"salary = "45000.50"age = int(age)salary = float(salary)print(age + 5)print(salary * 2)
```

CSV data is often read as strings or inferred types, so understanding type conversion is important.

# **2. Control Flow in Python**

Control flow determines which statements execute and how many times they execute.

Python mainly provides:

1. Conditional statements
2. Loops
3. Loop control statements

## **2.1 Conditional statements (if, elif, else)**

Used when you want to execute different code depending on a condition.

**if**

Executes code when a condition is True.

```
age = 22if age >= 18:    print("Adult")
```

**if-else**

Used when there are two possible outcomes.

```
marks = 75if marks >= 40:    print("Pass")else:    print("Fail")
```

**if-elif-else**

Used when there are multiple conditions.

```
marks = 85if marks >= 90:    print("Grade A")elif marks >= 75:    print("Grade B")elif marks >= 60:    print("Grade C")else:    print("Fail")
```

Python checks conditions from top to bottom. Once a condition is True, its block executes and the remaining branches are skipped.

**Nested if**

An if statement inside another if statement.

```
age = 22has_id = Trueif age >= 18:    if has_id:        print("Entry allowed")    else:        print("ID required")else:    print("Not eligible")
```

## **2.2 for loop**

A `for` loop is used to iterate over a sequence such as a list, tuple, string, or range.

Example:

```
numbers = [10, 20, 30, 40]for num in numbers:    print(num)
```

Output:

```
10
20
30
40
```

**Using range()**

`range()` generates a sequence of integers.

```
for i in range(5):    print(i)
```

Output:

```
0
1
2
3
4
```

Three arguments:

```
range(start, stop, step)
```

Example:

```
for i in range(2, 11, 2):    print(i)
```

Output:

```
2
4
6
8
10
```

Remember that the stop value is excluded.

**Practical example: Processing records**

```
customers = ["Ravi", "Rahul", "Kiran"]for customer in customers:    print(f"Processing customer: {customer}")
```

In data engineering, you may iterate through files, records, tables, or columns.

## **2.3 while loop**

A `while` loop executes repeatedly as long as its condition is True.

```
count = 1while count <= 5:    print(count)    count += 1
```

Output:

```
1
2
3
4
5
```

Here:

1. Initially, count is 1.
2. Python checks whether count is less than or equal to 5.
3. If True, it executes the loop.
4. `count += 1` increases the value.
5. This continues until the condition becomes False.

**Difference between for and while:**

| for loop                                  | while loop                                                |
| ----------------------------------------- | --------------------------------------------------------- |
| Iterates over a sequence                  | Runs while a condition is True                            |
| Commonly used when iterating through data | Commonly used when the number of repetitions is uncertain |
| Automatically moves to the next item      | You generally manage the condition yourself               |

Be careful with while loops. If the condition never becomes False, you get an infinite loop.

## **2.4 break, continue, and pass**

These three statements control loop execution.

**break – Stops the entire loop**

```
for i in range(1, 6):    if i == 3:        break    print(i)
```

Output:

```
1
2
```

When `i` becomes 3, the loop terminates completely.

**continue – Skips the current iteration**

```
for i in range(1, 6):    if i == 3:        continue    print(i)
```

Output:

```
1
2
4
5
```

When `i` becomes 3, Python skips that iteration and continues with the next one.

**pass – Does nothing**

Used as a placeholder when you want to write a block later.

```
for i in range(5):    if i == 3:        pass    print(i)
```

The loop still prints every number.

Remember:

- `break` → Exit the loop.
- `continue` → Skip the current iteration.
- `pass` → Do nothing; continue normal execution.

# **3. Functions in Python**

A function is a reusable block of code designed to perform a particular task.

Instead of writing the same logic repeatedly, you define it once and call it whenever required.

## **3.1 Creating and calling a function**

Use the `def` keyword to define a function.

```
def greet():    print("Welcome to Python")greet()
```

Output:

```
Welcome to Python
```

Here:

- `def` – Defines the function.
- `greet` – Function name.
- `()` – Holds parameters.
- Function body – Contains the statements.
- `greet()` – Calls the function.

## **3.2 Parameters and arguments**

Parameters are variables defined in a function declaration.

Arguments are actual values passed when calling that function.

```
def greet(name):    print(f"Hello {name}")greet("Haresh")greet("Ravi")
```

Here:

- `name` is the parameter.
- `"Haresh"` and `"Ravi"` are arguments.

**Multiple parameters:**

```
def add(a, b):    print(a + b)add(10, 20)
```

Output: `30`

## **3.3 Return statement**

`return` sends a result back to the place where the function was called.

```
def add(a, b):    return a + bresult = add(10, 20)print(result)  # 30
```

Understand the difference between `print()` and `return`.

```
def example1():    print(100)def example2():    return 100
```

- `print()` displays something on the screen.
- `return` gives a value back so it can be stored, reused, or passed to another function.

For real-world programming, returning values is extremely important.

Example:

```
def calculate_salary(basic, bonus):    total = basic + bonus    return totalsalary = calculate_salary(30000, 5000)print(salary)
```

## **3.4 Types of function arguments**

Python supports different ways to pass arguments.

**1. Positional arguments**

Values are assigned based on their position.

```
def employee(name, age):    print(name, age)employee("Haresh", 22)
```

**2. Keyword arguments**

Values are assigned using parameter names.

```
def employee(name, age):    print(name, age)employee(age=22, name="Haresh")
```

Notice that the order does not matter when using keyword arguments.

**3. Default arguments**

A parameter can have a default value.

```
def greet(name="Guest"):    print(f"Hello {name}")greet()greet("Haresh")
```

Output:

```
Hello Guest
Hello Haresh
```

**4. Variable-length arguments (**`*args`**)**

Used when you don't know how many positional arguments will be passed.

```
def add_numbers(*numbers):    total = 0    for num in numbers:        total += num    return totalprint(add_numbers(10, 20))print(add_numbers(10, 20, 30, 40))
```

Output:

```
30
100
```

Inside the function, `numbers` is a tuple.

**5. Variable-length keyword arguments (**`**kwargs`**)**

Used when you don't know how many keyword arguments will be passed.

```
def employee_details(**details):    for key, value in details.items():        print(key, value)employee_details(name="Haresh", age=22, role="Data Engineer")
```

Inside the function, `details` is a dictionary.

Remember:

| Syntax     | Collects arguments as |
| ---------- | --------------------- |
| `*args`    | Tuple                 |
| `**kwargs` | Dictionary            |

## **3.5 Scope of variables**

Scope determines where a variable can be accessed.

**Local variable**

Created inside a function. Normally accessible only inside that function.

```
def calculate():    result = 100    print(result)calculate()
```

**Global variable**

Created outside a function and accessible throughout the module.

```
company = "Celebal"def show_company():    print(company)show_company()
```

**Modifying a global variable**

Use `global` when you need to reassign a global variable inside a function.

```
count = 10def update():    global count    count = 20update()print(count)  # 20
```

Avoid using global variables unnecessarily. Passing values through parameters and returning results generally makes code easier to maintain.

## **3.6 Lambda functions**

A lambda is a small anonymous function written in a single expression.

Normal function:

```
def square(x):    return x * x
```

Lambda equivalent:

```
square = lambda x: x * xprint(square(5))  # 25
```

Another example:

```
add = lambda a, b: a + bprint(add(10, 20))  # 30
```

Lambda functions are commonly used with `sorted()`, `map()`, and `filter()`.

Example:

```
employees = [    {"name": "Ravi", "salary": 30000},    {"name": "Kiran", "salary": 50000},    {"name": "Rahul", "salary": 40000}]result = sorted(employees, key=lambda x: x["salary"])print(result)
```

This sorts employees based on salary.

## **3.7 Recursion**

Recursion means a function calls itself.

Example: Factorial.

```
def factorial(n):    if n == 1:        return 1    return n * factorial(n - 1)print(factorial(5))
```

Output: `120`

How it works:

```
factorial(5)
5 * factorial(4)
5 * 4 * factorial(3)
5 * 4 * 3 * factorial(2)
5 * 4 * 3 * 2 * factorial(1)
5 * 4 * 3 * 2 * 1 = 120
```

The condition `n == 1` is called the base case. It stops recursion.

Without a proper base case, recursion can continue until Python raises a `RecursionError`.

# **4. Comprehensions in Python**

Comprehensions provide a shorter and cleaner way to create collections from existing iterables.

They are particularly useful when processing data.

Python has four commonly discussed types:

1. List comprehension
2. Dictionary comprehension
3. Set comprehension
4. Generator expression

## **4.1 List comprehension**

Suppose you want to create a list containing squares of numbers.

Using a normal loop:

```
numbers = [1, 2, 3, 4, 5]squares = []for num in numbers:    squares.append(num * num)print(squares)
```

Output:

```
[1, 4, 9, 16, 25]
```

Using list comprehension:

```
numbers = [1, 2, 3, 4, 5]squares = [num * num for num in numbers]print(squares)
```

Same output, but shorter.

**Syntax:**

```
new_list = [expression for item in iterable]
```

Here:

- Expression – What you want to store.
- Item – Current element.
- Iterable – Existing collection.

**List comprehension with condition**

Suppose you only want even numbers.

```
numbers = [1, 2, 3, 4, 5, 6, 7, 8]even_numbers = [num for num in numbers if num % 2 == 0]print(even_numbers)
```

Output:

```
[2, 4, 6, 8]
```

**List comprehension with if-else**

```
numbers = [1, 2, 3, 4, 5]result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]print(result)
```

Output:

```
['Odd', 'Even', 'Odd', 'Even', 'Odd']
```

Notice the difference:

- `if` at the end → Filters elements.
- `if-else` before the `for` → Transforms each element.

**Practical example: Cleaning data**

```
names = [" Ravi ", " Haresh ", "", " Kiran ", " "]cleaned_names = [name.strip() for name in names if name.strip()]print(cleaned_names)
```

Output:

```
['Ravi', 'Haresh', 'Kiran']
```

This removes whitespace and empty entries.

## **4.2 Dictionary comprehension**

Creates dictionaries using a compact expression.

Example:

```
numbers = [1, 2, 3, 4, 5]squares = {num: num * num for num in numbers}print(squares)
```

Output:

```
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

Syntax:

```
new_dict = {key: value for item in iterable}
```

**With a condition:**

```
numbers = [1, 2, 3, 4, 5, 6]even_squares = {    num: num * num    for num in numbers    if num % 2 == 0}print(even_squares)
```

Output:

```
{2: 4, 4: 16, 6: 36}
```

**Practical example:**

Convert two lists into a dictionary.

```
names = ["Ravi", "Kiran", "Haresh"]ages = [23, 24, 22]employees = {name: age for name, age in zip(names, ages)}print(employees)
```

Output:

```
{'Ravi': 23, 'Kiran': 24, 'Haresh': 22}
```

## **4.3 Set comprehension**

Creates a set using comprehension syntax.

Remember that sets automatically remove duplicate values.

```
numbers = [1, 2, 2, 3, 3, 4, 5]unique_squares = {num * num for num in numbers}print(unique_squares)
```

Output:

```
{1, 4, 9, 16, 25}
```

Syntax:

```
new_set = {expression for item in iterable}
```

Useful when extracting unique values from data.

## **4.4 Generator expression**

A generator expression looks similar to list comprehension, but it produces values one at a time instead of creating the entire list immediately.

List comprehension:

```
numbers = [1, 2, 3, 4, 5]squares = [num * num for num in numbers]
```

Generator expression:

```
numbers = [1, 2, 3, 4, 5]squares = (num * num for num in numbers)print(next(squares))  # 1print(next(squares))  # 4print(next(squares))  # 9
```

The `next()` function retrieves the next generated value.

**Difference:**

| List comprehension             | Generator expression             |
| ------------------------------ | -------------------------------- |
| Uses `[]`                      | Uses `()`                        |
| Creates the complete list      | Generates values on demand       |
| Stores all results in memory   | Usually uses less memory         |
| Can access elements repeatedly | Normally consumed as you iterate |

Why is this useful in data engineering?

Imagine processing millions of records. Creating a huge intermediate list may consume substantial memory. A generator can produce records one at a time.

Example:

```
def read_numbers():    for i in range(1, 1000001):        yield inumbers = read_numbers()for num in numbers:    print(num)
```

Here, `yield` produces values one at a time rather than returning one huge list.

# **5. Exception Handling in Python**

Exception handling allows your program to handle errors without unexpectedly terminating.

For example, imagine reading a file that doesn't exist.

```
file = open("data.csv", "r")
```

If the file doesn't exist, Python raises a `FileNotFoundError`.

Without exception handling, the program stops at that error.

Python provides:

1. try
2. except
3. else
4. finally
5. raise

## **5.1 try and except**

The `try` block contains code that might generate an exception.

The `except` block handles the exception.

```
try:    number = int(input("Enter a number: "))    print(number)except ValueError:    print("Please enter a valid number")
```

If the user enters `"Hello"`, Python raises `ValueError` and executes the except block instead of terminating unexpectedly.

## **5.2 Handling multiple exceptions**

Different operations can generate different exceptions.

```
try:    a = int(input("Enter first number: "))    b = int(input("Enter second number: "))    result = a / b    print(result)except ValueError:    print("Please enter numbers only")except ZeroDivisionError:    print("Cannot divide by zero")
```

Here:

- `ValueError` – Input cannot be converted into an integer.
- `ZeroDivisionError` – Division by zero.

You can also catch multiple exception types together:

```
try:    result = 10 / 0except (ZeroDivisionError, TypeError):    print("Calculation error")
```

## **5.3 else block**

The `else` block executes only when no exception occurs in the try block.

```
try:    number = int("100")except ValueError:    print("Invalid number")else:    print("Conversion successful")    print(number)
```

Output:

```
Conversion successful
100
```

## **5.4 finally block**

The `finally` block executes whether an exception occurs or not, subject to normal program termination.

It is commonly used for cleanup operations.

```
try:    file = open("data.txt", "r")    content = file.read()except FileNotFoundError:    print("File not found")finally:    print("Operation completed")
```

The `finally` block is useful for releasing resources, closing connections, and cleanup operations.

## **5.5 raise statement**

`raise` allows you to generate an exception manually when a particular condition is invalid.

```
age = 15if age < 18:    raise ValueError("Age must be at least 18")print("Eligible")
```

Output:

```
ValueError: Age must be at least 18
```

Why use it?

Suppose a data pipeline expects a column named `customer_id`. If that column is missing, continuing the pipeline may produce incorrect results.

You can explicitly raise an exception.

```
data = {"name": "Haresh", "age": 22}if "customer_id" not in data:    raise ValueError("customer_id column is missing")
```

## **5.6 Custom exceptions**

You can create your own exception classes for application-specific errors.

```
class InvalidSalaryError(Exception):    passdef validate_salary(salary):    if salary < 0:        raise InvalidSalaryError("Salary cannot be negative")    return salarytry:    validate_salary(-5000)except InvalidSalaryError as e:    print(e)
```

Output:

```
Salary cannot be negative
```

This becomes useful when building larger applications and data pipelines where different errors need different handling.

## **5.7 Exception handling in a data pipeline**

Let's combine the concepts.

Imagine you are processing customer records.

```
def process_customer(customer):    try:        customer_id = int(customer["customer_id"])        age = int(customer["age"])        if age < 0:            raise ValueError("Age cannot be negative")        return {            "customer_id": customer_id,            "age": age        }    except KeyError as e:        print(f"Missing field: {e}")    except ValueError as e:        print(f"Invalid customer data: {e}")    return Nonecustomer = {    "customer_id": "101",    "age": "25"}result = process_customer(customer)print(result)
```

Output:

```
{'customer_id': 101, 'age': 25}
```

This demonstrates how Python handles invalid or incomplete data before processing it further.

**Important best practice:** Catch specific exceptions instead of using a general `except:` everywhere. Otherwise, you may hide programming errors that should be fixed.

# **6. How these fundamentals connect to Data Engineering**

These are not just Python concepts for interviews. You will use them regularly when developing data pipelines.

| Python concept      | Practical data engineering usage                               |
| ------------------- | -------------------------------------------------------------- |
| Data types          | Handling strings, numbers, dates, missing values               |
| Type casting        | Converting CSV/database values into correct types              |
| if-else             | Validating records and applying business rules                 |
| for loops           | Processing files, rows, and columns                            |
| while loops         | Repeated processing and retry logic                            |
| Functions           | Creating reusable ETL transformations                          |
| `*args`, `**kwargs` | Flexible reusable functions                                    |
| Comprehensions      | Cleaning and transforming collections                          |
| Generators          | Processing data lazily                                         |
| Exception handling  | Handling missing files, invalid records, and failed operations |

For example, a simple ETL pipeline might look like this:

```
def extract_data():    return [        {"id": "101", "salary": "30000"},        {"id": "102", "salary": "40000"},        {"id": "103", "salary": "-5000"}    ]def transform_data(records):    valid_records = []    for record in records:        try:            employee_id = int(record["id"])            salary = float(record["salary"])            if salary < 0:                continue            valid_records.append({                "id": employee_id,                "salary": salary            })        except (ValueError, KeyError):            continue    return valid_recordsdef load_data(records):    print("Loading records:", records)
```

Output:

```
Loading records: [
    {'id': 101, 'salary': 30000.0},
    {'id': 102, 'salary': 40000.0}
]
```

This is a small example of how fundamentals work together in an ETL pipeline.

Try these yourself. They cover the important concepts from this explanation.

**Python fundamentals quiz**

0/10 answered

**1. What is the difference between int and float?**

int stores whole numbers; float stores decimal numbers

Both store only whole numbers

float stores text

**2. What does range(1, 5) generate?**

1, 2, 3, 4, 5

1, 2, 3, 4

0, 1, 2, 3, 4

**3. What is the main difference between print() and return?**

They are identical

print returns a value

print displays output; return sends a value back

**4. What does \*args collect inside a function?**

A list

A tuple

A dictionary

**5. Which comprehension creates a dictionary?**

[x for x in data]

{x for x in data}

{key: value for item in data}

**6. What does continue do in a loop?**

Stops the complete loop

Skips the current iteration

Does nothing

**7. Which block executes when no exception occurs?**

else

finally only

raise

**8. What is the main advantage of a generator?**

It always creates a list

It generates values on demand

It automatically removes duplicates

**9. What does None represent?**

Zero

An empty string

Absence of a value

**10. Why should you catch specific exceptions?**

To hide all errors

To handle expected errors without hiding unrelated bugs

To make loops faster

Submit answers

**My recommendation:** Understand these five areas properly before moving to Python data structures and OOP. Pay particular attention to functions, comprehensions, generators, and exception handling because you will use them frequently when writing PySpark and Python ETL pipelines.