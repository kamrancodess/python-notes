# Modules and Packages

Modules and packages help organize Python code.

## What Is a Module?

A module is a Python file that contains reusable code.

Example:

```text
calculator.py
```

## Importing a Module

```python
import math

print(math.sqrt(16))
```

## Import Specific Function

```python
from math import sqrt

print(sqrt(25))
```

## What Is a Package?

A package is a folder containing multiple modules.

Example:

```text
my_project/
|-- app.py
`-- utils/
    |-- __init__.py
    `-- helpers.py
```

## Useful Python Libraries

- `pandas` for data handling
- `numpy` for numerical computing
- `scikit-learn` for machine learning
- `streamlit` for web apps
- `requests` for APIs
- `pathlib` for file paths

## My Reminder

As projects grow, organizing code into modules makes it easier to maintain.
