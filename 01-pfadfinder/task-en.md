# Path Finder

## Goal

Use `Path` to build reliable paths to one folder and two files. Work directly in `starter.py`.

## Expected output

The beginning of your paths depends on where you stored the repository. The final lines should look like this:

```text
Data folder exists: True
Daily note exists: True
Archive exists: False
```

## Task

1. Use `Path(__file__).parent` to find the folder containing `starter.py` and store it in `base_dir`.
2. Starting with `base_dir`, create the path to the `data` folder.
3. Starting with that path, create the path to `tagesnotiz.txt`.
4. Also create a path to `archiv.txt`. Do not create this file.
5. Output all three complete paths.
6. Check every path with `.exists()` and recreate the expected output.
7. Run your program with `python3 starter.py` inside the exercise folder and with this command from the main folder.

```bash
python3 01-pfadfinder/starter.py
```

Do not use hard-coded absolute paths.

## Help with `.exists()`

Call `.exists()` directly on a `Path` object. The method returns `True` if the file or folder exists and `False` otherwise.

```python
example_path = base_dir / "example.txt"
print(example_path.exists())
```

## Done when

- all paths are built from `base_dir` using `/`
- the folder and daily note are found
- the missing archive produces `False`
- the program can be started from different folders

