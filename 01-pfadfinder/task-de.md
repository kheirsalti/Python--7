# Pfadfinder 
 
## Ziel 
 
Baue mit `Path` verlässliche Pfade zu einem Ordner und zu zwei Dateien. Arbeite direkt in `starter.py`. 
 
## Erwartete Ausgabe 
 
Der Anfang deiner Pfade hängt davon ab, wo du das Repository gespeichert hast. Die letzten Zeilen sollen so aussehen: 
 
```text
Datenordner vorhanden: True
Tagesnotiz vorhanden: True
Archiv vorhanden: False
```

## Aufgabe

1. Ermittle mit `Path(__file__).parent` den Ordner von `starter.py` und speichere ihn in `base_dir`.
2. Erzeuge aus `base_dir` den Pfad zum Ordner `data`.
3. Erzeuge aus diesem Pfad den Pfad zu `tagesnotiz.txt`.
4. Erzeuge außerdem einen Pfad zu `archiv.txt`. Diese Datei soll nicht angelegt werden.
5. Gib alle drei vollständigen Pfade aus.
6. Prüfe danach jeden Pfad mit `.exists()` und baue die erwartete Ausgabe nach.
7. Starte dein Programm im Aufgabenordner mit `python3 starter.py` und aus dem Hauptordner mit diesem Befehl.

```bash
python3 01-pfadfinder/starter.py
```

Verwende keine fest eingetragenen absoluten Pfade.

## Hilfe zu `.exists()`

Rufe `.exists()` direkt auf einem `Path`-Objekt auf. Die Methode gibt `True` zurück, wenn die Datei oder der Ordner vorhanden ist, und sonst `False`.

```python
beispielpfad = base_dir / "beispiel.txt"
print(beispielpfad.exists())
```

## Fertig, wenn

- alle Pfade mit `/` aus `base_dir` aufgebaut werden
- Ordner und Tagesnotiz als vorhanden erkannt werden
- das fehlende Archiv `False` ergibt
- das Programm aus verschiedenen Ordnern gestartet werden kann

