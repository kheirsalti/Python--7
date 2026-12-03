# Cheat-Sheet: Pfade und CSV

## Einen Pfad bauen

```python
from pathlib import Path

base_dir = Path(__file__).parent
data_path = base_dir / "data" / "products.csv"
```

- `__file__` steht für die aktuelle Python-Datei.
- `.parent` liefert den Ordner dieser Datei.
- `/` verbindet die Teile des Pfades.
- `.exists()` prüft, ob eine Datei oder ein Ordner vorhanden ist.

## Eine CSV-Datei lesen

```python
import csv

with data_path.open(encoding="utf-8", newline="") as csv_file:
    reader = csv.DictReader(csv_file)

    for row in reader:
        print(row)
```

`DictReader` verwendet die erste CSV-Zeile als Dictionary-Schlüssel. Jede weitere Zeile wird zu einem Dictionary.

## Werte umwandeln

CSV-Werte sind zunächst Strings:

```python
amount = int(row["amount"])
price = float(row["price"])
```

## Alle Zeilen in einer Liste sammeln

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

Die Liste kann danach an weitere Funktionen übergeben werden. Die Datei muss dann nicht für jede Auswertung erneut geöffnet werden.

## Wichtig

- Verwende den Pfad, den deine Funktion als Parameter erhält.
- Wandle nur Werte um, mit denen du rechnen möchtest.
- Achte auf die genaue Schreibweise der CSV-Feldnamen.
- Code nach dem `with`-Block darf weiter mit der fertigen Liste arbeiten.

