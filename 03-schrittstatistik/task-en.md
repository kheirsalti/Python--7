# Step Statistics

## Goal

Read numbers from a CSV file, convert them, and evaluate them directly inside a loop. Work in `starter.py`.

## Expected output

```text
Montag: 7200 of 8000 | Goal reached: False
Dienstag: 9100 of 8000 | Goal reached: True
Mittwoch: 8000 of 8000 | Goal reached: True
Donnerstag: 6500 of 8000 | Goal reached: False
Freitag: 10300 of 8000 | Goal reached: True

Total steps: 41100
```

## Task

1. Starting from the folder containing `starter.py`, build the path to `data/steps.csv` and store it in `data_path`.
2. Open the CSV file using `data_path` and create a `csv.DictReader`.
3. Loop directly over the rows using a `for` loop.
4. `csv.DictReader` reads the values from this CSV file as strings. First, use `int(...)` to turn `steps` and `goal` into integers for each row.
5. Use the converted numbers to check whether the step count is at least as high as the daily goal.
6. Add the converted step count to `total_steps`.
7. Output every day and then the total as shown in the example.

Process the data directly in this exercise. Do not write your own functions yet. The [CSV cheat sheet](../csv-cheatsheet-en.md) can help you.

## Done when

- calculations use the converted numbers
- Tuesday, Wednesday, and Friday show `True`
- the total is `41100`
- the CSV file is opened only once

