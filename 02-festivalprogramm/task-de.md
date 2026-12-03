# Festivalprogramm aus CSV

## Ziel

Lies ein Festivalprogramm aus einer CSV-Datei und gib jeden Programmpunkt lesbar aus. Arbeite direkt in `starter.py`.

## Erwartete Ausgabe

```text
Festivalprogramm:
16:00 | Mila Morgenrot | Parkbühne | Indie
17:30 | Code & Bass | Technikzelt | Electronic
19:00 | Die Schleifen | Parkbühne | Pop
20:30 | Neon Echo | Hauptbühne | Rock
22:00 | Midnight Syntax | Hauptbühne | Electronic
```

## Aufgabe

1. Baue ausgehend vom Ordner von `starter.py` den Pfad zu `data/programm.csv` und speichere ihn in `data_path`.
2. Öffne die Datei über `data_path` mit `encoding="utf-8"` und `newline=""`.
3. Erzeuge im `with`-Block einen `csv.DictReader`.
4. Durchlaufe den Reader noch im `with`-Block mit `for row in reader`. Jede Zeile ist ein Dictionary.
5. Gib bei jedem Dictionary die Startzeit, den Artist, die Bühne und das Genre wie im Beispiel aus.

Die Werte müssen in dieser Aufgabe noch nicht umgewandelt werden. Hilfe findest du im [CSV-Cheat-Sheet](../csv-cheatsheet-de.md).

## Fertig, wenn

- die Datei über `data_path` geöffnet wird
- der `for`-Loop die Zeilen direkt aus dem `DictReader` liest
- alle fünf Programmpunkte einzeln erscheinen

