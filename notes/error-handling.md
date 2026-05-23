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
