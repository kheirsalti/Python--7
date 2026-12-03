from pathlib import Path

path_1=Path(__file__)

base_ord=path_1.parent
print("Data folder exists:" ,base_ord.exists())
file_pa= base_ord / "data"/ "tagesnotiz.txt"
print("Daily note exists: ",file_pa.exists())
file_pa1= base_ord / "data"/ "archiv.txt"
print("Archive exists:",file_pa1.exists())






