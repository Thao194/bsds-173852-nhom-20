"""CLI kiểm tra cấu trúc dự án và thực thi pipeline tái lập cho BSDS Nhóm 20."""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REQUIRED_DIRS = [
    "docs",
    "data",
    "notebooks",
    "prompts",
    "claims",
    "reports",
    "releases",
]

REQUIRED_DOCS = [
    "docs/01_CLINICAL_QUESTION_TEMPLATE.md",
    "docs/02_DATA_AUDIT_TEMPLATE.md",
    "docs/03_LITERATURE_REVIEW_TEMPLATE.md",
    "docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md",
    "docs/05_STATISTICAL_ANALYSIS_PLAN.md",
    "docs/06_MODEL_EVALUATION_TEMPLATE.md",
    "docs/07_ETHICAL_REVIEW_TEMPLATE.md",
    "docs/08_PROJECT_REFLECTION_TEMPLATE.md",
    "docs/AI_USAGE_DECLARATION.md",
]

NOTEBOOKS = [
    "notebooks/01_cleaning.ipynb",
    "notebooks/02_eda.ipynb",
    "notebooks/03_inference.ipynb",
]

PLACEHOLDER_RE = re.compile(r"\[ĐIỀN\s+[^\]]+\]")

# Dự án một thành viên: cho phép author và reviewer trùng nhau (tự rà soát).
# Quy ước này khớp với claims/README.md; giảng viên vẫn kiểm tra độc lập.
ALLOW_SELF_REVIEW = True


def check_project() -> int:
    """Kiểm tra cấu trúc thư mục, tài liệu, từ điển dữ liệu và dữ liệu sạch."""
    errors: list[str] = []
    warnings: list[str] = []
    self_review_claims: list[str] = []

    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            errors.append(f"Thiếu thư mục bắt buộc: {d}/")

    readme = ROOT / "README.md"
    if not readme.is_file() or readme.stat().st_size == 0:
        errors.append("README.md bị thiếu hoặc trống.")

    for doc in REQUIRED_DOCS:
        p = ROOT / doc
        if not p.is_file():
            errors.append(f"Thiếu tài liệu thiết kế: {doc}")
            continue
        text = p.read_text(encoding="utf-8")
        if PLACEHOLDER_RE.search(text):
            errors.append(f"Còn mục chưa điền ([ĐIỀN ...]) trong {doc}")

    proc_csv = ROOT / "data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv"
    dict_csv = ROOT / "data/data_dictionary.csv"
    if not proc_csv.is_file():
        errors.append(f"Thiếu dữ liệu sạch: {proc_csv.relative_to(ROOT)}")
    if not dict_csv.is_file():
        errors.append("Thiếu data/data_dictionary.csv")

    if proc_csv.is_file() and dict_csv.is_file():
        with proc_csv.open(encoding="utf-8-sig", newline="") as f:
            reader = list(csv.reader(f))
        if len(reader) < 2:
            errors.append("Tệp dữ liệu sạch không có dữ liệu.")
        else:
            csv_cols = reader[0]
            n_rows = len(reader) - 1
            if n_rows != 250:
                warnings.append(f"Số dòng dữ liệu sạch là {n_rows} (kỳ vọng 250).")
            with dict_csv.open(encoding="utf-8-sig", newline="") as f:
                dict_rows = list(csv.DictReader(f))
            dict_cols = [r["column"] for r in dict_rows]
            if set(csv_cols) != set(dict_cols):
                missing_in_dict = sorted(set(csv_cols) - set(dict_cols))
                extra_in_dict = sorted(set(dict_cols) - set(csv_cols))
                errors.append(
                    f"Từ điển dữ liệu không khớp tên cột CSV. "
                    f"Thiếu: {missing_in_dict}; Thừa: {extra_in_dict}"
                )

    for nb in NOTEBOOKS:
        if not (ROOT / nb).is_file():
            errors.append(f"Thiếu notebook: {nb}")

    claim_csv = ROOT / "claims/claim_register.csv"
    if not claim_csv.is_file():
        errors.append("Thiếu tệp claims/claim_register.csv theo quy định trong claims/README.md.")
    else:
        with claim_csv.open(encoding="utf-8-sig", newline="") as f:
            claim_rows = list(csv.DictReader(f))
        expected_cols = [
            "claim_id",
            "claim",
            "evidence_path",
            "effect_or_ci_or_level",
            "p_value",
            "author",
            "reviewer",
        ]
        if not claim_rows:
            errors.append("claims/claim_register.csv chưa có dòng tuyên bố nào.")
        elif list(claim_rows[0].keys()) != expected_cols:
            errors.append(f"Cột của claims/claim_register.csv không khớp chuẩn: {expected_cols}")
        else:
            for row in claim_rows:
                cid = row.get("claim_id", "?")
                if not row.get("effect_or_ci_or_level", "").strip():
                    errors.append(f"Claim {cid} thiếu cột bắt buộc effect_or_ci_or_level.")
                author = row.get("author", "").strip()
                reviewer = row.get("reviewer", "").strip()
                if not author or not reviewer:
                    errors.append(f"Claim {cid} thiếu author hoặc reviewer.")
                elif author == reviewer:
                    if ALLOW_SELF_REVIEW:
                        self_review_claims.append(cid)
                    else:
                        errors.append(f"Claim {cid} có author và reviewer trùng nhau.")
            if self_review_claims:
                warnings.append(
                    f"{len(self_review_claims)} claim dùng cùng author/reviewer "
                    f"({', '.join(self_review_claims)}): chấp nhận tự rà soát "
                    "cho dự án một thành viên."
                )

    prompt_log = ROOT / "prompts/PROMPT_LOG.md"
    if not prompt_log.is_file() or prompt_log.stat().st_size == 0:
        errors.append("Thiếu hoặc trống prompts/PROMPT_LOG.md.")

    raw_csv = ROOT / "data/raw/Anenberg_NS_2019_supplemental_data.csv"
    if not raw_csv.is_file():
        warnings.append(
            "Không tìm thấy data/raw/Anenberg_NS_2019_supplemental_data.csv "
            "(cần đặt tệp thô cục bộ nếu chạy lại 01_cleaning.ipynb)."
        )

    if warnings:
        print("[CẢNH BÁO]")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print("[CHƯA ĐẠT]")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("[ĐẠT] Toàn bộ kiểm tra cấu trúc, tài liệu và khớp cột dữ liệu đều hợp lệ.")
    return 0


def run_notebooks() -> int:
    """Thực thi tuần tự 3 notebook từ đầu đến cuối bằng nbconvert."""
    for nb in NOTEBOOKS:
        nb_path = ROOT / nb
        print(f"Đang chạy {nb} ...")
        cmd = [
            sys.executable,
            "-m",
            "jupyter",
            "nbconvert",
            "--to",
            "notebook",
            "--execute",
            "--inplace",
            str(nb_path),
        ]
        res = subprocess.run(cmd, cwd=str(ROOT / "notebooks"))
        if res.returncode != 0:
            print(f"Lỗi khi chạy {nb}")
            return res.returncode
    print("Đã chạy hoàn tất 3 notebook.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="BSDS Project Runner")
    parser.add_argument("action", choices=["check", "run"], help="Hành động cần chạy")
    args = parser.parse_args()
    if args.action == "check":
        return check_project()
    return run_notebooks()


if __name__ == "__main__":
    raise SystemExit(main())
