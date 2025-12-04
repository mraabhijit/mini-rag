# Python Programming Guide

## Introduction to Python

Python is a high-level, interpreted programming language known for its simplicity and readability. Created by Guido van Rossum and first released in 1991, Python has become one of the most popular programming languages in the world.

## Why Python?

### Advantages
- **Easy to Learn**: Simple, readable syntax similar to English
- **Versatile**: Used for web development, data science, AI, automation, and more
- **Large Community**: Extensive libraries and frameworks
- **Cross-Platform**: Runs on Windows, macOS, Linux
- **Open Source**: Free to use and distribute

### Popular Use Cases
- Web Development (Django, Flask)
- Data Science and Analytics (Pandas, NumPy)
- Machine Learning (TensorFlow, PyTorch, Scikit-learn)
- Automation and Scripting
- Game Development (Pygame)
- Desktop Applications (Tkinter, PyQt)

## Basic Syntax

### Variables and Data Types

```python
# Numbers
age = 25
price = 19.99
complex_num = 3 + 4j

# Strings
name = "Alice"
message = 'Hello, World!'

# Booleans
is_active = True
is_deleted = False

# Lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]

# Tuples (immutable)
coordinates = (10, 20)

# Dictionaries
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

# Sets
unique_numbers = {1, 2, 3, 4, 5}
```

### Control Flow

```python
# If-else statements
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

# For loops
for fruit in fruits:
    print(fruit)

for i in range(5):
    print(i)

# While loops
count = 0
while count < 5:
    print(count)
    count += 1
```

### Functions

```python
# Basic function
def greet(name):
    return f"Hello, {name}!"

# Function with default parameters
def power(base, exponent=2):
    return base ** exponent

# Lambda functions
square = lambda x: x ** 2
```

## Object-Oriented Programming

```python
class Dog:
    # Class variable
    species = "Canis familiaris"
    
    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"
    
    # String representation
    def __str__(self):
        return f"{self.name} is {self.age} years old"

# Create instance
my_dog = Dog("Buddy", 3)
print(my_dog.bark())
```

## Important Libraries

### Standard Library

**os**: Operating system interface
```python
import os
current_dir = os.getcwd()
```

**datetime**: Date and time manipulation
```python
from datetime import datetime
now = datetime.now()
```

**json**: JSON encoding and decoding
```python
import json
data = json.loads('{"name": "John"}')
```

**re**: Regular expressions
```python
import re
pattern = re.compile(r'\d+')
```

### Data Science Libraries

**NumPy**: Numerical computing
```python
import numpy as np
array = np.array([1, 2, 3, 4, 5])
```

**Pandas**: Data manipulation and analysis
```python
import pandas as pd
df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
```

**Matplotlib**: Data visualization
```python
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [4, 5, 6])
```

### Web Development

**Flask**: Lightweight web framework
```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World!"
```

**Django**: Full-featured web framework
- ORM for database operations
- Admin interface
- Authentication system
- Template engine

## Best Practices

### Code Style (PEP 8)
- Use 4 spaces for indentation
- Maximum line length of 79 characters
- Use snake_case for variables and functions
- Use PascalCase for class names
- Add docstrings to functions and classes

### Example with Good Practices
```python
def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.
    
    Args:
        numbers (list): List of numeric values
        
    Returns:
        float: The average of the numbers
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
```

## Exception Handling

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    print("Cleanup code here")
```

## File Operations

```python
# Reading a file
with open('file.txt', 'r') as f:
    content = f.read()

# Writing to a file
with open('output.txt', 'w') as f:
    f.write("Hello, World!")

# Appending to a file
with open('log.txt', 'a') as f:
    f.write("New log entry\n")
```

## List Comprehensions

```python
# Basic list comprehension
squares = [x**2 for x in range(10)]

# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}

# Set comprehension
unique_lengths = {len(word) for word in ["hello", "world", "python"]}
```

## Decorators

```python
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start} seconds")
        return result
    return wrapper

@timer_decorator
def slow_function():
    import time
    time.sleep(1)
```

## Virtual Environments

```bash
# Create virtual environment
python -m venv myenv

# Activate (Windows)
myenv\Scripts\activate

# Activate (Unix/macOS)
source myenv/bin/activate

# Install packages
pip install package_name

# Save dependencies
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt
```

## Common Patterns

### Context Managers
```python
class FileManager:
    def __init__(self, filename):
        self.filename = filename
    
    def __enter__(self):
        self.file = open(self.filename, 'r')
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
```

### Generators
```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
```

## Testing

```python
import unittest

class TestMathOperations(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(1 + 1, 2)
    
    def test_division(self):
        with self.assertRaises(ZeroDivisionError):
            1 / 0

if __name__ == '__main__':
    unittest.main()
```

## Resources for Learning

- **Official Documentation**: python.org
- **Interactive Learning**: Codecademy, DataCamp
- **Practice**: LeetCode, HackerRank, Project Euler
- **Books**: "Python Crash Course", "Automate the Boring Stuff"
- **Communities**: r/learnpython, Stack Overflow

Python's simplicity and power make it an excellent choice for beginners and experts alike. Whether you're building web applications, analyzing data, or creating AI models, Python has the tools and libraries to help you succeed.
