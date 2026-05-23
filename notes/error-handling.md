# Error Handling

Error handling helps programs fail safely and show useful messages.

## Try Except

```python
try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ValueError:
    print("Please enter a valid number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
```

## Why It Is Useful

- Prevents sudden crashes
- Helps beginners understand what went wrong
- Makes apps more user-friendly
- Important for production-style projects

## Finally Block

The `finally` block runs whether an error happens or not.

```python
try:
    file = open("data.txt", "r", encoding="utf-8")
    print(file.read())
except FileNotFoundError:
    print("File not found.")
finally:
    print("Program finished.")
```

## Raising Errors

Sometimes we intentionally raise an error when input is invalid.

```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return age
```

## Good Error Message Rule

A good error message should tell the user what went wrong and how to fix it.
