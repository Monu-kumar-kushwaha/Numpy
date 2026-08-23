# 🔢 NumPy with Python

A practical repository for learning **NumPy (Numerical Python)** through examples, Jupyter Notebooks, and hands-on exercises.

This repository covers NumPy from **basic to advanced concepts**, including arrays, indexing, slicing, broadcasting, reshaping, missing-value handling, vectorization, and advanced NumPy operations.

It is designed for beginners and students who want to build a strong foundation in **Python, Data Science, Data Analytics, and Machine Learning**.

---

# 📌 About NumPy

**NumPy** is a powerful Python library used for **numerical and scientific computing**. It provides efficient multidimensional arrays and a large collection of mathematical and numerical operations.

NumPy is widely used as a foundation for libraries and workflows in:

* 📊 Data Science
* 🤖 Machine Learning
* 📈 Data Analysis
* 🔬 Scientific Computing
* 🧮 Numerical Computing
* 📐 Mathematical Computing

---

# 🚀 Topics Covered

This repository covers the following NumPy concepts:

* 🔰 NumPy Introduction
* 📦 NumPy Arrays
* 🔍 Indexing & Slicing
* 📡 Broadcasting
* 🔄 Reshaping & Array Manipulation
* ⚡ Vectorization
* 🧹 Handling Missing Values
* 🚀 Advanced NumPy

The topic folders currently present in the repository are based on the contents of your GitHub repository.

---

# 📚 Repository Topics

## 1. 🔰 Introduction

**Folder:** `introduction`

This section introduces the fundamentals of NumPy.

### Topics include:

* Installing NumPy
* Importing NumPy
* Creating arrays
* Basic NumPy operations
* Array properties
* Basic mathematical operations

Example:

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr)
```

---

## 2. 📦 NumPy Array

**Folder:** `Numpy_Array_presentation`

NumPy arrays are the core data structure of NumPy.

A NumPy array can contain data in one or more dimensions.

### Types of arrays:

* 1D Array
* 2D Array
* 3D Array
* N-Dimensional Array

Example:

```python
import numpy as np

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr)
```

---

## 3. 🔍 Indexing & Slicing

**Folder:** `Indexing_&_Slicing`

Indexing is used to access individual elements of an array, while slicing is used to access a range of elements.

Example:

```python
arr = np.array([10, 20, 30, 40, 50])

print(arr[0])
print(arr[1:4])
```

### Important concepts:

* Positive indexing
* Negative indexing
* Array slicing
* 2D indexing
* 2D slicing
* Selecting rows
* Selecting columns

---

## 4. 📡 Broadcasting

**Folder:** `Brodcasting`

Broadcasting allows NumPy to perform operations between arrays with compatible shapes without manually creating copies of the data.

Example:

```python
import numpy as np

arr = np.array([1, 2, 3])

result = arr + 10

print(result)
```

Output:

```text
[11 12 13]
```

Broadcasting is one of the important features that makes NumPy efficient for numerical operations.

---

## 5. 🔄 Reshaping & Manipulating Arrays

**Folder:** `Reshaping_&_manupulating`

This section covers techniques for changing and manipulating the structure of NumPy arrays.

### Important operations:

* `reshape()`
* `resize()`
* `flatten()`
* `ravel()`
* `transpose()`
* `concatenate()`
* `split()`
* Array insertion
* Array deletion

Example:

```python
arr = np.array([1, 2, 3, 4, 5, 6])

new_arr = arr.reshape(2, 3)

print(new_arr)
```

Output:

```text
[[1 2 3]
 [4 5 6]]
```

---

## 6. ⚡ Vectorization

**Folder:** `Vectorization`

Vectorization allows operations to be performed on entire arrays instead of processing individual elements through Python loops.

Example:

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

result = arr * 2

print(result)
```

Output:

```text
[ 2  4  6  8 10]
```

### Benefits:

* Faster computation
* Less code
* Better performance
* Efficient numerical operations

---

## 7. 🧹 Handling Missing Values

**Folder:** `Handling_Missing_values`

Real-world datasets may contain missing or invalid values.

This section demonstrates techniques for identifying and handling missing values in NumPy arrays.

Example:

```python
import numpy as np

arr = np.array([10, 20, np.nan, 40, 50])

print(np.isnan(arr))
```

### Important concepts:

* `np.nan`
* `np.isnan()`
* Detecting missing values
* Replacing missing values
* Numerical data cleaning

---

## 8. 🚀 Advanced NumPy

**Folder:** `Advance_Numpy`

This section focuses on advanced NumPy concepts and techniques.

Advanced NumPy can help improve:

* Numerical computation
* Array manipulation
* Mathematical operations
* Memory efficiency
* Performance

It provides a foundation for working with more advanced **Data Science and Machine Learning** workflows.

---

# 📂 Repository Structure

```text
Numpy/
│
├── Advance_Numpy/
│
├── Brodcasting/
│
├── Handling_Missing_values/
│
├── Indexing_&_Slicing/
│
├── Numpy_Array_presentation/
│
├── Reshaping_&_manupulating/
│
├── Vectorization/
│
├── introduction/
│
├── .gitattributes
└── README.md
```

The structure above reflects the folders currently available in the repository.

---

# 🧠 NumPy Array Dimensions

NumPy supports arrays with different dimensions.

### 1D Array

```python
arr = np.array([1, 2, 3, 4])
```

### 2D Array

```python
arr = np.array([
    [1, 2],
    [3, 4]
])
```

### 3D Array

```python
arr = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])
```

---

# 📊 Important NumPy Functions

| Function        | Purpose                       |
| --------------- | ----------------------------- |
| `np.array()`    | Create an array               |
| `np.arange()`   | Create a range of values      |
| `np.zeros()`    | Create an array of zeros      |
| `np.ones()`     | Create an array of ones       |
| `np.linspace()` | Generate evenly spaced values |
| `np.reshape()`  | Change array shape            |
| `np.max()`      | Find maximum value            |
| `np.min()`      | Find minimum value            |
| `np.mean()`     | Calculate mean                |
| `np.sum()`      | Calculate sum                 |
| `np.std()`      | Calculate standard deviation  |
| `np.sort()`     | Sort array values             |
| `np.unique()`   | Find unique values            |

---

# 🔄 NumPy Workflow

A typical NumPy workflow can be represented as:

```text
Create Array
     ↓
Inspect Array
     ↓
Index & Slice
     ↓
Manipulate Shape
     ↓
Perform Mathematical Operations
     ↓
Apply Vectorization
     ↓
Analyze Results
```

---

# 🛠️ Technologies Used

| Technology          | Purpose                 |
| ------------------- | ----------------------- |
| 🐍 Python           | Programming language    |
| 🔢 NumPy            | Numerical computing     |
| 📓 Jupyter Notebook | Interactive learning    |
| 💻 VS Code          | Development environment |

---

# ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Monu-kumar-kushwaha/Numpy.git
```

### 2. Navigate to the Project

```bash
cd Numpy
```

### 3. Install NumPy

```bash
pip install numpy
```

For Jupyter Notebook:

```bash
pip install numpy jupyter
```

### 4. Start Jupyter Notebook

```bash
jupyter notebook
```

Open the required notebook and run the cells.

---

# 💻 Basic NumPy Example

```python
import numpy as np

# Create an array
arr = np.array([10, 20, 30, 40, 50])

# Basic information
print("Array:", arr)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Data Type:", arr.dtype)

# Mathematical operations
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
```

---

# 🎯 Learning Objectives

After completing this repository, you should be able to:

* Understand NumPy fundamentals
* Create and manipulate arrays
* Work with multidimensional arrays
* Use indexing and slicing
* Understand broadcasting
* Reshape arrays
* Perform mathematical operations
* Use vectorization
* Handle missing numerical values
* Apply advanced NumPy techniques
* Use NumPy as a foundation for Data Science and Machine Learning

---

# 🌍 Real-World Applications

NumPy is widely used in:

* 📊 Data Science
* 🤖 Machine Learning
* 🧠 Artificial Intelligence
* 🔬 Scientific Research
* 📈 Data Analysis
* 🖼️ Image Processing
* 📐 Mathematical Modeling
* 💹 Financial Analysis
* 🧮 Numerical Simulations

NumPy's core capabilities include multidimensional arrays, broadcasting, linear algebra, Fourier-related functionality, and random-number capabilities.

---

# 🔗 NumPy & Data Science

NumPy is an important foundation for the Python Data Science ecosystem.

A common Data Science workflow is:

```text
NumPy
  ↓
Pandas
  ↓
Matplotlib / Seaborn
  ↓
Scikit-learn
  ↓
Machine Learning
```

This repository therefore provides an important foundation for your other Data Science repositories.

---

# 📈 Skills Demonstrated

This repository demonstrates practical skills in:

* Python Programming
* NumPy
* Numerical Computing
* Array Manipulation
* Data Transformation
* Vectorized Computation
* Mathematical Operations
* Data Preprocessing
* Scientific Computing

---

# 🔮 Future Improvements

Possible future additions include:

* [ ] More NumPy exercises
* [ ] Statistical operations
* [ ] Linear algebra examples
* [ ] Random number generation
* [ ] NumPy-based mini projects
* [ ] Image processing with NumPy
* [ ] Performance comparison: Loops vs Vectorization
* [ ] NumPy + Pandas projects
* [ ] NumPy + Matplotlib projects
* [ ] Machine Learning preprocessing examples

---

# ⭐ Why This Repository?

This repository provides a **hands-on approach to learning NumPy from basic to advanced concepts**.

Instead of learning NumPy only through theory, the repository provides separate topic-wise sections for practicing:

* Array creation
* Indexing
* Slicing
* Broadcasting
* Reshaping
* Manipulation
* Vectorization
* Missing-value handling
* Advanced NumPy

It is useful for **Python beginners, Data Science students, Data Analysts, and Machine Learning learners**.

---

# 👨‍💻 Author

**Monu Kumar Kushwaha**

GitHub:
https://github.com/Monu-kumar-kushwaha

---

# ⭐ Support

If you find this repository useful, consider giving it a ⭐ on GitHub.

Your support helps encourage more Python, Data Science, and Machine Learning projects.

---

## 📄 License

This repository is created primarily for **educational and learning purposes**.
