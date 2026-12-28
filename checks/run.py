"""Run the finite checks from any working directory with no external packages."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable Python assertions.")

here = Path(__file__).resolve().parent
for command in (
    ["examples.py"],
    ["gap.py"],
    ["check.py"],
    ["records/skip.py"],
    ["vertices/strict.py", "100"],
    ["vertices/exception_check.py", "99"],
    ["transfers.py"],
    ["phase-endpoints.py"],
    ["phase-factors.py"],
    ["phase-rows.py"],
    ["phase-stability.py"],

):
    print("===", *command, "===", flush=True)
    subprocess.run([sys.executable, "-I", "-B", "-S", *command], cwd=here, check=True)
print("All checks passed.")
