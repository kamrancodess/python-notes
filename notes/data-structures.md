# Data Structures

Data structures help store and organize data.

## List

A list stores multiple values in order.

```python
skills = ["Python", "SQL", "Machine Learning"]
skills.append("Streamlit")
print(skills)
```

## Tuple

A tuple is like a list, but it cannot be changed.

```python
coordinates = (17.3850, 78.4867)
```

## Set

A set stores unique values.

```python
languages = {"Python", "SQL", "Python"}
print(languages)
```

## Dictionary

A dictionary stores key-value pairs.

```python
student = {
    "name": "Kamran",
    "course": "Computer Science",
    "interest": "AI and ML",
}

print(student["name"])
```

## When to Use What

| Structure | Use When |
|---|---|
| List | You need ordered, changeable data |
| Tuple | You need fixed data |
| Set | You need unique values |
| Dictionary | You need key-value data |

## Practical Example

```python
weather = {
    "temperature": 30,
    "humidity": 80,
    "condition": "Rainy",
}

print(weather["condition"])
```
