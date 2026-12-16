"""Class 36 hands-on: pip and virtual environments
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: use sys.version_info to print the version
# as one string, like "Python 3.15".

# ---- Your turn 2 ----
# Your turn 2: for "pip", "requests" and "pytest", print
# "<name>: installed" or "<name>: missing" (importlib.metadata).

# ---- Your turn 3 ----
# Your turn 3: print whether the folder demo_env exists,
# and whether demo_env/pyvenv.cfg exists (pathlib).

# ---- Your turn 4 ----
# Your turn 4: predict the output, then run it.
prefix = "C:/shop/.venv"
base = "C:/Python315"
print("venv active:", prefix != base)

# ---- Your turn 5 ----
# Your turn 5: predict the output, then run it.
line = "requests>=2.32"
name, ver = line.split(">=")
print(name.upper(), float(ver) > 2.3)

# ---- Your turn 6 ----
# Your turn 6: reqs = ["pandas==3.1.2", "# test tools", "pytest==9.2.0", ""]
# Build a list of just the package names, skipping
# comments and blank lines.

# ---- Your turn 7 ----
# Your turn 7: old = {"pandas": "3.1.2"}
#   new = {"pandas": "3.1.2", "openpyxl": "3.1.5", "pytest": "9.2.0"}
# Print each package in new that is missing from old.

# ---- Your turn 8 ----
# Your turn 8: this runs, but the output is wrong. Why? Fix it.
lines = ["pandas==3.1.2", "  # test tools", "pytest==9.2.0"]
names = [l.split("==")[0] for l in lines if not l.startswith("#")]
print(names)

# ---- Homework ----
# 1. In a new folder: python -m venv .venv, then activate it
# 2. pip install requests; select .venv in VS Code
# 3. Run a file with import requests; pip freeze > requirements.txt
# 4. Add .venv/ to .gitignore; commit and push
