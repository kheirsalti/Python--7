# Fahrplan-Auswertung

## Ziel

Lade Verbindungen aus einer CSV-Datei und verteile die Verarbeitung auf mehrere Funktionen. Arbeite direkt in `starter.py`.

## Erwartete Ausgabe

```text
Alle Verbindungen:
S1 -> Potsdam | 08:05 | pünktlich
RE1 -> Magdeburg | 08:12 | +7 Minuten
U8 -> Wittenau | 08:18 | +2 Minuten
M10 -> Hauptbahnhof | 08:25 | pünktlich
ICE 100 -> Hamburg | 08:40 | +15 Minuten

Verspätete Verbindungen:
RE1 -> Magdeburg | 08:12 | +7 Minuten
U8 -> Wittenau | 08:18 | +2 Minuten
ICE 100 -> Hamburg | 08:40 | +15 Minuten

Gesamtverspätung: 24 Minuten
```

## Aufgabe

Schreibe und teste die vier Funktionen nacheinander.

1. **`load_connections(path)`** öffnet die CSV-Datei über den übergebenen Pfad und wandelt `delay` in jeder Zeile in `int` um.
   - **Parameter** `path` ist ein `Path`-Objekt zur CSV-Datei.
   - **Rückgabe** Eine Liste mit allen Verbindungen. Jede Verbindung ist ein Dictionary mit `delay` als `int`.
2. **`show_connections(connections)`** zeigt jede Verbindung mit `print()` an. Bei `0` Minuten erscheint `pünktlich`, sonst die Verspätung.
   - **Parameter** `connections` ist eine Liste von Verbindungs-Dictionaries.
   - **Rückgabe** `None`.
3. **`find_delayed(connections)`** filtert die Verbindungen nach ihrer Verspätung.
   - **Parameter** `connections` ist eine Liste von Verbindungs-Dictionaries.
   - **Rückgabe** Eine neue Liste mit allen Verbindungen, deren `delay` größer als `0` ist.
4. **`calculate_total_delay(connections)`** addiert die Verspätungen der übergebenen Verbindungen.
   - **Parameter** `connections` ist eine Liste von Verbindungs-Dictionaries.
   - **Rückgabe** Die Gesamtverspätung in Minuten als `int`.

Baue ausgehend vom Ordner von `starter.py` den Pfad zu `data/connections.csv` und speichere ihn in `data_path`. Rufe `load_connections(data_path)` einmal auf und speichere die zurückgegebene Liste in `connections`. Übergib diese Liste an die anderen drei Funktionen. Speichere die gefilterte Liste in `delayed_connections` und zeige sie mit `show_connections(delayed_connections)` an. Gib die berechnete Summe wie im Beispiel aus.

Teste zusätzlich `find_delayed([])` und `calculate_total_delay([])`. Die Ergebnisse sollen `[]` und `0` sein.

## Hilfe zum Einlesen

Mit `rows = list(reader)` sammelst du die Dictionaries aus dem `DictReader` in einer Liste. Führe diesen Schritt im `with`-Block aus, solange die Datei geöffnet ist. Danach kannst du mit einer Schleife `delay` in jedem Dictionary umwandeln und die fertige Liste mit `return` zurückgeben. Weitere Beispiele findest du im [CSV-Cheat-Sheet](../csv-cheatsheet-de.md).

## Fertig, wenn

- `load_connections(path)` den erhaltenen Pfad verwendet und eine Liste von Dictionaries mit `delay` als `int` zurückgibt
- genau drei verspätete Verbindungen erscheinen
- die Gesamtverspätung `24` Minuten beträgt
- Filter und Summe auch mit einer leeren Liste funktionieren

