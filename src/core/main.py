import os
from pathlib import Path
def find_py_files(lookup):
	p_pathlib = Path(lookup)
	return list(p_pathlib.rglob('*.py'))
base = input("Please enter a file or directory to look up ")
x = find_py_files(input(base))
for y in x:
	y = file.relative_to(base_directory)	
	print(y) 

