from pathlib import Path
import csv

path_1=Path(__file__)
base_ord=path_1.parent
data_path= base_ord / "data"/ "programm.csv"


with data_path.open(encoding="utf-8",newline="") as csv_file:
    
    reader = csv.DictReader(csv_file)
    print("Festival programme:")
    for row in reader:
        print(f"{row['start']} | {row['artist']} | {row['stage']} | {row['genre']}")
    
