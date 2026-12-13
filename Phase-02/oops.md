# **Python OOP Basics – Classes, Objects, Inheritance**

OOP stands for **Object-Oriented Programming**. It is a programming approach where we organize code using classes and objects.

Instead of writing all the code as separate functions, OOP allows us to group related data and functionality together.

For example, imagine you are developing a data pipeline. You need to:

- Connect to a database.
- Extract records.
- Transform the records.
- Load the processed data.

You could write separate functions for everything. But as the project grows, managing all these functions and their data becomes difficult.

OOP helps organize this functionality into reusable classes.

We will cover:

1. Classes and Objects
2. Constructor (`__init__`)
3. `self` keyword
4. Instance and Class Variables
5. Instance, Class and Static Methods
6. Encapsulation
7. Inheritance
8. Method Overriding
9. `super()`
10. Polymorphism
11. Composition
12. How OOP is used in data pipelines

# **1. Classes and Objects**

## **What is a class?**

A class is a blueprint or template used to create objects.

It defines:

- What data an object should contain.
- What operations or functionality the object can perform.

For example, imagine an employee.

An employee has:

- Name
- Employee ID
- Salary

An employee can:

- Display details.
- Calculate salary.
- Update information.

We can define this structure using a class.

```
class Employee:    def display_details(self):        print("Employee details")
```

Here:

- `class` is the keyword used to define a class.
- `Employee` is the class name.
- `display_details()` is a method (a function defined inside a class).

## **What is an object?**

An object is an actual instance of a class.

You create an object by calling the class.

```
class Employee:    def display_details(self):        print("Employee details")emp1 = Employee()emp1.display_details()
```

Output:

```
Employee details
```

Here:

- `Employee` is the class.
- `emp1` is an object of the Employee class.
- `emp1.display_details()` calls the method using that object.

You can create multiple objects from the same class.

```
emp1 = Employee()emp2 = Employee()emp3 = Employee()
```

All three objects belong to the same class, but they are separate objects.

**Remember:** A class defines the structure and behaviour. An object is an actual instance created from that class.

# **2. Constructor (**`__init__`**)**

A constructor is a special method that Python automatically calls when an object is created.

In Python, `__init__()` is commonly called the constructor, although technically it initializes an already-created object.

Its main purpose is to initialize the object's attributes.

Example:

```
class Employee:    def __init__(self, name, age, salary):        self.name = name        self.age = age        self.salary = salaryemp1 = Employee("Haresh", 22, 45000)print(emp1.name)print(emp1.age)print(emp1.salary)
```

Output:

```
Haresh
22
45000
```

Let's understand what happens.

When you execute:

```
emp1 = Employee("Haresh", 22, 45000)
```

Python automatically calls:

```
__init__(self, name, age, salary)
```

The supplied values are assigned to the object's attributes.

```
self.name = nameself.age = ageself.salary = salary
```

Now the object contains its own employee information.

You can create another object with different information:

```
emp2 = Employee("Ravi", 24, 50000)print(emp2.name)  # Ravi
```

The same class can initialize many objects with different values.

# **3. Understanding&#x20;**`self`

`self` represents the current object on which a method is being called.

It allows each object to access and modify its own attributes.

Consider:

```
class Employee:    def __init__(self, name, salary):        self.name = name        self.salary = salary    def display(self):        print(self.name, self.salary)emp1 = Employee("Haresh", 45000)emp2 = Employee("Ravi", 50000)emp1.display()emp2.display()
```

Output:

```
Haresh 45000
Ravi 50000
```

When you execute:

```
emp1.display()
```

Python internally passes `emp1` as the first argument to the method.

Conceptually, this is equivalent to:

```
Employee.display(emp1)
```

Similarly:

```
Employee.display(emp2)
```

Here, `self` refers to `emp2`.

This is why both objects can use the same method but access different data.

**Important:** `self` is not a Python keyword. It is a naming convention, but you should follow it when writing instance methods.

# **4. Instance Variables and Class Variables**

Variables inside a class can be divided into two important categories.

## **4.1 Instance variables**

Instance variables belong to individual objects.

Each object maintains its own values.

```
class Employee:    def __init__(self, name, salary):        self.name = name        self.salary = salaryemp1 = Employee("Haresh", 45000)emp2 = Employee("Ravi", 50000)print(emp1.name)    # Hareshprint(emp2.name)    # Ravi
```

Here, `name` and `salary` are instance variables.

Changing one object's salary does not change the other object's salary.

## **4.2 Class variables**

Class variables are shared through the class and are available to its instances.

```
class Employee:    company = "Celebal Technologies"    def __init__(self, name, salary):        self.name = name        self.salary = salaryemp1 = Employee("Haresh", 45000)emp2 = Employee("Ravi", 50000)print(emp1.company)print(emp2.company)
```

Output:

```
Celebal Technologies
Celebal Technologies
```

Here:

- `company` is a class variable.
- `name` and `salary` are instance variables.

Both objects can access the same class variable.

**Difference:**

| Instance variable                  | Class variable                            |
| ---------------------------------- | ----------------------------------------- |
| Belongs to an individual object    | Belongs to the class                      |
| Each object can have its own value | Shared through the class                  |
| Usually defined using `self`       | Usually defined directly inside the class |

One important point: If you assign `emp1.company = "Another Company"`, you create or update an instance attribute that shadows the class variable for that object. It does not change the class variable for everyone.

# **5. Types of Methods in Python**

Python supports three commonly used types of methods.

## **5.1 Instance methods**

Instance methods work with individual object data.

They take `self` as their first parameter.

```
class Employee:    def __init__(self, name, salary):        self.name = name        self.salary = salary    def display(self):        print(self.name, self.salary)emp1 = Employee("Haresh", 45000)emp1.display()
```

Here, `display()` is an instance method because it accesses the object's attributes through `self`.

## **5.2 Class methods**

Class methods work with class-level data rather than individual object data.

They use the `@classmethod` decorator and take `cls` as the first parameter.

```
class Employee:    company = "Celebal"    @classmethod    def change_company(cls, new_company):        cls.company = new_companyEmployee.change_company("Google")print(Employee.company)
```

Output:

```
Google
```

Here:

- `@classmethod` identifies the method as a class method.
- `cls` refers to the class itself.
- `cls.company` accesses the class variable.

A class method can also be called using an object, but it is generally clearer to call it using the class when working with class-level data.

## **5.3 Static methods**

Static methods are functions placed inside a class because they are logically related to that class.

They do not automatically receive `self` or `cls`.

```
class Employee:    @staticmethod    def calculate_tax(salary):        return salary * 0.10tax = Employee.calculate_tax(50000)print(tax)
```

Output:

```
5000.0
```

Here, `calculate_tax()` doesn't need access to object or class variables.

**Difference:**

| Method          | First parameter    | Purpose                           |
| --------------- | ------------------ | --------------------------------- |
| Instance method | `self`             | Works with object data            |
| Class method    | `cls`              | Works with class data             |
| Static method   | None automatically | Independent utility functionality |

# **6. Encapsulation**

Encapsulation means grouping data and related methods inside a class while controlling how the data is accessed or modified.

For example, suppose an employee has a salary.

You don't want every part of your application to modify that salary without validation.

You can provide a method to control updates.

```
class Employee:    def __init__(self, salary):        self._salary = salary    def update_salary(self, new_salary):        if new_salary > 0:            self._salary = new_salary        else:            print("Invalid salary")    def get_salary(self):        return self._salaryemp = Employee(45000)emp.update_salary(50000)print(emp.get_salary())
```

Output:

```
50000
```

Here, `_salary` indicates that it is intended for internal use.

Python has naming conventions for attributes:

- `salary` – Public attribute.
- `_salary` – Protected by convention; intended for internal or subclass use.
- `__salary` – Name-mangled attribute, making direct access less straightforward.

Python does not enforce strict private access like some other languages.

**Why is encapsulation useful?**

- Prevents accidental modifications.
- Allows validation before updating data.
- Keeps implementation details organized.
- Makes large applications easier to maintain.

# **7. Inheritance**

Inheritance allows one class to reuse the attributes and methods of another class.

The class that provides functionality is called the **parent class (base class)**.

The class that inherits functionality is called the **child class (derived class)**.

Consider this example.

You have a general DataPipeline class with common functionality.

You want separate CSV and JSON pipelines.

Instead of writing the same common functionality again, you can inherit from the parent class.

```
class DataPipeline:    def extract(self):        print("Extracting data")    def transform(self):        print("Transforming data")class CSVPipeline(DataPipeline):    def load(self):        print("Loading CSV data")pipeline = CSVPipeline()pipeline.extract()pipeline.transform()pipeline.load()
```

Output:

```
Extracting data
Transforming data
Loading CSV data
```

Let's understand:

```
class CSVPipeline(DataPipeline):
```

This means `CSVPipeline` inherits from `DataPipeline`.

Therefore, the child class can access the parent's methods.

The child class does not need to rewrite `extract()` and `transform()`.

This is the main advantage of inheritance: **code reuse**.

## **7.1 Adding child-specific functionality**

A child class can have its own methods and attributes.

```
class DataPipeline:    def extract(self):        print("Extracting data")class CSVPipeline(DataPipeline):    def load_csv(self):        print("Loading CSV")class JSONPipeline(DataPipeline):    def load_json(self):        print("Loading JSON")csv = CSVPipeline()json = JSONPipeline()csv.extract()csv.load_csv()json.extract()json.load_json()
```

Both child classes reuse `extract()` from the parent, but each has its own loading functionality.

## **7.2 Types of inheritance**

Python supports different inheritance structures.

**1. Single inheritance**

One child inherits from one parent.

```
class Parent:    def show(self):        print("Parent")class Child(Parent):    pass
```

**2. Multilevel inheritance**

A class inherits from another child class.

```
class Grandparent:    def show1(self):        print("Grandparent")class Parent(Grandparent):    def show2(self):        print("Parent")class Child(Parent):    def show3(self):        print("Child")
```

The Child can access methods from both Parent and Grandparent.

**3. Multiple inheritance**

One child inherits from multiple parent classes.

```
class Database:    def connect(self):        print("Database connected")class Logger:    def log(self):        print("Logging information")class DataPipeline(Database, Logger):    passpipeline = DataPipeline()pipeline.connect()pipeline.log()
```

The child gets functionality from both parent classes.

**4. Hierarchical inheritance**

Multiple child classes inherit from the same parent.

```
class DataPipeline:    def extract(self):        print("Extracting data")class CSVPipeline(DataPipeline):    passclass JSONPipeline(DataPipeline):    pass
```

Both CSV and JSON pipelines inherit from the same parent.

# **8. Method Overriding**

Method overriding happens when a child class defines a method with the same name as a method in its parent class.

The child's implementation is used when called through the child object.

Example:

```
class DataPipeline:    def extract(self):        print("Extracting generic data")class CSVPipeline(DataPipeline):    def extract(self):        print("Extracting CSV data")pipeline = CSVPipeline()pipeline.extract()
```

Output:

```
Extracting CSV data
```

Why?

The child class has its own implementation of `extract()`.

Even though the parent also has that method, the child implementation takes precedence for the child object.

This is called method overriding.

**When is it useful?**

Suppose every pipeline has an extraction method, but the extraction process differs:

- CSV pipeline reads CSV files.
- JSON pipeline reads JSON files.
- Database pipeline executes SQL queries.

Each child can implement its own extraction logic while following the same general interface.

# **9. Understanding&#x20;**`super()`

`super()` allows a child class to access methods from its parent class.

It is commonly used when overriding a parent's constructor or method while still wanting to execute the parent's implementation.

Example:

```
class DataPipeline:    def __init__(self, pipeline_name):        self.pipeline_name = pipeline_name        print("Parent constructor executed")class CSVPipeline(DataPipeline):    def __init__(self, pipeline_name, file_path):        super().__init__(pipeline_name)        self.file_path = file_pathpipeline = CSVPipeline("Customer Pipeline", "customers.csv")print(pipeline.pipeline_name)print(pipeline.file_path)
```

Output:

```
Parent constructor executed
Customer Pipeline
customers.csv
```

Let's understand:

The child class defines its own `__init__()` method.

But it also needs the parent's initialization logic.

So it calls:

```
super().__init__(pipeline_name)
```

This executes the parent constructor.

Then the child initializes its own attribute:

```
self.file_path = file_path
```

Without `super()`, the parent constructor would not automatically execute just because the child defines its own constructor.

# **10. Polymorphism**

Polymorphism means one interface or method name can represent different behaviours depending on the object.

Consider different data pipelines.

```
class CSVPipeline:    def extract(self):        print("Reading CSV file")class JSONPipeline:    def extract(self):        print("Reading JSON file")class DatabasePipeline:    def extract(self):        print("Executing SQL query")
```

All three classes have a method named `extract()`, but each performs a different operation.

Now:

```
pipelines = [    CSVPipeline(),    JSONPipeline(),    DatabasePipeline()]for pipeline in pipelines:    pipeline.extract()
```

Output:

```
Reading CSV file
Reading JSON file
Executing SQL query
```

Notice something important:

The loop does not need to know how each pipeline extracts data.

It simply calls:

```
pipeline.extract()
```

Each object automatically executes its own implementation.

This is polymorphism.

It helps you write flexible code without repeatedly checking the type of every object.

Python also supports duck typing: an object can be used wherever the required methods and behaviour are available, even if it does not inherit from a particular parent class.

# **11. Composition**

Composition means creating a class using objects of other classes instead of relying only on inheritance.

For example, a data pipeline needs:

- An extractor.
- A transformer.
- A loader.

Instead of making the pipeline inherit from all these components, you can create separate classes and combine them.

```
class Extractor:    def extract(self):        return [10, 20, 30]class Transformer:    def transform(self, data):        return [x * 2 for x in data]class Loader:    def load(self, data):        print("Loaded data:", data)class DataPipeline:    def __init__(self):        self.extractor = Extractor()        self.transformer = Transformer()        self.loader = Loader()    def run(self):        data = self.extractor.extract()        transformed = self.transformer.transform(data)        self.loader.load(transformed)pipeline = DataPipeline()
```

Output:

```
Loaded data: [20, 40, 60]
```

Here, `DataPipeline` contains objects of `Extractor`, `Transformer`, and `Loader`.

This is composition.

**Inheritance vs Composition:**

| Inheritance                                    | Composition                                 |
| ---------------------------------------------- | ------------------------------------------- |
| Represents an is-a relationship                | Represents a has-a relationship             |
| Child gets functionality from parent           | One object contains or uses other objects   |
| Useful for shared behaviour and specialization | Useful for combining independent components |
| `CSVPipeline` is a `DataPipeline`              | `DataPipeline` has an `Extractor`           |

In practical data engineering projects, composition is often useful because extraction, transformation, and loading can be developed and changed independently.

# **12. Putting Everything Together – A Simple ETL Pipeline**

Now let's combine the important OOP concepts into one example.

We will create:

- A parent `DataPipeline` class.
- A child `CSVPipeline` class.
- Constructor initialization.
- Inheritance.
- Method overriding.
- Encapsulation.
- Separate extraction, transformation, and loading methods.

```
class DataPipeline:    def __init__(self, pipeline_name):        self.pipeline_name = pipeline_name        self._records = []    def extract(self):        raise NotImplementedError("Extract method must be implemented")    def transform(self):        self._records = [            record.upper()            for record in self._records        ]    def load(self):        print("Loading:", self._records)    def run(self):        print("Starting:", self.pipeline_name)        self.extract()        self.transform()        self.load()class CSVPipeline(DataPipeline):    def __init__(self, pipeline_name, file_path):        super().__init__(pipeline_name)        self.file_path = file_path    def extract(self):        print("Reading file:", self.file_path)        self._records = ["ravi", "haresh", "kiran"]
```

Output:

```
Starting: Customer Pipeline
Reading file: customers.csv
Loading: ['RAVI', 'HARESH', 'KIRAN']
```

Understand how everything connects:

| Concept            | Where it is used                            |
| ------------------ | ------------------------------------------- |
| Class              | `DataPipeline`, `CSVPipeline`               |
| Object             | `pipeline`                                  |
| Constructor        | `__init__()`                                |
| `self`             | Accessing object attributes                 |
| Instance variables | `pipeline_name`, `file_path`                |
| Encapsulation      | `_records`                                  |
| Inheritance        | `CSVPipeline(DataPipeline)`                 |
| `super()`          | Parent constructor initialization           |
| Method overriding  | Child's `extract()`                         |
| Polymorphism       | Child provides its own extraction behaviour |

The `NotImplementedError` in the parent makes it clear that a concrete pipeline must provide its own extraction method. This is a simple form of enforcing a common interface; Python also has formal abstract classes through the `abc` module.

In a real pipeline, you would replace the sample records with actual CSV, JSON, database, or Parquet extraction logic.

