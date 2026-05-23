# Python Best Practices

Good Python code should be readable, organized, and easy to debug.

## Use Clear Names

Good:

```python
temperature = 32
student_name = "Kamran"
```

Avoid:

```python
t = 32
sn = "Kamran"
```

## Keep Functions Small

Each function should do one clear task.

## Use `pathlib` for Paths

```python
from pathlib import Path

file_path = Path("data") / "dataset.csv"
```

## Handle Errors

```python
try:
    value = int("abc")
except ValueError:
    print("Invalid number")
```

## Write Helpful READMEs

Every project should explain:

- What it does
- How to install dependencies
- How to run it
- Example output

## Clean Project Structure

```text
project/
|-- app.py
|-- requirements.txt
|-- README.md
`-- data/
```

## My Coding Rule

Code should be simple enough that my future self can understand it quickly.
