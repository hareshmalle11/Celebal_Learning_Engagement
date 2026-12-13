# **NumPy: Arrays, Array Operations, Vectorization and Numerical Computing**

## **1. Introduction to NumPy**

NumPy (Numerical Python) is an open-source Python library used for numerical computing, scientific calculations, and working with large collections of numerical data.

It provides a powerful multidimensional array object called `ndarray`, which allows mathematical operations to be performed efficiently on large datasets.

NumPy is widely used in:

- Data analysis and data science.
- Machine learning and deep learning.
- Scientific and statistical computing.
- Image processing.
- Linear algebra and matrix operations.
- Mathematical and numerical simulations.

### **Why is NumPy important?**

Python provides lists to store collections of values, but performing mathematical operations on large lists can be slow and requires additional code.

NumPy solves this problem by providing optimized arrays and mathematical functions.

**Example using a Python list:**

```
numbers = [10, 20, 30, 40]result = []for x in numbers:    result.append(x * 2)print(result)
```

Output:

```
[20, 40, 60, 80]
```

**Using NumPy:**

```
import numpy as npnumbers = np.array([10, 20, 30, 40])result = numbers * 2print(result)
```

Output:

```
[20 40 60 80]
```

NumPy performs the operation on the entire array without requiring an explicit loop.

### **Advantages of NumPy**

1. Faster numerical operations compared with ordinary Python lists for many numerical workloads.
2. Supports multidimensional arrays.
3. Provides mathematical and statistical functions.
4. Supports broadcasting and vectorized operations.
5. Requires less memory for many homogeneous numerical datasets.
6. Provides built-in linear algebra operations.
7. Integrates with Pandas, Matplotlib, Scikit-learn, TensorFlow, and other libraries.

## **2. Installing and Importing NumPy**

NumPy can be installed using pip.

```
pip install numpy
```

Importing NumPy:

```
import numpy as np
```

The alias `np` is the standard convention used when working with NumPy.

## **3. NumPy Arrays (ndarray)**

The most important feature of NumPy is its multidimensional array, called `ndarray`.

An ndarray stores elements in a structured format and supports efficient numerical operations.

Unlike Python lists, NumPy arrays generally store elements of a common data type.

### **Creating a NumPy Array**

**A. One-dimensional array**

A one-dimensional array contains elements arranged in a single sequence.

```
import numpy as nparr = np.array([10, 20, 30, 40, 50])print(arr)
```

Output:

```
[10 20 30 40 50]
```

**B. Two-dimensional array**

A two-dimensional array contains rows and columns, similar to a matrix or table.

```
arr = np.array([    [10, 20, 30],    [40, 50, 60]])print(arr)
```

Output:

```
[[10 20 30]
 [40 50 60]]
```

**C. Three-dimensional array**

A three-dimensional array contains multiple two-dimensional arrays.

```
arr = np.array([    [[1, 2], [3, 4]],    [[5, 6], [7, 8]]])print(arr)
```

This array contains two matrices, each having two rows and two columns.

### **Important Array Attributes**

NumPy provides attributes to understand the structure of an array.

```
arr = np.array([    [10, 20, 30],    [40, 50, 60]])print(arr.ndim)print(arr.shape)print(arr.size)print(arr.dtype)print(arr.itemsize)
```

Output:

```
2
(2, 3)
6
int64
8
```

| Attribute  | Description                                          |
| ---------- | ---------------------------------------------------- |
| `ndim`     | Returns the number of dimensions                     |
| `shape`    | Returns the size of each dimension                   |
| `size`     | Returns the total number of elements                 |
| `dtype`    | Returns the data type of elements                    |
| `itemsize` | Returns the memory occupied by each element in bytes |

For example, `(2, 3)` means the array has 2 rows and 3 columns.

## **4. Different Ways to Create NumPy Arrays**

NumPy provides several functions to create arrays without manually entering every element.

### **A. zeros()**

Creates an array filled with zeros.

```
arr = np.zeros((2, 3))print(arr)
```

Output:

```
[[0. 0. 0.]
 [0. 0. 0.]]
```

### **B. ones()**

Creates an array filled with ones.

```
arr = np.ones((2, 3))print(arr)
```

### **C. arange()**

Creates an array containing values within a specified range.

```
arr = np.arange(1, 10, 2)print(arr)
```

Output:

```
[1 3 5 7 9]
```

Syntax:

```
np.arange(start, stop, step)
```

The stop value is excluded.

### **D. linspace()**

Creates evenly spaced numbers between a specified starting and ending value.

```
arr = np.linspace(0, 10, 5)print(arr)
```

Output:

```
[ 0.   2.5  5.   7.5 10. ]
```

Unlike `arange()`, `linspace()` specifies the number of values to generate.

### **E. eye()**

Creates an identity matrix with ones on the diagonal and zeros elsewhere.

```
arr = np.eye(3)print(arr)
```

Output:

```
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

### **F. full()**

Creates an array filled with a specified value.

```
arr = np.full((2, 3), 7)print(arr)
```

Output:

```
[[7 7 7]
 [7 7 7]]
```

### **G. random()**

Generates arrays containing random values.

```
arr = np.random.rand(2, 3)print(arr)
```

Generates random floating-point values between 0 and 1.

```
arr = np.random.randint(1, 100, size=(2, 3))print(arr)
```

Generates random integers between 1 and 99.

# **5. Two-Dimensional Array Operations**

Two-dimensional arrays are particularly important in NumPy because they represent matrices and tabular numerical data.

They are widely used in machine learning, image processing, and mathematical computations.

Consider the following arrays:

```
import numpy as npA = np.array([    [10, 20, 30],    [40, 50, 60]])B = np.array([    [1, 2, 3],    [4, 5, 6]])
```

Both arrays have 2 rows and 3 columns.

## **A. Accessing Elements**

Elements can be accessed using row and column indexes.

```
print(A[0, 0])print(A[0, 1])print(A[1, 2])
```

Output:

```
10
20
60
```

NumPy uses zero-based indexing.

For a two-dimensional array:

```
array[row_index, column_index]
```

## **B. Accessing Rows and Columns**

**Accessing a row:**

```
print(A[0])
```

Output:

```
[10 20 30]
```

**Accessing a column:**

```
print(A[:, 1])
```

Output:

```
[20 50]
```

The colon `:` selects all rows, while `1` selects the second column.

**Accessing a portion of an array:**

```
print(A[0:2, 1:3])
```

Output:

```
[[20 30]
 [50 60]]
```

## **C. Arithmetic Operations on Two-Dimensional Arrays**

NumPy performs arithmetic operations element by element when the array shapes are compatible.

**1. Addition**

```
print(A + B)
```

Output:

```
[[11 22 33]
 [44 55 66]]
```

**2. Subtraction**

```
print(A - B)
```

Output:

```
[[ 9 18 27]
 [36 45 54]]
```

**3. Multiplication**

```
print(A * B)
```

Output:

```
[[ 10  40  90]
 [160 250 360]]
```

This is element-wise multiplication, not matrix multiplication.

**4. Division**

```
print(A / B)
```

Output:

```
[[10. 10. 10.]
 [10. 10. 10.]]
```

**5. Scalar operations**

A scalar is a single numerical value.

```
print(A + 5)print(A * 2)
```

The scalar operation is applied to every element of the array.

## **D. Matrix Multiplication**

Matrix multiplication is different from element-wise multiplication.

It follows the mathematical rule of multiplying rows of the first matrix with columns of the second matrix.

NumPy provides the `@` operator and `np.dot()` function for matrix multiplication.

Consider:

```
A = np.array([    [1, 2],    [3, 4]])B = np.array([    [5, 6],    [7, 8]])result = A @ Bprint(result)
```

Output:

```
[[19 22]
 [43 50]]
```

Calculation:

\\[ A \times B = \begin{bmatrix} 1&2\\\ 3&4 \end{bmatrix} \begin{bmatrix} 5&6\\\ 7&8 \end{bmatrix} \\]

First element:

\\[ (1 \times 5)+(2 \times 7)=19 \\]

Second element:

\\[ (1 \times 6)+(2 \times 8)=22 \\]

The same calculation is performed for the remaining elements.

**Important:** For matrix multiplication, the number of columns in the first matrix must equal the number of rows in the second matrix.

For example:

\\[ (2 \times 3) @ (3 \times 2) = (2 \times 2) \\]

## **E. Transpose of a Matrix**

Transpose converts rows into columns and columns into rows.

```
A = np.array([    [10, 20, 30],    [40, 50, 60]])print(A.T)
```

Output:

```
[[10 40]
 [20 50]
 [30 60]]
```

Transpose is commonly used in matrix calculations and machine learning algorithms.

## **F. Reshaping Arrays**

The `reshape()` function changes the dimensions of an array without changing its elements.

```
arr = np.array([1, 2, 3, 4, 5, 6])result = arr.reshape(2, 3)print(result)
```

Output:

```
[[1 2 3]
 [4 5 6]]
```

The total number of elements must remain the same.

For example, an array containing 6 elements can be reshaped into:

- 2 × 3
- 3 × 2
- 1 × 6
- 6 × 1

## **G. Flattening Arrays**

Flattening converts a multidimensional array into a one-dimensional array.

```
A = np.array([    [1, 2, 3],    [4, 5, 6]])print(A.flatten())
```

Output:

```
[1 2 3 4 5 6]
```

The `flatten()` method returns a copy of the data.

The `ravel()` method also converts an array into one dimension but generally returns a view when possible.

## **H. Joining Arrays**

NumPy provides functions to combine arrays.

**Horizontal stacking:**

```
A = np.array([[1, 2], [3, 4]])B = np.array([[5, 6], [7, 8]])print(np.hstack((A, B)))
```

Output:

```
[[1 2 5 6]
 [3 4 7 8]]
```

**Vertical stacking:**

```
print(np.vstack((A, B)))
```

Output:

```
[[1 2]
 [3 4]
 [5 6]
 [7 8]]
```

## **I. Splitting Arrays**

The `split()` function divides an array into multiple smaller arrays.

```
arr = np.array([10, 20, 30, 40, 50, 60])result = np.split(arr, 3)print(result)
```

Output:

```
[array([10, 20]), array([30, 40]), array([50, 60])]
```

The array must be divisible into the requested number of equal sections when using `np.split()`.

# **6. Broadcasting in NumPy**

Broadcasting is a mechanism that allows NumPy to perform arithmetic operations on arrays with different shapes without explicitly copying or manually expanding their data.

It makes array calculations easier and more efficient.

### **Example 1: Adding a Scalar to an Array**

```
A = np.array([10, 20, 30])result = A + 5print(result)
```

Output:

```
[15 25 35]
```

Here, the scalar 5 is effectively applied to every element.

### **Example 2: Adding a One-Dimensional Array to a Two-Dimensional Array**

```
A = np.array([    [10, 20, 30],    [40, 50, 60]])B = np.array([1, 2, 3])result = A + Bprint(result)
```

Output:

```
[[11 22 33]
 [41 52 63]]
```

The one-dimensional array is broadcast across each row of the two-dimensional array.

### **Broadcasting Rules**

NumPy compares array dimensions from right to left.

Two dimensions are compatible when:

1. They are equal.
2. One of them is 1.
3. If one array has fewer dimensions, the missing leading dimensions are treated as 1.

For example:

| Array A Shape | Array B Shape | Result       |
| ------------- | ------------- | ------------ |
| (2, 3)        | (2, 3)        | (2, 3)       |
| (2, 3)        | (3,)          | (2, 3)       |
| (2, 3)        | (1, 3)        | (2, 3)       |
| (2, 3)        | (2, 1)        | (2, 3)       |
| (2, 3)        | (2,)          | Incompatible |

Broadcasting fails when the dimensions are incompatible.

### **Practical Applications of Broadcasting**

- Adding bias values in neural networks.
- Normalizing numerical datasets.
- Scaling image pixel values.
- Performing mathematical calculations on matrices.
- Comparing arrays of different shapes.

# **7. Vectorization in NumPy**

Vectorization is the process of performing operations on entire arrays rather than writing explicit Python loops to process individual elements.

It is one of the most important features of NumPy because it makes numerical programs shorter, cleaner, and often significantly faster.

### **A. Without Vectorization**

Suppose we want to multiply every element of an array by 2.

```
numbers = [10, 20, 30, 40, 50]result = []for x in numbers:    result.append(x * 2)print(result)
```

Output:

```
[20, 40, 60, 80, 100]
```

Here, a Python loop processes every element individually.

### **B. With Vectorization**

The same operation can be performed using NumPy:

```
import numpy as npnumbers = np.array([10, 20, 30, 40, 50])result = numbers * 2print(result)
```

Output:

```
[ 20  40  60  80 100]
```

The operation is applied to the entire array without explicitly writing a loop.

### **C. Vectorized Addition**

```
A = np.array([10, 20, 30])B = np.array([1, 2, 3])result = A + Bprint(result)
```

Output:

```
[11 22 33]
```

### **D. Vectorized Mathematical Operations**

NumPy provides built-in functions that operate on entire arrays.

```
arr = np.array([1, 4, 9, 16])print(np.sqrt(arr))print(np.square(arr))print(np.exp(arr))
```

Other useful functions include:

```
np.log(arr)np.sin(arr)np.cos(arr)np.abs(arr)np.round(arr)
```

### **E. Vectorization in Machine Learning**

Vectorization is especially useful in machine learning because algorithms frequently perform mathematical calculations on large datasets.

For example, consider a simple linear model:

\\[ y = wx + b \\]

Where:

- \\(x\\) represents input data.
- \\(w\\) represents the model weight.
- \\(b\\) represents the bias.
- \\(y\\) represents the predicted output.

Using NumPy:

```
import numpy as npx = np.array([1, 2, 3, 4, 5])w = 2b = 3y = w * x + bprint(y)
```

Output:

```
[ 5  7  9 11 13]
```

The model calculates predictions for all five inputs simultaneously.

### **F. Vectorized Dot Product**

The dot product is widely used in machine learning and neural networks.

```
A = np.array([1, 2, 3])B = np.array([4, 5, 6])result = np.dot(A, B)print(result)
```

Output:

```
32
```

Calculation:

\\[ (1 \times 4)+(2 \times 5)+(3 \times 6)=32 \\]

### **Advantages of Vectorization**

1. Reduces the need for explicit Python loops.
2. Often improves execution speed.
3. Makes code shorter and easier to understand.
4. Uses optimized numerical operations.
5. Helps process large datasets efficiently.
6. Supports machine learning and deep learning computations.

**Important distinction:** Vectorization and broadcasting are related but different. Vectorization performs operations over arrays efficiently, while broadcasting allows compatible arrays of different shapes to participate in those operations.

# **8. Indexing, Slicing and Filtering**

NumPy provides indexing and slicing techniques to access specific elements or portions of an array.

### **A. Indexing**

```
arr = np.array([10, 20, 30, 40, 50])print(arr[0])print(arr[2])print(arr[-1])
```

Output:

```
10
30
50
```

### **B. Slicing**

Slicing extracts a portion of an array.

```
print(arr[1:4])
```

Output:

```
[20 30 40]
```

Syntax:

```
array[start:stop:step]
```

The stop index is excluded.

### **C. Boolean Indexing**

Boolean indexing selects elements based on a condition.

```
arr = np.array([10, 20, 30, 40, 50])result = arr[arr > 25]print(result)
```

Output:

```
[30 40 50]
```

### **D. Multiple Conditions**

```
result = arr[(arr > 20) & (arr < 50)]print(result)
```

Output:

```
[30 40]
```

NumPy uses:

- `&` for AND.
- `|` for OR.
- `~` for NOT.

Conditions should be enclosed in parentheses.

### **E. where() Function**

The `np.where()` function returns elements based on a condition.

```
arr = np.array([10, 20, 30, 40])result = np.where(arr > 20, "Pass", "Fail")print(result)
```

Output:

```
['Fail' 'Fail' 'Pass' 'Pass']
```

# **9. Mathematical and Statistical Functions**

NumPy provides built-in functions for mathematical and statistical calculations.

Consider:

```
arr = np.array([10, 20, 30, 40, 50])
```

### **Common Mathematical Functions**

| Function          | Purpose                       |
| ----------------- | ----------------------------- |
| `np.sum()`        | Calculates the sum            |
| `np.mean()`       | Calculates the mean           |
| `np.median()`     | Calculates the median         |
| `np.min()`        | Finds the minimum             |
| `np.max()`        | Finds the maximum             |
| `np.std()`        | Calculates standard deviation |
| `np.var()`        | Calculates variance           |
| `np.sqrt()`       | Calculates square root        |
| `np.abs()`        | Calculates absolute values    |
| `np.percentile()` | Calculates a percentile       |

Examples:

```
print(np.sum(arr))print(np.mean(arr))print(np.median(arr))print(np.min(arr))print(np.max(arr))print(np.std(arr))
```

### **Axis Parameter**

The `axis` parameter specifies the direction in which an operation should be performed.

Consider:

```
A = np.array([    [10, 20, 30],    [40, 50, 60]])
```

**Sum of all elements:**

```
print(np.sum(A))
```

Output:

```
210
```

**Sum of each column:**

```
print(np.sum(A, axis=0))
```

Output:

```
[50 70 90]
```

**Sum of each row:**

```
print(np.sum(A, axis=1))
```

Output:

```
[ 60 150]
```

For a two-dimensional array:

- `axis=0` performs operations down the rows, producing column-wise results.
- `axis=1` performs operations across the columns, producing row-wise results.

# **10. Sorting and Searching Arrays**

NumPy provides functions for sorting and searching numerical data.

### **A. Sorting**

```
arr = np.array([50, 10, 40, 20, 30])print(np.sort(arr))
```

Output:

```
[10 20 30 40 50]
```

### **B. Finding the Index of Minimum and Maximum Values**

```
print(np.argmin(arr))print(np.argmax(arr))
```

`argmin()` returns the index of the smallest value, while `argmax()` returns the index of the largest value.

### **C. Finding Elements Using where()**

```
arr = np.array([10, 20, 30, 40, 50])print(np.where(arr > 25))
```

Returns the indexes of elements satisfying the condition.

### **D. Unique Values**

```
arr = np.array([10, 20, 10, 30, 20, 40])print(np.unique(arr))
```

Output:

```
[10 20 30 40]
```

# **11. Copying and Views in NumPy**

NumPy supports two ways of working with array data: copies and views.

### **A. Copy**

A copy creates a separate array with its own data.

Changes to the copied array do not affect the original array.

```
A = np.array([10, 20, 30])B = A.copy()B[0] = 100print(A)print(B)
```

Output:

```
[10 20 30]
[100  20  30]
```

### **B. View**

A view provides a different way to access the same underlying data.

Changes made through the view can affect the original array.

```
A = np.array([10, 20, 30])B = A.view()B[0] = 100print(A)print(B)
```

Output:

```
[100  20  30]
[100  20  30]
```

### **Difference Between Copy and View**

| Copy                           | View                                              |
| ------------------------------ | ------------------------------------------------- |
| Creates separate data          | Shares underlying data when possible              |
| Changes do not affect original | Changes can affect original                       |
| Requires additional memory     | Usually requires less additional memory           |
| Created using `copy()`         | Created using `view()` or some slicing operations |

# **12. Linear Algebra Using NumPy**

Linear algebra is an important part of machine learning, neural networks, and scientific computing.

NumPy provides the `numpy.linalg` module for matrix and vector operations.

### **A. Matrix Multiplication**

```
A = np.array([[1, 2], [3, 4]])B = np.array([[5, 6], [7, 8]])print(np.matmul(A, B))
```

### **B. Determinant**

The determinant is a numerical value calculated from a square matrix.

```
A = np.array([[1, 2], [3, 4]])print(np.linalg.det(A))
```

### **C. Inverse of a Matrix**

The inverse of a matrix is a matrix that produces the identity matrix when multiplied by the original matrix.

```
A = np.array([[1, 2], [3, 4]])print(np.linalg.inv(A))
```

A matrix must be square and non-singular to have an inverse.

### **D. Eigenvalues and Eigenvectors**

Eigenvalues and eigenvectors are important in dimensionality reduction and Principal Component Analysis (PCA).

```
A = np.array([[2, 0], [0, 3]])values, vectors = np.linalg.eig(A)print(values)print(vectors)
```

### **E. Solving Linear Equations**

NumPy can solve systems of linear equations.

For example:

\\[ 2x+y=5 \\]

\\[ x+3y=6 \\]

```
A = np.array([    [2, 1],    [1, 3]])B = np.array([5, 6])result = np.linalg.solve(A, B)print(result)
```

The result contains the values of \\(x\\) and \\(y\\).

# **13. NumPy in Machine Learning**

NumPy provides the mathematical foundation for many machine learning algorithms.

### **A. Data Normalization**

Normalization scales numerical values into a specified range.

For example, Min-Max normalization scales values between 0 and 1.

\\[ X\_{scaled}=\frac{X-X\_{min}}{X\_{max}-X\_{min}} \\]

```
X = np.array([10, 20, 30, 40, 50])X_scaled = (X - X.min()) / (X.max() - X.min())print(X_scaled)
```

Output:

```
[0.   0.25 0.5  0.75 1.  ]
```

### **B. Standardization**

Standardization transforms data so that it has approximately zero mean and unit standard deviation.

\\[ Z=\frac{X-\mu}{\sigma} \\]

Where:

- \\(X\\) is the original value.
- \\(\mu\\) is the mean.
- \\(\sigma\\) is the standard deviation.

```
X = np.array([10, 20, 30, 40, 50])Z = (X - np.mean(X)) / np.std(X)print(Z)
```

### **C. Calculating Prediction Errors**

```
actual = np.array([100, 200, 300])predicted = np.array([110, 190, 310])error = actual - predictedprint(error)
```

NumPy can also calculate Mean Squared Error:

\\[ MSE=\frac{1}{n}\sum\_{i=1}^{n}(y_i-\hat{y}\_i)^2 \\]

```
mse = np.mean((actual - predicted) ** 2)print(mse)
```

### **D. Basic Neural Network Calculation**

A neural network performs matrix multiplication followed by an activation function.

A simplified calculation is:

\\[ Z=XW+b \\]

Here:

- \\(X\\) is the input matrix.
- \\(W\\) is the weight matrix.
- \\(b\\) is the bias.
- \\(Z\\) is the result before activation.

```
X = np.array([[1, 2], [3, 4]])W = np.array([[0.5, 0.2], [0.3, 0.7]])b = np.array([1, 1])Z = X @ W + bprint(Z)
```

This demonstrates how NumPy performs the mathematical operations used in neural networks.

# **14. NumPy vs Python Lists**

| Feature                  | Python List                                       | NumPy Array                                       |
| ------------------------ | ------------------------------------------------- | ------------------------------------------------- |
| Data types               | Can store different data types                    | Generally stores one common data type             |
| Mathematical operations  | Often require loops                               | Supports direct array operations                  |
| Speed                    | Generally slower for large numerical computations | Often faster for numerical workloads              |
| Memory                   | Generally uses more memory for numerical data     | More memory-efficient for many homogeneous arrays |
| Multidimensional support | Uses nested lists                                 | Native multidimensional arrays                    |
| Broadcasting             | Not directly supported                            | Supported                                         |
| Vectorization            | Not built in                                      | Supported                                         |
| Mathematical functions   | Limited built-in functionality                    | Extensive numerical functions                     |

# **15. Important NumPy Functions Summary**

| Function              | Purpose                                |
| --------------------- | -------------------------------------- |
| `np.array()`          | Creates an array                       |
| `np.zeros()`          | Creates an array of zeros              |
| `np.ones()`           | Creates an array of ones               |
| `np.arange()`         | Generates values in a range            |
| `np.linspace()`       | Generates evenly spaced values         |
| `np.eye()`            | Creates an identity matrix             |
| `np.random.rand()`    | Generates random floating-point values |
| `np.random.randint()` | Generates random integers              |
| `np.reshape()`        | Changes array shape                    |
| `np.flatten()`        | Converts an array into one dimension   |
| `np.transpose()`      | Transposes an array                    |
| `np.concatenate()`    | Combines arrays                        |
| `np.vstack()`         | Combines arrays vertically             |
| `np.hstack()`         | Combines arrays horizontally           |
| `np.split()`          | Splits an array                        |
| `np.sum()`            | Calculates sum                         |
| `np.mean()`           | Calculates mean                        |
| `np.median()`         | Calculates median                      |
| `np.std()`            | Calculates standard deviation          |
| `np.sort()`           | Sorts elements                         |
| `np.unique()`         | Returns unique elements                |
| `np.where()`          | Selects elements based on conditions   |
| `np.dot()`            | Calculates dot product                 |
| `np.matmul()`         | Performs matrix multiplication         |
| `np.linalg.inv()`     | Calculates matrix inverse              |
| `np.linalg.det()`     | Calculates determinant                 |

