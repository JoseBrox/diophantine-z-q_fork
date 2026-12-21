"""Compare exact reduction data with the committed receipt."""
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
run = subprocess.run(
    [sys.executable, "-I", "-S", "-B", str(here / "check_reductions.py")],
    cwd=here, check=True, stdout=subprocess.PIPE,
)
if run.stdout != (here / "receipt.txt").read_bytes():
    raise SystemExit("finite reduction replay does not match receipt.txt")
print("finite reduction receipt verified")
