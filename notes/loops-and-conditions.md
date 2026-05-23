# Loops and Conditions

Conditions and loops help programs make decisions and repeat tasks.

## If Else

```python
temperature = 32

if temperature > 30:
    print("Hot weather")
elif temperature > 20:
    print("Pleasant weather")
else:
    print("Cold weather")
```

## Comparison Operators

- `==` equal to
- `!=` not equal to
- `>` greater than
- `<` less than
- `>=` greater than or equal to
- `<=` less than or equal to

## Logical Operators

```python
age = 20
has_id = True

if age >= 18 and has_id:
    print("Allowed")
```

## For Loop

```python
subjects = ["Python", "Machine Learning", "AI"]

for subject in subjects:
    print(subject)
```

## While Loop

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

## Break and Continue

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

## My Reminder

Loops are powerful, but they should be easy to understand. If a loop becomes confusing, it may need to be split into a function.
