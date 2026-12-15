
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).parent / "src"
for script in ("analysis.py", "numpy_part.py", "charts.py"):
    print(f"\n===== {script} =====")
    subprocess.run([sys.executable, str(SRC / script)], check=True)
