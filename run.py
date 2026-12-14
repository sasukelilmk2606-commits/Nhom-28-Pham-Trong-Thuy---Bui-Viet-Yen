#!/usr/bin/env python3
"""Lệnh tái lập phân tích N28 về ăn sáng và rối loạn tiêu hóa chức năng.

  python run.py setup                 tạo môi trường và cài thư viện
  python run.py data                  chuẩn bị tệp S1 Data của Tran và cs.
  python run.py analysis              chạy ba notebook theo thứ tự
  python run.py analysis cleaning     làm sạch dữ liệu và ghi nhật ký
  python run.py analysis eda          mô tả mẫu, tỷ lệ FGID và biến liên quan
  python run.py analysis inference    Chi-square, logistic, Firth và độ nhạy
  python run.py summary               đọc các kết quả chính từ bảng đã sinh
  python run.py check M4              kiểm tra hồ sơ bằng công cụ của mẫu GitHub
  python run.py report                báo cáo tiến độ theo mẫu GitHub
  python run.py github [--dry-run]    thiết lập kho theo mẫu GitHub
  python run.py export                xuất case study theo mẫu GitHub
  python run.py test                  chạy kiểm thử của mẫu GitHub
"""

import csv
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
PY = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
ENV = {**os.environ, "PYTHONUTF8": "1"}
RAW = Path("data/raw/pone.0289123.s002.xlsx")
SOURCE = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0289123.s002"
PROCESSED = (
    Path("data/processed/tran2023_full400.csv"),
    Path("data/processed/tran2023_clean.csv"),
)
TABLES = Path("reports/tables")
NOTEBOOKS = {
    "cleaning": "01_cleaning.ipynb",
    "eda": "02_eda.ipynb",
    "inference": "03_inference.ipynb",
}
STAGE_TABLES = {
    "cleaning": ("t00_cleaning_log.csv", "t00_excluded_records.csv"),
    "eda": ("t01_sample_by_fgid.csv", "t02_prevalence.csv", "t03_confounders_by_breakfast.csv"),
    "inference": (
        "t04_chisquare_2x2.csv", "t05_chisquare_3x2.csv", "t05b_chisquare_3x2_tests.csv",
        "t06_screening.csv", "t07_logistic_main.csv", "t07b_logistic_firth.csv",
        "t08_model_fit.csv", "t08b_hosmer_lemeshow_groups.csv", "t09_sensitivity.csv",
        "t10_or_progression.csv", "t11_gender_strata.csv", "t12_detectable_effect.csv",
    ),
}
TEMPLATE_SCRIPTS = {
    "check": "scripts/check_project.py",
    "report": "scripts/report_status.py",
    "github": "scripts/setup_github.py",
    "export": "scripts/export_case_study.py",
}


def call(*args):
    return subprocess.run([str(arg) for arg in args], cwd=ROOT, env=ENV).returncode


def validate_workbook(path):
    with ZipFile(path) as workbook:
        workbook.getinfo("xl/workbook.xml")


def prepare_data():
    target = ROOT / RAW
    if target.is_file():
        validate_workbook(target)
        print(f"Đã có dữ liệu nguồn: {RAW}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target.parent) as pending:
        temporary = Path(pending) / target.name
        request = Request(SOURCE, headers={"User-Agent": "N28 reproducibility (PLOS S1 Data)"})
        with urlopen(request, timeout=40) as response, temporary.open("wb") as output:
            shutil.copyfileobj(response, output)
        validate_workbook(temporary)
        temporary.replace(target)
    print(f"Đã lưu S1 Data: {RAW}")


def run_notebook(path):
    notebook = json.loads(path.read_text(encoding="utf-8-sig"))
    namespace = {"__name__": "__main__"}
    for number, cell in enumerate(notebook["cells"], 1):
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        exec(compile(source, f"{path.name} (ô {number})", "exec"), namespace)


def run_analysis(stage):
    if PY.exists() and Path(sys.prefix).resolve() != VENV.resolve():
        return call(PY, __file__, "analysis", *([stage] if stage else []))
    dependencies = ("numpy", "pandas", "scipy", "openpyxl")
    missing = [name for name in dependencies if importlib.util.find_spec(name) is None]
    if missing:
        raise ValueError(f"Thiếu thư viện: {', '.join(missing)}. Chạy python run.py setup.")

    steps = (stage,) if stage else tuple(NOTEBOOKS)
    for step in steps:
        if not (ROOT / "notebooks" / NOTEBOOKS[step]).is_file():
            raise ValueError(f"Thiếu notebook N28: notebooks/{NOTEBOOKS[step]}")
    if "cleaning" in steps:
        prepare_data()
        inputs = (RAW,)
    else:
        inputs = PROCESSED
        if any(not (ROOT / path).is_file() for path in inputs):
            raise ValueError("Chưa có dữ liệu đã xử lý. Chạy python run.py analysis cleaning.")

    with TemporaryDirectory(prefix=".n28-", dir=ROOT) as working:
        staging = Path(working)
        (staging / TABLES).mkdir(parents=True)
        for relative in inputs:
            destination = staging / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, destination)
        try:
            os.chdir(staging)
            for step in steps:
                print(f"Đang chạy {NOTEBOOKS[step]} ...", flush=True)
                run_notebook(ROOT / "notebooks" / NOTEBOOKS[step])
        finally:
            os.chdir(ROOT)
        output = [TABLES / name for step in steps for name in STAGE_TABLES[step]]
        if "cleaning" in steps:
            output.extend(PROCESSED)
        missing_output = [path.as_posix() for path in output if not (staging / path).is_file()]
        if missing_output:
            raise ValueError(f"Notebook chưa sinh bảng N28: {', '.join(missing_output)}")
        for relative in output:
            destination = ROOT / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            (staging / relative).replace(destination)
    print(f"Hoàn tất. Bảng kết quả: {TABLES.as_posix()}/")
    return 0


def read_table(name):
    path = ROOT / TABLES / name
    if not path.is_file():
        raise ValueError(f"Thiếu {path.relative_to(ROOT)}. Chạy python run.py analysis.")
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def print_summary():
    chi = read_table("t04_chisquare_2x2.csv")[0]
    total = sum(int(chi[key]) for key in ("daily_no", "daily_fgid", "notdaily_no", "notdaily_fgid"))
    cases = int(chi["daily_fgid"]) + int(chi["notdaily_fgid"])
    print(f"Mẫu phân tích: {total}, có FGID: {cases}.")
    print(f"FGID theo nhóm ăn sáng hằng ngày: {float(chi['pct_fgid_daily']):.1f}%.")
    print(f"FGID theo nhóm không hằng ngày: {float(chi['pct_fgid_notdaily']):.1f}%.")
    print(f"Pearson Chi-square({chi['df']}): {float(chi['chi2']):.3f}, p = {float(chi['p']):.3f}.")
    estimates = {
        "Logistic": "t07_logistic_main.csv",
        "Firth": "t07b_logistic_firth.csv",
    }
    for label, name in estimates.items():
        estimate = next(row for row in read_table(name) if row["variable"] == "BF")
        odds, lower, upper = (float(estimate[key]) for key in ("OR", "lo", "hi"))
        print(f"{label}, ăn sáng không hằng ngày: OR {odds:.2f} (KTC 95% {lower:.2f}–{upper:.2f}).")


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    command, *args = argv or ["help"]
    if command in {"help", "-h", "--help"}:
        print(__doc__)
        return 0
    if sys.version_info < (3, 12):
        print("Cần Python 3.12 trở lên.", file=sys.stderr)
        return 2
    try:
        if command == "setup" and not args:
            if not PY.exists() and call(sys.executable, "-m", "venv", VENV):
                return 1
            return call(PY, "-m", "pip", "install", "-r", "requirements.txt", "openpyxl>=3.1")
        if command == "data" and not args:
            prepare_data()
            return 0
        if command == "analysis" and (not args or len(args) == 1 and args[0] in NOTEBOOKS):
            return run_analysis(args[0] if args else None)
        if command == "summary" and not args:
            print_summary()
            return 0
        if command in TEMPLATE_SCRIPTS:
            path = ROOT / TEMPLATE_SCRIPTS[command]
            if not path.is_file():
                raise ValueError(f"Lệnh {command} cần {TEMPLATE_SCRIPTS[command]} của mẫu GitHub.")
            if command == "check" and args and args[0].upper() in {"M1", "M2", "M3", "M4"}:
                args = ["--milestone", args[0].upper(), *args[1:]]
            interpreter = PY if PY.exists() else sys.executable
            if command == "check" and (not args or "M3" in args or "M4" in args):
                if any(not (ROOT / file).is_file() for file in PROCESSED):
                    status = call(interpreter, __file__, "analysis", "cleaning")
                    if status:
                        return status
            return call(sys.executable if command == "github" else interpreter, path, *args)
        if command == "test":
            if not (ROOT / "tests").is_dir():
                raise ValueError("Lệnh test cần thư mục tests/ của mẫu GitHub.")
            return call(PY if PY.exists() else sys.executable, "-m", "pytest", "-q", "tests", *args)
        raise ValueError(f"Lệnh hoặc tham số không hợp lệ: {' '.join(argv)}. Dùng python run.py --help.")
    except (OSError, ValueError, BadZipFile, KeyError, IndexError, StopIteration) as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
