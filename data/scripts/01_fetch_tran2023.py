from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parents[2]
run_path(str(root / "run.py"))["prepare_data"]()
