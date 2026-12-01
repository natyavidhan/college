"""
Helper (not a practical): runs every practical and saves its results in outputs/
  - printed output -> outputs/<practical>.txt
  - plots          -> outputs/<practical>.png  (a second figure gets _2.png)

Run all     : python run_all.py
Run some    : python run_all.py 03 07      (only the practicals starting with 03 and 07)
"""
import contextlib
import io
import runpy
import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                       # draw plots into files, not windows
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore", message=".*non-interactive.*")   # plt.show() with no window

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

scripts = sorted(HERE.glob("[0-9][0-9]_*.py"))
if len(sys.argv) > 1:
    scripts = [s for s in scripts if s.name.startswith(tuple(sys.argv[1:]))]

for script in scripts:
    print("running", script.name, flush=True)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        runpy.run_path(str(script), run_name="__main__")
    (OUT / f"{script.stem}.txt").write_text(f"$ python {script.name}\n\n{buffer.getvalue()}")
    for i, number in enumerate(plt.get_fignums(), start=1):
        name = script.stem if i == 1 else f"{script.stem}_{i}"
        plt.figure(number).savefig(OUT / f"{name}.png", dpi=110, bbox_inches="tight")
    plt.close("all")

print("done - results are in", OUT)
