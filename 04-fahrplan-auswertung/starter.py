from pathlib import Path
import csv

path_1=Path(__file__)
base_ord=path_1.parent
data_path= base_ord / "data"/ "connections.csv"
def load_connections(path) :
    with path.open(encoding="utf-8" ,newline="") as files:
        reads =csv.DictReader(files)
        rows = list(reads)
        for row in rows:
            row["delay"] = int(row['delay'])
           
        return rows

def show_connections(connections):
   
   for row in connections:
      
      if row['delay'] ==0:
         row['delay']="ontime"
      else:
         row['delay']=f"{row['delay']} minutes"
      print(f"{row['line']} -> {row['destination']} | {row['departure']} {row['delay']} ") 

def find_delayed(connections):
    delayd = []
    
    for row in connections:
        if row['delay'] > 0:
            delayd.append(row)

    return delayd   

def calculate_total_delay(connections):
     total_de=0
     for row in connections:
       total =int(row['delay'])
       total_de += total
     return total_de

loads = load_connections(data_path)
print_total  = calculate_total_delay(loads)

finds = find_delayed(loads)
print("All connections:")
show_connections(loads)
print("Delayed connections:")
show_connections(finds)

print("Total delay:",print_total)
