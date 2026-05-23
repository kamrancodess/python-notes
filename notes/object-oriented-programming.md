# Object-Oriented Programming

Object-Oriented Programming, or OOP, is a way to organize code using classes and objects.

## Class

A class is a blueprint.

```python
class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def introduce(self):
        return f"I am {self.name}, studying {self.course}."
```

## Object

An object is created from a class.

```python
student = Student("Kamran", "Computer Science")
print(student.introduce())
```

## Why OOP Is Useful

- Organizes related data and behavior
- Helps build larger projects
- Makes code reusable
- Useful in backend systems, apps, and AI tools

## Important OOP Terms

- **Class**: Blueprint
- **Object**: Instance of a class
- **Attribute**: Data stored in an object
- **Method**: Function inside a class
- **Constructor**: `__init__` method

## Simple AI Example

```python
class ModelInfo:
    def __init__(self, name, accuracy):
        self.name = name
        self.accuracy = accuracy

    def summary(self):
        return f"{self.name} achieved {self.accuracy}% accuracy."

model = ModelInfo("Random Forest", 95)
print(model.summary())
```
