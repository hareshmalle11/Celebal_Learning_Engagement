# **Python Data Structures – Lists, Dictionaries, Sets, Tuples and Big-O**

Data structures are ways of organizing and storing data so that we can access, modify, search, and process it efficiently.

In Python, four of the most important built-in data structures are:

1. **List** – Stores multiple values in an ordered collection.
2. **Tuple** – Stores multiple values in an ordered, immutable collection.
3. **Set** – Stores unique values without maintaining positional indexing.
4. **Dictionary** – Stores data in key-value pairs.

Along with understanding how they work, you should understand **Big-O complexity**. This helps you choose the right data structure depending on how frequently you insert, delete, search, or access data.

# **1. Lists (**`list`**)**

A list is an ordered, mutable collection that can store multiple values, including duplicate values and different data types.

**Creating a list**

```
numbers = [10, 20, 30, 40, 50]names = ["Haresh", "Ravi", "Kiran"]mixed = [10, "Python", 25.5, True]
```

Important characteristics:

- Maintains insertion order.
- Allows duplicate values.
- Supports indexing.
- Allows modification after creation.
- Can store different data types.

## **1.1 Accessing list elements**

Each element has an index starting from zero.

```
numbers = [10, 20, 30, 40, 50]print(numbers[0])   # 10print(numbers[2])   # 30print(numbers[-1])  # 50
```

Negative indexing accesses elements from the end.

**Slicing**

```
numbers = [10, 20, 30, 40, 50]print(numbers[1:4])  # [20, 30, 40]print(numbers[:3])   # [10, 20, 30]print(numbers[2:])   # [30, 40, 50]print(numbers[::-1]) # [50, 40, 30, 20, 10]
```

## **1.2 Adding elements**

Python provides three important methods.

**append()** – Adds one element at the end.

```
numbers = [10, 20, 30]numbers.append(40)print(numbers)# [10, 20, 30, 40]
```

**extend()** – Adds multiple elements from another iterable.

```
numbers = [10, 20]numbers.extend([30, 40, 50])print(numbers)# [10, 20, 30, 40, 50]
```

**insert()** – Adds an element at a specific position.

```
numbers = [10, 20, 40]numbers.insert(2, 30)print(numbers)# [10, 20, 30, 40]
```

Notice the difference:

- `append()` adds one element.
- `extend()` adds multiple elements individually.
- `insert()` adds an element at a specified index.

## **1.3 Removing elements**

**remove()** – Removes the first matching value.

```
numbers = [10, 20, 30, 20]numbers.remove(20)print(numbers)# [10, 30, 20]
```

**pop()** – Removes and returns an element.

```
numbers = [10, 20, 30, 40]value = numbers.pop()print(value)    # 40print(numbers)  # [10, 20, 30]
```

You can also specify an index:

```
numbers.pop(1)
```

**del** – Deletes an element or a range.

```
numbers = [10, 20, 30, 40]del numbers[1]print(numbers)# [10, 30, 40]
```

**clear()** – Removes everything.

```
numbers.clear()print(numbers)  # []
```

## **1.4 Searching and sorting**

```
numbers = [40, 10, 30, 20, 10]print(numbers.index(30))  # 2print(numbers.count(10))  # 2print(30 in numbers)      # True
```

Sorting:

```
numbers.sort()print(numbers)# [10, 10, 20, 30, 40]
```

Descending order:

```
numbers.sort(reverse=True)
```

Alternatively, `sorted()` returns a new sorted list without modifying the original.

```
numbers = [40, 10, 30]result = sorted(numbers)print(result)   # [10, 30, 40]print(numbers)  # [40, 10, 30]
```

## **1.5 How lists work internally**

Python lists are implemented using dynamic arrays.

Think of a list as a collection of elements stored in consecutive positions in an underlying array.

**Example:&#x20;**`numbers = [10, 20, 30, 40]`

# **10**

Index 0

# **20**

Index 1

# **30**

Index 2

# **40**

Index 3

Each element can be accessed directly using its index.

For example, when you access `numbers[2]`, Python can directly calculate where that element is stored. It doesn't need to search from the beginning.

When you add elements, Python may allocate extra capacity internally. If that capacity becomes insufficient, it allocates a larger array and moves the references to the new allocation.

This is why appending is usually fast, even though an occasional append can require resizing.

## **1.6 Big-O complexity of lists**

Big-O describes how the amount of work grows as the number of elements increases.

Let `n` represent the number of elements.

| Operation             | Time complexity | Explanation                |
| --------------------- | --------------- | -------------------------- |
| Access by index       | O(1)            | Direct access              |
| Update by index       | O(1)            | Direct modification        |
| Append                | O(1) amortized  | Usually adds at the end    |
| Insert at beginning   | O(n)            | Existing elements shift    |
| Insert in middle      | O(n)            | Elements shift             |
| Delete from beginning | O(n)            | Remaining elements shift   |
| Delete from middle    | O(n)            | Elements shift             |
| Search by value       | O(n)            | May check every element    |
| Remove by value       | O(n)            | Search and shifting        |
| Sorting               | O(n log n)      | Python's sorting algorithm |

**What does O(1) mean?**

Suppose you have:

- 10 elements.
- 1,000 elements.
- 1 million elements.

Accessing the element at index 5 takes approximately the same amount of work, regardless of the list size.

**What does O(n) mean?**

If you search for a particular value, Python may need to check every element.

For example, searching for a value that doesn't exist requires checking all `n` elements.

**When should you use lists?**

- When order matters.
- When duplicate values are allowed.
- When you frequently access elements by index.
- When you need to iterate through records.
- When you need to collect processed data.

In data engineering, lists are commonly used to hold records, filenames, column names, and intermediate processing results.

# **2. Tuples (**`tuple`**)**

A tuple is an ordered, immutable collection.

It is similar to a list, but the major difference is that you cannot modify its elements after creation.

**Creating tuples**

```
numbers = (10, 20, 30, 40)names = ("Haresh", "Ravi", "Kiran")mixed = (10, "Python", 25.5, True)
```

Important characteristics:

- Maintains insertion order.
- Allows duplicates.
- Supports indexing and slicing.
- Can contain different data types.
- Cannot be modified after creation.

## **2.1 Accessing tuple elements**

Just like lists:

```
numbers = (10, 20, 30, 40)print(numbers[0])   # 10print(numbers[-1])  # 40print(numbers[1:3]) # (20, 30)
```

## **2.2 Why are tuples immutable?**

Immutable means that once the tuple is created, you cannot add, remove, or replace its elements.

```
numbers = (10, 20, 30)numbers[0] = 100
```

This produces:

```
TypeError: 'tuple' object does not support item assignment
```

But why do we need immutability?

Suppose you have database configuration values that should not accidentally change during execution.

```
database_config = ("localhost", 5432, "postgres")
```

Using a tuple communicates that these values are intended to remain unchanged.

Remember that immutability is shallow: if a tuple contains a mutable object such as a list, that inner object can still be modified.

## **2.3 Tuple operations**

Although tuples cannot be modified, you can perform several operations.

```
numbers = (10, 20, 30, 20)print(numbers.count(20))  # 2print(numbers.index(30))  # 2print(20 in numbers)      # Trueprint(len(numbers))       # 4
```

You can combine tuples to create a new tuple:

```
a = (10, 20)b = (30, 40)c = a + bprint(c)# (10, 20, 30, 40)
```

## **2.4 Single-element tuple**

This is an important Python detail.

```
a = (10)print(type(a))  # int
```

This is not a tuple. It is an integer inside parentheses.

To create a single-element tuple, use a comma:

```
a = (10,)print(type(a))  # tuple
```

## **2.5 Tuple unpacking**

Tuple unpacking allows you to assign tuple elements to individual variables.

```
employee = ("Haresh", 22, "Data Engineer")name, age, role = employeeprint(name)print(age)print(role)
```

Output:

```
Haresh
22
Data Engineer
```

This is useful when functions return multiple values.

```
def get_employee():    return "Haresh", 22name, age = get_employee()
```

Python actually returns these two values as a tuple.

## **2.6 Big-O complexity of tuples**

Tuples have similar access and search complexity to lists.

| Operation         | Time complexity |
| ----------------- | --------------- |
| Access by index   | O(1)            |
| Search by value   | O(n)            |
| Count occurrences | O(n)            |
| Find index        | O(n)            |
| Iterate           | O(n)            |
| Create tuple      | O(n)            |
| Concatenation     | O(n + m)        |

Since tuples are immutable, operations such as append, insert, and element deletion are not supported.

**When should you use tuples?**

- When data should remain unchanged.
- When representing fixed records.
- When returning multiple values from functions.
- When using values as dictionary keys (provided all contained elements are hashable).
- When representing fixed configurations.

# **3. Sets (**`set`**)**

A set is an unordered collection of unique elements.

The most important characteristic is that duplicate values are automatically removed.

**Creating a set**

```
numbers = {10, 20, 30, 20, 10}print(numbers)
```

Output:

```
{10, 20, 30}
```

Important characteristics:

- Stores unique elements only.
- Does not support positional indexing.
- Is mutable.
- Supports very fast membership checking on average.
- Elements must be hashable.

## **3.1 Why can't sets contain duplicates?**

Sets are designed to store unique values.

Suppose you have customer IDs:

```
customer_ids = [101, 102, 103, 101, 102, 104]unique_ids = set(customer_ids)print(unique_ids)
```

Output:

```
{101, 102, 103, 104}
```

This is particularly useful when removing duplicates from data.

Remember: sets don't guarantee positional order. Do not rely on the displayed order.

## **3.2 Adding elements**

**add()** – Adds one element.

```
numbers = {10, 20, 30}numbers.add(40)print(numbers)
```

**update()** – Adds multiple elements.

```
numbers = {10, 20}numbers.update([30, 40, 50])print(numbers)
```

## **3.3 Removing elements**

**remove()**

```
numbers = {10, 20, 30}numbers.remove(20)
```

If the element doesn't exist, it raises a `KeyError`.

**discard()**

```
numbers.discard(100)
```

Does not raise an error if the element doesn't exist.

**pop()**

```
numbers.pop()
```

Removes and returns an arbitrary element.

**clear()**

```
numbers.clear()
```

Removes all elements.

## **3.4 Set operations**

Set operations are one of the most useful features of Python sets.

Consider two sets:

```
python_students = {101, 102, 103, 104}sql_students = {103, 104, 105, 106}
```

**1. Union (**`|`**)**

Returns all unique elements from both sets.

```
result = python_students | sql_studentsprint(result)
```

Output:

```
{101, 102, 103, 104, 105, 106}
```

**2. Intersection (**`&`**)**

Returns elements present in both sets.

```
result = python_students & sql_studentsprint(result)
```

Output:

```
{103, 104}
```

**3. Difference (**`-`**)**

Returns elements present in the first set but not in the second.

```
result = python_students - sql_studentsprint(result)
```

Output:

```
{101, 102}
```

**4. Symmetric difference (**`^`**)**

Returns elements present in either set, but not in both.

```
result = python_students ^ sql_studentsprint(result)
```

Output:

```
{101, 102, 105, 106}
```

**Understanding set operations**

The overlapping region represents the intersection: students enrolled in both courses.

## **3.5 Checking membership**

This is where sets are especially useful.

```
numbers = {10, 20, 30, 40, 50}print(30 in numbers)  # Trueprint(100 in numbers) # False
```

Internally, sets use hash tables to find elements efficiently.

Unlike lists, Python generally does not need to scan every element to check whether a value exists.

## **3.6 How sets work internally**

A set uses a hash table.

A hash function converts an element into a hash value that helps Python determine where to store and locate that element.

Conceptually:

```
Value → Hash function → Hash table location
```

When you execute:

```
numbers = {10, 20, 30, 40}print(30 in numbers)
```

Python uses hashing to locate the element rather than searching sequentially through the entire collection.

There can be hash collisions, where different values map to the same location. Python handles these internally.

## **3.7 Big-O complexity of sets**

| Operation           | Average time complexity                               |
| ------------------- | ----------------------------------------------------- |
| Add                 | O(1)                                                  |
| Remove              | O(1)                                                  |
| Discard             | O(1)                                                  |
| Search / membership | O(1)                                                  |
| Union               | O(n + m)                                              |
| Intersection        | O(min(n, m)) expected for typical hash-set operations |
| Difference          | O(n)                                                  |
| Iterate             | O(n)                                                  |

In unusual cases involving many hash collisions, some operations can degrade to O(n).

**When should you use sets?**

- Removing duplicate records.
- Checking whether an ID exists.
- Finding common elements between datasets.
- Comparing two collections.
- Identifying missing or additional records.

Example: Find customers present in one dataset but missing from another.

```
source_ids = {101, 102, 103, 104, 105}target_ids = {101, 102, 104}missing_ids = source_ids - target_idsprint(missing_ids)# {103, 105}
```

This is a common data quality check.

# **4. Dictionaries (**`dict`**)**

A dictionary stores data in key-value pairs.

Each key is associated with a value.

**Creating a dictionary**

```
employee = {    "name": "Haresh",    "age": 22,    "role": "Data Engineer",    "salary": 45000}
```

Here:

- `"name"` is a key.
- `"Haresh"` is its value.
- `"age"` is a key.
- `22` is its value.

Important characteristics:

- Stores key-value pairs.
- Maintains insertion order.
- Keys must be unique.
- Values can be duplicated.
- Mutable.
- Keys must be hashable.

## **4.1 Accessing dictionary values**

Use the key to access its corresponding value.

```
employee = {    "name": "Haresh",    "age": 22,    "salary": 45000}print(employee["name"])   # Hareshprint(employee["salary"]) # 45000
```

**Using get()**

```
print(employee.get("name"))       # Hareshprint(employee.get("department")) # None
```

Difference:

- `employee["department"]` raises a `KeyError` if the key doesn't exist.
- `employee.get("department")` returns `None` by default.

You can provide a custom default:

```
print(employee.get("department", "Not assigned"))
```

## **4.2 Adding and updating elements**

```
employee = {    "name": "Haresh",    "age": 22}employee["salary"] = 45000employee["age"] = 23print(employee)
```

Adding a new key creates an entry. Assigning to an existing key updates its value.

**update()**

```
employee.update({    "role": "Data Engineer",    "city": "Hyderabad"})
```

## **4.3 Removing elements**

**pop()**

Removes a specified key and returns its value.

```
employee.pop("age")
```

**popitem()**

Removes and returns the last inserted key-value pair.

```
employee.popitem()
```

**del**

```
del employee["name"]
```

**clear()**

```
employee.clear()
```

## **4.4 Dictionary methods**

These methods are especially important.

```
employee = {    "name": "Haresh",    "age": 22,    "salary": 45000}print(employee.keys())print(employee.values())print(employee.items())
```

- `keys()` – Returns dictionary keys.
- `values()` – Returns dictionary values.
- `items()` – Returns key-value pairs.

**Iterating through a dictionary**

```
for key, value in employee.items():    print(key, value)
```

Output:

```
name Haresh
age 22
salary 45000
```

## **4.5 Nested dictionaries**

A dictionary can contain other dictionaries.

```
employees = {    101: {        "name": "Ravi",        "salary": 30000    },    102: {        "name": "Haresh",        "salary": 45000    }}
```

Accessing nested values:

```
print(employees[102]["name"])# Hareshprint(employees[101]["salary"])# 30000
```

This is useful when working with JSON data and API responses.

## **4.6 How dictionaries work internally**

Like sets, dictionaries use hash tables.

When you store a key-value pair:

```
employee["name"] = "Haresh"
```

Python calculates a hash for the key `"name"` and uses it to locate an appropriate position in its internal hash table.

When you retrieve:

```
employee["name"]
```

Python uses the key's hash to find the corresponding value efficiently.

Because dictionary keys are hashed, mutable objects such as lists and dictionaries cannot be used as keys.

## **4.7 Big-O complexity of dictionaries**

| Operation             | Average time complexity |
| --------------------- | ----------------------- |
| Access by key         | O(1)                    |
| Insert key-value pair | O(1) amortized          |
| Update value          | O(1)                    |
| Delete by key         | O(1)                    |
| Search for key        | O(1)                    |
| Iterate               | O(n)                    |
| Search for a value    | O(n)                    |

Worst-case lookup can become O(n) under severe hash collisions, but average performance is O(1).

**When should you use dictionaries?**

- When data has a key-value relationship.
- When you need fast lookup using an ID.
- When storing structured records.
- When processing JSON.
- When grouping and counting records.

Example: Count the number of times each product appears.

```
products = ["Laptop", "Phone", "Laptop", "Tablet", "Phone", "Laptop"]count = {}for product in products:    count[product] = count.get(product, 0) + 1print(count)
```

Output:

```
{    "Laptop": 3,    "Phone": 2,    "Tablet": 1}
```

This counting pattern is extremely useful in data processing.

# **5. Understanding Big-O Notation**

Big-O notation describes how an algorithm's execution time or memory usage grows when the input size increases.

It does not tell you the exact number of seconds an operation takes. It describes how its work scales.

Suppose you have a dataset containing:

- 10 records.
- 1,000 records.
- 1 million records.

An operation that is efficient for 10 records might become very slow for 1 million records.

Big-O helps us understand this difference.

## **5.1 Important Big-O complexities**

These are the complexities you should remember.

| Complexity | Name         | Meaning                                                |
| ---------- | ------------ | ------------------------------------------------------ |
| O(1)       | Constant     | Same approximate work regardless of input size         |
| O(log n)   | Logarithmic  | Work grows very slowly                                 |
| O(n)       | Linear       | Work grows proportionally to input size                |
| O(n log n) | Linearithmic | Common in efficient sorting algorithms                 |
| O(n²)      | Quadratic    | Work grows approximately with the square of input size |

**How complexity grows**

Illustrative growth in number of operations as input size increases. Values are not benchmark measurements.

O(1)O(log n)O(n)O(n log n)O(n²)

070140210280124816

The chart uses illustrative values to show relative growth. It is not a runtime comparison.

### **O(1) – Constant time**

The operation takes approximately the same amount of work regardless of the collection size.

Example:

```
numbers = [10, 20, 30, 40, 50]print(numbers[2])
```

Python directly accesses the element using its index.

Whether the list has 5 or 5 million elements, accessing an element by index is O(1).

### **O(log n) – Logarithmic time**

The search space gets reduced significantly at each step.

Example: Binary search.

Imagine a sorted list containing 1,000 numbers.

Instead of checking every number:

1. Check the middle element.
2. If the target is smaller, ignore the right half.
3. If the target is larger, ignore the left half.
4. Repeat with the remaining half.

The search space keeps getting divided by two.

This takes approximately 10 steps for 1,000 elements.

Binary search requires sorted data and efficient indexed access to work this way.

### **O(n) – Linear time**

The amount of work increases proportionally with the number of elements.

Example:

```
numbers = [10, 20, 30, 40, 50]for num in numbers:    print(num)
```

If there are 5 elements, Python processes 5 elements.

If there are 1,000 elements, Python processes 1,000 elements.

Searching through a list also takes O(n) in the worst case.

### **O(n log n) – Linearithmic time**

Commonly found in efficient sorting algorithms.

For example:

```
numbers = [50, 10, 40, 20, 30]numbers.sort()
```

Python uses Timsort, which has O(n log n) worst-case time complexity.

### **O(n²) – Quadratic time**

Usually occurs when you have nested loops iterating over the same collection.

```
numbers = [1, 2, 3, 4]for i in numbers:    for j in numbers:        print(i, j)
```

For 4 elements, there are 4 × 4 = 16 iterations.

For 1,000 elements, there are 1,000 × 1,000 = 1 million iterations.

This is why unnecessary nested loops can become expensive when processing large datasets.

## **5.2 Why choosing the right data structure matters**

Consider this problem:

You have two datasets containing customer IDs. You need to identify which IDs from the first dataset are also present in the second.

**Approach 1: Using lists**

```
source = [101, 102, 103, 104, 105]target = [103, 104, 105, 106, 107]common = []for customer in source:    if customer in target:        common.append(customer)print(common)
```

Output:

```
[103, 104, 105]
```

Here:

- Outer loop executes `n` times.
- Each membership check in the target list can take O(m).

Total complexity: **O(n × m)**.

**Approach 2: Using sets**

```
source = [101, 102, 103, 104, 105]target = [103, 104, 105, 106, 107]target_set = set(target)common = []for customer in source:    if customer in target_set:        common.append(customer)print(common)
```

Now membership checking in the set takes O(1) on average.

Total complexity: **O(n + m)** on average, including the time to construct the set.

This difference becomes significant when working with millions of customer records.

# **6. Complete Comparison of All Four Data Structures**

This is the comparison you should be able to recall during interviews.

| Feature    | List                  | Tuple         | Set                 | Dictionary            |
| ---------- | --------------------- | ------------- | ------------------- | --------------------- |
| Syntax     | `[]`                  | `()`          | `{}`                | `{key: value}`        |
| Ordered    | Yes                   | Yes           | No positional order | Yes                   |
| Mutable    | Yes                   | No            | Yes                 | Yes                   |
| Duplicates | Yes                   | Yes           | No                  | Keys: No              |
| Indexing   | Yes                   | Yes           | No                  | Access by key         |
| Search     | O(n)                  | O(n)          | O(1) average        | O(1) average for keys |
| Add        | O(1) append amortized | Not supported | O(1) average        | O(1) average          |
| Delete     | O(n) generally        | Not supported | O(1) average        | O(1) average          |

## **6.1 Which one should you choose?**

| Requirement                                      | Best choice   |
| ------------------------------------------------ | ------------- |
| Store ordered records                            | List          |
| Store fixed, unchanging records                  | Tuple         |
| Remove duplicates                                | Set           |
| Quickly check whether an item exists             | Set           |
| Store employee ID and employee details           | Dictionary    |
| Count occurrences of elements                    | Dictionary    |
| Find common elements between collections         | Set           |
| Access elements by position                      | List or tuple |
| Store configuration values that shouldn't change | Tuple         |

## **6.2 Important Python interview concepts**

A few additional points are worth understanding.

**1. Mutable vs immutable**

Mutable objects can be modified after creation.

- List
- Set
- Dictionary

Immutable objects cannot have their contents modified after creation.

- Tuple
- String
- Integer
- Float
- Boolean

**2. Shallow copy vs reference**

Consider:

```
a = [10, 20, 30]b = ab.append(40)print(a)
```

Output:

```
[10, 20, 30, 40]
```

Why?

Because `b = a` does not create a separate list. Both variables refer to the same list object.

To create a shallow copy:

```
a = [10, 20, 30]b = a.copy()b.append(40)print(a)  # [10, 20, 30]print(b)  # [10, 20, 30, 40]
```

A shallow copy creates a new outer collection, but nested mutable objects are still shared.

**3. Hashable objects**

Hashable objects can be used as dictionary keys and set elements.

Examples:

```
my_dict = {    10: "Number",    "name": "Haresh",    (1, 2): "Coordinates"}
```

But this is invalid:

```
my_dict = {    [1, 2]: "Values"}
```

Because lists are mutable and unhashable.

A tuple can be used as a dictionary key only if all its elements are hashable.

