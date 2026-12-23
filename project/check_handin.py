"""Looks at your project before you hand it in. Run it in a cell of a notebook in the same folder: !python check_handin.py
It needs nothing but Python. The site checks more than this, but these are the faults that happen most often."""

import csv
import json
import re
from pathlib import Path

FILES = ["models.ipynb", "report.md", "losses.csv", "results.json"]
REFERENCE = {0: (428.8692, 0.6931), 1: (275.4448, 0.6497), 10: (8.2076, 0.5071), 100: (3.3404, 0.4632), 1000: (3.3404, 0.4631)}
notes = []

for name in FILES:
    if not Path(name).is_file():
        notes.append(f"{name} is missing in this folder")

path = Path("models.ipynb")
if path.is_file():
    size = path.stat().st_size
    print(f"models.ipynb has {size:,} bytes. The limit is 200,000.")
    if size > 200_000:
        notes.append("the notebook is too large: set a smaller figure.dpi in the first cell, and run it again")
    code = [cell for cell in json.loads(path.read_text(encoding="utf-8"))["cells"] if cell["cell_type"] == "code" and "".join(cell["source"]).strip()]
    outputs = [output for cell in code for output in cell["outputs"]]
    charts = sum("image/png" in output.get("data", {}) for output in outputs)
    print(f"{len(code)} cells with code, {charts} charts")
    if [cell["execution_count"] for cell in code] != list(range(1, len(code) + 1)):
        notes.append("the cells were not run from top to bottom: choose Restart Kernel and Run All Cells, wait, and save")
    if any(output["output_type"] == "error" for output in outputs):
        notes.append("a cell shows an error")
    if charts < 3:
        notes.append("there are fewer than 3 charts")

if Path("losses.csv").is_file():
    with open("losses.csv", encoding="utf-8") as file:
        losses = {row["step"]: (row["linear"], row["logistic"]) for row in csv.DictReader(file)}
    print(f"losses.csv has {len(losses):,} rows. It should have 1,001.")
    for step, right in REFERENCE.items():
        found = losses.get(str(step))
        if not found or any(abs(float(one or "nan") - other) > 0.001 or not one for one, other in zip(found, right)):
            notes.append(f"the losses at step {step} are {found}, and they should be {right}")
            break

if Path("results.json").is_file():
    parts = json.loads(Path("results.json").read_text(encoding="utf-8"))
    empty = [f"{part}: {name}" for part, values in parts.items() for name, value in values.items() if value in (None, "", [])]
    if empty:
        notes.append("results.json is still empty at " + ", ".join(empty))

if Path("report.md").is_file():
    text = re.sub(r"```.*?```|\$\$.*?\$\$", " ", Path("report.md").read_text(encoding="utf-8"), flags=re.S)
    lines = [re.sub(r"\$[^$]+\$", " ", line) for line in text.splitlines() if not line.startswith("|")]
    count = len([word for word in " ".join(lines).split() if re.search(r"\w", word)])
    print(f"report.md has about {count} words. It should have 600 to 900, without formulas, tables and code.")
    if not 600 <= count <= 900:
        notes.append("the length of the report")

print("\n".join("- " + note for note in notes) if notes else "Nothing found. Now read your report once more, aloud.")
