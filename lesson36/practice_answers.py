"""Class 36 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   Python 3.15
import sys

v = sys.version_info
print(f"Python {v.major}.{v.minor}")

# ---- Your turn 2 ----
# Output:
#   pip: installed
#   requests: missing
#   pytest: missing
from importlib.metadata import version, PackageNotFoundError

for name in ["pip", "requests", "pytest"]:
    try:
        version(name)
        print(name + ": installed")
    except PackageNotFoundError:
        print(name + ": missing")

# ---- Your turn 3 ----
# Output:
#   True True
from pathlib import Path

env = Path("demo_env")
print(env.is_dir(), (env / "pyvenv.cfg").exists())

# ---- Your turn 4 ----
# Output:
#   venv active: True
prefix = "C:/shop/.venv"
base = "C:/Python315"
print("venv active:", prefix != base)

# ---- Your turn 5 ----
# Output:
#   REQUESTS True
line = "requests>=2.32"
name, ver = line.split(">=")
print(name.upper(), float(ver) > 2.3)

# ---- Your turn 6 ----
# Output:
#   ['pandas', 'pytest']
reqs = ["pandas==3.1.2", "# test tools", "pytest==9.2.0", ""]
names = []
for r in reqs:
    r = r.split("#")[0].strip()
    if r:
        names.append(r.split("==")[0])
print(names)

# ---- Your turn 7 ----
# Output:
#   added: openpyxl 3.1.5
#   added: pytest 9.2.0
old = {"pandas": "3.1.2"}
new = {"pandas": "3.1.2", "openpyxl": "3.1.5", "pytest": "9.2.0"}
for name in new:
    if name not in old:
        print("added:", name, new[name])

# ---- Your turn 8 ----
# Output:
#   ['pandas', 'pytest']
lines = ["pandas==3.1.2", "  # test tools", "pytest==9.2.0"]
keep = [l for l in lines if not l.strip().startswith("#")]
names = [l.split("==")[0] for l in keep]
print(names)
