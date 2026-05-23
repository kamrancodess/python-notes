# File Handling

Python can read and write files, which is useful for datasets, logs, reports, and automation.

## Read a Text File

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

## Write a Text File

```python
with open("output.txt", "w", encoding="utf-8") as file:
    file.write("Learning Python step by step")
```

## CSV Files

For data science projects, I usually use Pandas to read CSV files:

```python
import pandas as pd

data = pd.read_csv("dataset.csv")
print(data.head())
```

## Append to a File

```python
with open("log.txt", "a", encoding="utf-8") as file:
    file.write("New log entry\n")
```

## Read File Line by Line

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

## Why Use `with open`

Using `with open` automatically closes the file after the code block finishes.

This is safer and cleaner than manually opening and closing files.
