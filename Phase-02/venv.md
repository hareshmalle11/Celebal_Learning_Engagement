# **Virtual Environments & Python Packaging**

When working on multiple Python projects, each project may require different libraries and even different versions of the same library.

For example:

- Project A requires Pandas 2.0.
- Project B requires Pandas 3.0.
- Project C requires a particular version of NumPy.

Installing everything globally can create version conflicts. **Virtual environments solve this problem.**

## **1. What is a Virtual Environment?**

A virtual environment is an isolated Python environment created for a particular project.

It maintains its own:

- Python packages.
- Installed package versions.
- Package dependencies.

For example:

```
Project_A/
    venv/
    main.py

Project_B/
    venv/
    main.py
```

Both projects have separate environments. Installing a package in Project A does not automatically install it in Project B.

## **2. Creating a Virtual Environment using&#x20;**`venv`

Python provides a built-in module called `venv` to create virtual environments.

**Step 1: Create a project folder**

```
mkdir my_project
cd my_project
```

**Step 2: Create a virtual environment**

```
python -m venv venv
```

Explanation:

- `python` runs Python.
- `-m venv` runs the built-in virtual environment module.
- The last `venv` is the environment folder name.

This creates a folder containing an isolated environment.

**Step 3: Activate the environment**

For Windows PowerShell:

```
.\venv\Scripts\Activate.ps1
```

For Windows CMD:

```
venv\Scripts\activate.bat
```

For Linux/macOS:

```
source venv/bin/activate
```

After activation, you will usually see:

```
(venv) C:\Users\Haresh\my_project>
```

The `(venv)` indicates that the virtual environment is active.

**Step 4: Deactivate the environment**

```
deactivate
```

This exits the virtual environment and returns you to your normal Python environment.

## **3. What is pip?**

`pip` is Python's package installer.

Python has built-in modules, but many useful libraries are developed separately.

Examples:

- Pandas – data manipulation.
- NumPy – numerical operations.
- PySpark – distributed data processing.
- Requests – HTTP requests.
- Matplotlib – visualization.

You use pip to install and manage these packages.

### **Common pip commands**

**Install a package:**

```
pip install pandas
```

**Install a specific version:**

```
pip install pandas==2.2.3
```

**Upgrade a package:**

```
pip install --upgrade pandas
```

**Uninstall a package:**

```
pip uninstall pandas
```

**Check installed packages:**

```
pip list
```

**Get information about a package:**

```
pip show pandas
```

**Check pip version:**

```
pip --version
```

A useful alternative is:

```
python -m pip install pandas
```

This runs pip through the selected Python interpreter, helping avoid installing packages into the wrong Python environment.

## **4. What is requirements.txt?**

`requirements.txt` is a text file that contains the Python packages and their versions required by a project.

Imagine your project uses:

- Pandas
- NumPy
- PySpark
- Requests

Instead of asking someone to install each package individually, you maintain a single file.

Example: `requirements.txt`

```
pandas==2.2.3
numpy==2.1.3
pyspark==3.5.4
requests==2.32.3
```

### **Generating requirements.txt**

If you have already installed all the required packages in your virtual environment, run:

```
pip freeze > requirements.txt
```

This saves the installed packages and their versions into `requirements.txt`.

For example:

```
numpy==2.1.3
pandas==2.2.3
requests==2.32.3
```

`pip freeze` displays installed packages in a format suitable for recreating the environment.

### **Installing packages from requirements.txt**

Suppose another developer downloads your project from GitHub.

They can create their own virtual environment and install all the dependencies with one command:

```
pip install -r requirements.txt
```

Here:

- `-r` means read requirements from a file.
- pip reads each package and installs its specified version.

This makes it easier for different developers to use the same project dependencies.

## **5. Complete workflow**

Let's combine everything into one practical workflow.

```
# 1. Create project folder
mkdir data_project
cd data_project

# 2. Create virtual environment
python -m venv venv

# 3. Activate environment (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# 4. Install required packages
python -m pip install pandas numpy

# 5. Save dependencies
pip freeze > requirements.txt

# 6. Check installed packages
pip list

# 7. Deactivate environment
deactivate
```

Your project structure will look like this:

```
data_project/
│
├── venv/
│
├── main.py
│
└── requirements.txt
```

Usually, you should **not upload the&#x20;**`venv`**&#x20;folder to GitHub** because it contains many environment-specific files and can be recreated using `requirements.txt`.

Instead, add this to `.gitignore`:

```
venv/
__pycache__/
```

## **6. Important interview questions**

**1. Why do we use virtual environments?**

To isolate project dependencies and prevent package version conflicts between projects.

**2. What is the difference between venv and pip?**

- `venv` creates an isolated Python environment.
- `pip` installs and manages packages inside that environment.

**3. What is requirements.txt?**

A file containing project dependencies, often with specific versions, so the environment can be recreated.

**4. What does&#x20;**`pip freeze`**&#x20;do?**

Lists installed packages and their versions in a requirements-file-compatible format.

**5. Why should we not upload venv to GitHub?**

It contains environment-specific files, can be large, and can be recreated using the dependency list.

**6. What happens if you install a package without activating your virtual environment?**

It may get installed into a different Python environment, depending on which interpreter and pip command are being used.

**Remember the difference:**

| Tool               | Purpose                                |
| ------------------ | -------------------------------------- |
| `venv`             | Creates an isolated environment        |
| `pip`              | Installs and manages packages          |
| `requirements.txt` | Records project dependencies           |
| `pip freeze`       | Generates a list of installed packages |
| `pip install -r`   | Installs packages listed in a file     |