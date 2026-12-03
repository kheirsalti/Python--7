# Festival Programme from CSV

## Goal

Read a festival programme from a CSV file and output every event in a readable format. Work directly in `starter.py`.

## Expected output

```text
Festival programme:
16:00 | Mila Morgenrot | Parkbühne | Indie
17:30 | Code & Bass | Technikzelt | Electronic
19:00 | Die Schleifen | Parkbühne | Pop
20:30 | Neon Echo | Hauptbühne | Rock
22:00 | Midnight Syntax | Hauptbühne | Electronic
```

## Task

1. Starting from the folder containing `starter.py`, build the path to `data/programm.csv` and store it in `data_path`.
2. Open the file using `data_path` with `encoding="utf-8"` and `newline=""`.
3. Create a `csv.DictReader` inside the `with` block.
4. Loop over the reader inside the same `with` block using `for row in reader`. Each row is a dictionary.
5. For each dictionary, output the start time, artist, stage, and genre as shown in the example.

You do not need to convert any values in this exercise. The [CSV cheat sheet](../csv-cheatsheet-en.md) can help you.

## Done when

- the file is opened using `data_path`
- the `for` loop reads the rows directly from the `DictReader`
- all five programme events appear separately

