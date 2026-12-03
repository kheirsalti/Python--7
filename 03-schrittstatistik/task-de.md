# Schrittstatistik

## Ziel

Lies Zahlen aus einer CSV-Datei, wandle sie um und werte sie direkt in einem Loop aus. Arbeite in `starter.py`.

## Erwartete Ausgabe

```text
Montag: 7200 von 8000 | Ziel erreicht: False
Dienstag: 9100 von 8000 | Ziel erreicht: True
Mittwoch: 8000 von 8000 | Ziel erreicht: True
Donnerstag: 6500 von 8000 | Ziel erreicht: False
Freitag: 10300 von 8000 | Ziel erreicht: True

Schritte insgesamt: 41100
```

## Aufgabe

1. Baue ausgehend vom Ordner von `starter.py` den Pfad zu `data/steps.csv` und speichere ihn in `data_path`.
2. Öffne die CSV-Datei über `data_path` und erzeuge einen `csv.DictReader`.
3. Durchlaufe die Zeilen direkt mit einem `for`-Loop.
4. `csv.DictReader` liefert die Werte aus dieser CSV-Datei als Strings. Wandle deshalb `steps` und `goal` in jeder Zeile zuerst mit `int(...)` in ganze Zahlen um.
5. Prüfe mit den umgewandelten Zahlen, ob die Schrittzahl mindestens so groß ist wie das Tagesziel.
6. Addiere die umgewandelte Schrittzahl zu `total_steps`.
7. Gib jeden Tag und danach die Gesamtsumme wie im Beispiel aus.

Bearbeite die Daten in dieser Aufgabe direkt. Schreibe noch keine eigenen Funktionen. Hilfe findest du im [CSV-Cheat-Sheet](../csv-cheatsheet-de.md).

## Fertig, wenn

- mit den umgewandelten Zahlen gerechnet wird
- bei Dienstag, Mittwoch und Freitag `True` erscheint
- die Summe `41100` beträgt
- die CSV-Datei nur einmal geöffnet wird

