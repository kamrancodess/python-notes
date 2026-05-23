# Functions

Functions help us reuse code and keep programs organized.

## Example

```python
def greet_user(name):
    return f"Hello, {name}"

message = greet_user("Kamran")
print(message)
```

## Why Functions Matter

- Reduce repeated code
- Make code easier to read
- Make testing easier
- Help build larger projects

## Good Function Rules

- Use clear names
- Keep functions focused
- Return values when needed
- Add comments only when logic is not obvious

## Parameters and Return Values

```python
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result)
```

## Default Parameters

```python
def greet_user(name="Guest"):
    return f"Welcome, {name}"
```

## Why Return Is Useful

Returning a value allows the function result to be reused later.

```python
def calculate_percentage(marks, total):
    return (marks / total) * 100

percentage = calculate_percentage(420, 500)
print(f"{percentage:.2f}%")
```

## Function Design Checklist

- Does the function name clearly explain its purpose?
- Does it do one main task?
- Are parameters easy to understand?
- Does it return something useful?
- Can I test it separately?
