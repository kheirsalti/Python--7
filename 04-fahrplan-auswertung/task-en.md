# Timetable Evaluation

## Goal

Load connections from a CSV file and divide the processing into several functions. Work directly in `starter.py`.

## Expected output

```text
All connections:
S1 -> Potsdam | 08:05 | on time
RE1 -> Magdeburg | 08:12 | +7 minutes
U8 -> Wittenau | 08:18 | +2 minutes
M10 -> Hauptbahnhof | 08:25 | on time
ICE 100 -> Hamburg | 08:40 | +15 minutes

Delayed connections:
RE1 -> Magdeburg | 08:12 | +7 minutes
U8 -> Wittenau | 08:18 | +2 minutes
ICE 100 -> Hamburg | 08:40 | +15 minutes

Total delay: 24 minutes
```

## Task

Write and test the four functions one at a time.

1. **`load_connections(path)`** opens the CSV file using the path it receives and converts `delay` to `int` in each row.
   - **Parameter** `path` is a `Path` object pointing to the CSV file.
   - **Return value** A list of all connections. Each connection is a dictionary with `delay` stored as an `int`.
2. **`show_connections(connections)`** displays each connection using `print()`. Show `on time` for a delay of `0` minutes and show the delay otherwise.
   - **Parameter** `connections` is a list of connection dictionaries.
   - **Return value** `None`.
3. **`find_delayed(connections)`** filters the connections by delay.
   - **Parameter** `connections` is a list of connection dictionaries.
   - **Return value** A new list of all connections with a `delay` greater than `0`.
4. **`calculate_total_delay(connections)`** adds the delays of the connections it receives.
   - **Parameter** `connections` is a list of connection dictionaries.
   - **Return value** The total delay in minutes as an `int`.

Starting from the folder containing `starter.py`, build the path to `data/connections.csv` and store it in `data_path`. Call `load_connections(data_path)` once and store the returned list in `connections`. Pass this list to the other three functions. Store the filtered list in `delayed_connections` and display it with `show_connections(delayed_connections)`. Print the calculated total as shown in the example.

Also test `find_delayed([])` and `calculate_total_delay([])`. The results should be `[]` and `0`.

## Help with reading the file

Use `rows = list(reader)` to collect the dictionaries from the `DictReader` in a list. Do this inside the `with` block while the file is open. You can then loop over the list to convert `delay` in each dictionary and use `return` to pass the completed list back to the caller. For more examples, see the [CSV cheat sheet](../csv-cheatsheet-en.md).

## Done when

- `load_connections(path)` uses the path it receives and returns a list of dictionaries with `delay` stored as an `int`
- exactly three delayed connections appear
- the total delay is `24` minutes
- filtering and adding also work with an empty list

