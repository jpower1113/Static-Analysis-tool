import os
from pathlib import Path
def find_py_files(lookup):
	p_pathlib = Path(lookup).resolve()
	return list(p_pathlib.rglob('*.py'))
base = (input("Please enter a file or directory to look up: "))
x = find_py_files(base)
print(f"Found {len(x)} .py files in {base}")
for y in x:
	file = Path(y)
	base_directory = Path(base).resolve()
	y = file.relative_to(base_directory)	
	print(y) 
