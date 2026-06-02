import os
import re

from pathlib import Path
def find_py_files(lookup):
	p_pathlib = Path(lookup).resolve()
	return list(p_pathlib.rglob('*.py'))
def load_file(file_path):
	with open(file_path, 'r') as file:
		content = file.read()
		#count =  len(content.splitlines())
	#print(f"\n{count}")		
	return content
	
def main():
	base = (input("Please enter a file or directory to look up: "))
	x = find_py_files(base)
	base_directory = Path(base).resolve()
	if(len(base) == 0):
		print(f".py files found in {base_directory}")
	else:
		print(f"Found {len(x)} .py files in {base}, including the current file. Note that the current file will be excluded from the results.")
	current_file = Path(__file__)
	name = current_file.name
	for y in sorted(x):
		#file = Path(y)
		#base_directory = Path(base).resolve()
		relative = y.relative_to(base_directory)
		if(y.name == name):
			continue
		else:
			z = load_file(y)
			print(f"\n file name for original file {name}...")
			print(f"{relative}" + " (" + f"length of {len(z.splitlines())})")
			issues = detect_eval(z)
			if not issues:
				print("  No issues found.")
			else:
				for issue in issues:
					print(f"  [{issue['severity']}] Line {issue['line_number']}: {issue['message']}")
					print(f"         {issue['code']}")
					print(f"         {issue['description']}")


def detect_eval(content):
    issues = []
    # This pattern catches 'eval(', 'eval  (', but NOT 'reval('
    pattern = r"\beval\s*\(" 
    for i, line in enumerate(content.splitlines(), 1):
        if re.search(pattern, line):
            # Indent this block to be inside the 'if'
            issues.append({
                "line_number": i,
                "message": "Use of eval().",
                "code": line.strip(),
                "severity": "High",
                "description": "Use of eval() can lead to security vulnerabilities if not used carefully."
            })
    return issues

if __name__ == "__main__":
    main()