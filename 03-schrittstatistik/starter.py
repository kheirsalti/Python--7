from pathlib import Path
import csv

path_1=Path(__file__)
base_ord=path_1.parent
data_path= base_ord / "data"/ "steps.csv"

with data_path.open(encoding="utf-8",newline="") as csv_file:
    
    reader = csv.DictReader(csv_file)
    total_steps=0
    for row in reader:
      ste=int(row['steps'])
      gl=int(row['goal'])
      total_steps += ste
      if ste >= gl :
        resh= True
      else:
        resh= False   
      print(f"{row['day']} | {row['steps']} of {row['goal']} | Goal reached: ",resh)

print("Total steps : " ,total_steps)



