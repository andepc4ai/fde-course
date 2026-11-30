# Class 5: show where you are and what is in this folder,
# the same things pwd and ls show in the terminal.
from pathlib import Path

here = Path.cwd()
print("You are in:", here)
print("This folder has:")
for item in sorted(here.iterdir()):
    kind = "folder" if item.is_dir() else "file"
    print("  ", kind, "-", item.name)
