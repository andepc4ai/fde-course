# Class 36: read a project's requirements.txt and check its pins.
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "requirements.txt").read_text(encoding="utf-8")
pinned, loose = {}, []

for raw in text.splitlines():
    line = raw.split("#")[0].strip()
    if not line:
        continue
    if "==" in line:
        name, version = line.split("==")
        pinned[name.strip()] = version.strip()
    else:
        loose.append(line)

print("Pinned:", pinned)
print("Not pinned:", loose)
print(f"{len(pinned)} of {len(pinned) + len(loose)} packages pinned")
