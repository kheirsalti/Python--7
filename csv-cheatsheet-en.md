# Cheat Sheet: Paths and CSV

## Building a path

```python
from pathlib import Path

base_dir = Path(__file__).parent
data_path = base_dir / "data" / "products.csv"
```

- `__file__` represents the current Python file.
- `.parent` gives you the folder containing that file.
- `/` joins the parts of a path.
- `.exists()` checks whether a file or folder exists.

## Reading a CSV file

```python
import csv

with data_path.open(encoding="utf-8", newline="") as csv_file:
    reader = csv.DictReader(csv_file)

    for row in reader:
        print(row)
```

`DictReader` uses the first CSV row as dictionary keys. Every following row becomes a dictionary.

## Converting values

CSV values start as strings:

```python
amount = int(row["amount"])
price = float(row["price"])
```

## Collecting all rows in a list

```python
def load_items(path):
    items = []

    with path.open(encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            row["amount"] = int(row["amount"])
            items.append(row)

    return items
```

You can then pass the list to other functions. You do not have to open the file again for every evaluation.

## Important

- Use the path received by your function as a parameter.
- Only convert values you want to use in calculations.
- Pay attention to the exact spelling of the CSV field names.
- Code after the `with` block can continue to work with the completed list.

