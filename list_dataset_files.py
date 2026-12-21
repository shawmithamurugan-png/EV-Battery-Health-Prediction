from pathlib import Path

folder = Path("dataset")

files = sorted(folder.glob("*.xlsx"))

print("Total Excel files:", len(files))

print("\nAvailable Excel files:")

for file in files:
    print(file.name)