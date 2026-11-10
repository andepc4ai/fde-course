# Class 3: check that Python is set up correctly on your laptop.
# Uses only Python's built-in libraries, so nothing extra to install.
import platform
import sys

print("Python version:", platform.python_version())
print("Operating system:", platform.system(), platform.release())
print("Python is installed at:", sys.executable)

if sys.version_info >= (3, 12):
    print("Your Python is new enough for this course.")
else:
    print("Please install a newer Python (3.12 or later) before Class 6.")
