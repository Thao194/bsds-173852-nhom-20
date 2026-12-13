# Nhật ký phát triển dự án theo lịch sử commit

> **Mục đích:** dựng lại quá trình hình thành dự án `bsds-173852-nhom-20` từ 25 commit hiện có trên nhánh `main`, để ôn lại và kiểm chứng code.
>
> **Phạm vi:** 1 commit nền, 17 commit nội dung thuộc 7 nhánh tính năng, 7 merge commit của PR #1–#7. Tài liệu chỉ bám lịch sử hiện tại; các PR tài liệu #8–#10 đã bị loại khỏi `main` và không thuộc phạm vi mô tả.
>
> **Nguyên tắc:** không bịa code, không bịa kết quả. Các con số, hash và tên tệp đều lấy từ git hoặc từ output đã lưu trong notebook. Những điểm chưa khớp được ghi rõ ở mục 5.
>
> **Trạng thái tệp:** tài liệu này chỉ được tạo cục bộ để ôn và kiểm chứng, không commit và không push.

---

## 0. Tóm tắt nhanh

### 0.1. Ảnh chụp lịch sử

| Hạng mục | Giá trị |
|---|---|
| Nhánh chính | `main` |
| Commit hiện tại | `a4eff3a` — `Merge pull request #7 from docs/reporting-release` |
| Tổng số commit | 25 |
| Commit nền | 1 (`7003cdc`) |
| Commit tính năng | 17 |
| Merge commit | 7 (`c42de94` → `a4eff3a`) |
| Số nhánh tính năng | 7 |
| Số PR đã merge vào `main` | 7 (PR #1–#7) |
| Notebook | 3 (`01_cleaning`, `02_eda`, `03_inference`) |
| Hình kết quả | 5 PNG trong `reports/figures/` |

### 0.2. Ba chặng thời gian

| Chặng | Thời gian trong commit | Nội dung |
|---|---|---|
| Chặng 1 | 12/12/2026, 19:00–22:00 | Khung repo, câu hỏi nghiên cứu, dữ liệu, runner, notebook EDA |
| Chặng 2 | 13/12/2026, 18:49–21:09 | Hình EDA, suy luận thống kê, đạo đức, bằng chứng, báo cáo |
| Chặng 3 | 13/12/2026, 22:00:24–22:02:35 | Tích hợp 7 PR vào `main` bằng merge commit |

> **Lưu ý về thời gian:** commit `7665c00` (notebook EDA) mang mốc `12/12/2026 22:00`, muộn hơn các mốc còn lại của ngày 12/12 (19:00–21:40); phiên merge diễn ra lúc `22:00–22:02` ngày 13/12. Đây là timestamp hiện có trong git, không được làm tròn hay chỉnh lại trong tài liệu này.

---

## 1. Bảng tổng quan 25 commit

### 1.1. 18 commit nội dung (commit nền + 17 commit tính năng)

| # | Hash | Thời gian | Nhánh / PR | Nội dung | Tệp chính |
|---:|---|---|---|---|---|
| 1 | `7003cdc` | 12/12 19:00 | `main` | `chore: initialize repository structure` | 4 tệp `.gitkeep` |
| 2 | `543c17b` | 12/12 19:20 | `docs/research-protocol` / #1 | `docs: add PECO question and literature review` | `docs/01`, `docs/03` |
| 3 | `a861d38` | 12/12 19:40 | `docs/research-protocol` / #1 | `docs: add statistical analysis plan` | `docs/05` |
| 4 | `61c0653` | 12/12 20:00 | `data/audit-cleaning` / #2 | `data: document provenance and variable dictionary` | `data/manifest.yml`, `data/data_dictionary.csv` |
| 5 | `850ee3c` | 12/12 20:20 | `data/audit-cleaning` / #2 | `docs: add data audit template` | `docs/02` |
| 6 | `b756d02` | 12/12 20:40 | `data/audit-cleaning` / #2 | `feat: add cleaning notebook and processed dataset` | `notebooks/01_cleaning.ipynb`, CSV sạch |
| 7 | `e28922c` | 12/12 21:00 | `build/reproducible-runner` / #3 | `build: add python dependencies and gitignore` | `requirements.txt`, `.gitignore` |
| 8 | `d077497` | 12/12 21:20 | `build/reproducible-runner` / #3 | `feat: add project check and reproducible runner` | `run.py` |
| 9 | `641efa6` | 12/12 21:40 | `build/reproducible-runner` / #3 | `docs: add reproducibility plan` | `docs/04` |
| 10 | `7665c00` | 12/12 22:00 | `analysis/eda` / #4 | `feat: add exploratory data analysis notebook` | `notebooks/02_eda.ipynb` |
| 11 | `32fbae4` | 13/12 18:49 | `analysis/eda` / #4 | `feat: add descriptive EDA figures` | 3 PNG (Hình 1–3) |
| 12 | `5c52bc0` | 13/12 19:09 | `analysis/inference` / #5 | `feat: add inference and bootstrap analysis` | `notebooks/03_inference.ipynb` |
| 13 | `4dc7581` | 13/12 19:29 | `analysis/inference` / #5 | `feat: add regression and diagnostic figures` | 2 PNG (Hình 4–5) |
| 14 | `f4d331f` | 13/12 19:49 | `analysis/inference` / #5 | `docs: add model evaluation template` | `docs/06` |
| 15 | `d16efb0` | 13/12 20:09 | `docs/ethics-evidence` / #6 | `docs: add ethics review and AI usage declaration` | `docs/07`, `docs/08`, `docs/AI_USAGE_DECLARATION.md` |
| 16 | `f37fc11` | 13/12 20:29 | `docs/ethics-evidence` / #6 | `docs: add prompt log and claim register` | `claims/`, `prompts/PROMPT_LOG.md` |
| 17 | `5a9ed11` | 13/12 20:49 | `docs/reporting-release` / #7 | `docs: add README, progress notes and case study` | `README.md`, `reports/progress/`, `reports/case_study/` |
| 18 | `af3a03f` | 13/12 21:09 | `docs/reporting-release` / #7 | `release: prepare v1.0.0 notes` | `releases/README.md`, `releases/v1.0.0.md` |

### 1.2. 7 merge commit

| # | Hash | Thời gian | PR | Nhánh được merge | Commit tip của nhánh |
|---:|---|---|---|---|---|
| 19 | `c42de94` | 13/12 22:00:24 | #1 | `docs/research-protocol` | `a861d38` |
| 20 | `de58f9e` | 13/12 22:00:47 | #2 | `data/audit-cleaning` | `b756d02` |
| 21 | `f581f56` | 13/12 22:01:05 | #3 | `build/reproducible-runner` | `641efa6` |
| 22 | `723fb4b` | 13/12 22:01:24 | #4 | `analysis/eda` | `32fbae4` |
| 23 | `d3d2ec0` | 13/12 22:01:42 | #5 | `analysis/inference` | `f4d331f` |
| 24 | `573401b` | 13/12 22:02:11 | #6 | `docs/ethics-evidence` | `f37fc11` |
| 25 | `a4eff3a` | 13/12 22:02:35 | #7 | `docs/reporting-release` | `af3a03f` |

---

## 2. Diễn biến chi tiết

### Bước 0 — Dựng khung kho lưu trữ

**Commit:** `7003cdc` — 12/12/2026 19:00  
**Message:** `chore: initialize repository structure`

Bước đầu tiên chỉ tạo bốn thư mục rỗng bằng tệp `.gitkeep`:

```text
data/processed/.gitkeep
data/raw/.gitkeep
reports/figures/.gitkeep
reports/slides/.gitkeep
```

Mục đích là khóa cấu trúc thư mục trên Git trước khi thêm nội dung. Ở thời điểm này chưa có `README.md`, chưa có tài liệu, dữ liệu hay notebook.

**Kiểm chứng:**

```bash
git show 7003cdc --stat
```

**Kết quả:** 4 tệp được thêm, mỗi tệp 1 dòng. Đây là commit nền duy nhất không thuộc PR nào.

---

### Giai đoạn 1 — PR #1: Câu hỏi nghiên cứu và kế hoạch phân tích

**Nhánh:** `docs/research-protocol`  
**Base:** `7003cdc`  
**Tip:** `a861d38`  
**Commit riêng:** `543c17b`, `a861d38`  
**Merge:** `c42de94` (PR #1)

#### `543c17b` — 12/12/2026 19:20

**Message:** `docs: add PECO question and literature review`  
**Tệp:** `docs/01_CLINICAL_QUESTION_TEMPLATE.md` (54 dòng), `docs/03_LITERATURE_REVIEW_TEMPLATE.md` (37 dòng)

Đây là bước chốt đề tài trước khi chạm vào dữ liệu. Tài liệu `docs/01` xác định:

- Quần thể: 250 khu vực đô thị toàn cầu, lát cắt năm 2016.
- Phơi nhiễm: nồng độ PM2.5 trung bình năm (`pm25_ugm3`), quy đổi `pm25_per10`.
- Kết cục chính: tỉ suất tử vong ung thư phổi quy cho PM2.5 trên 100.000 dân (`lc_rate_100k`).
- Kết cục phụ: số ca tử vong (`lc_deaths`) và tỷ trọng `pct_lc`.

Câu hỏi nghiên cứu được viết trong `docs/01`:

```text
Trong số N = 250 khu vực đô thị toàn cầu năm 2016, ước lượng khoảng tin cậy 95%
của tỉ suất tử vong sớm do ung thư phổi quy cho PM2.5 (lc_rate_100k) là bao nhiêu,
và mức tăng thêm mỗi 10 ug/m3 nồng độ PM2.5 (pm25_per10) liên kết như thế nào
(kèm khoảng tin cậy 95%) với tỉ suất tử vong này khi xét trên toàn cầu cũng như
phân tầng theo 7 siêu vùng GBD?
```

`docs/03` ghi lại chiến lược tìm kiếm y văn:

- Cơ sở dữ liệu: PubMed/MEDLINE, PMC, Google Scholar, ScienceDirect, Figshare.
- Sàng lọc sơ bộ 30 bài, chọn 5 nghiên cứu định lượng cốt lõi.
- Kiểm chứng thủ công tác giả, năm, DOI và số liệu gốc.
- Ghi nhận 2 DOI từng bị nhầm và đã sửa: Cui et al. (2015) và Guo et al. (2020).

**Điểm đáng chú ý:** `docs/01` và `docs/03` được tạo trong cùng một commit, dù các tài liệu `02`, `04`–`08` còn để sau. Điều này cho thấy tài liệu được gom theo nhóm chủ đề, không theo thứ tự số tệp.

#### `a861d38` — 12/12/2026 19:40

**Message:** `docs: add statistical analysis plan`  
**Tệp:** `docs/05_STATISTICAL_ANALYSIS_PLAN.md` (46 dòng)

Tài liệu SAP chốt trước các phân tích chính:

- Khoảng tin cậy 95% cho trung bình bằng phân phối Student-t.
- Hồi quy OLS đơn biến `lc_rate_100k ~ pm25_per10`.
- Hồi quy đa biến điều chỉnh theo 7 siêu vùng GBD.
- Bootstrap phi tham số `B = 1.000` để đối chiếu SPSS và `B = 10.000` để kiểm tra hội tụ, `SEED = 42`.
- Sai số chuẩn vững HC3 khi phương sai phần dư không đồng nhất.
- Phân tích độ nhạy: loại ngoại lai theo IQR và loại điểm ảnh hưởng theo Cook's distance `> 4/N`.
- Hậu kiểm theo cặp giữa 7 siêu vùng dùng Holm–Bonferroni.

Đoạn mô tả phương pháp chính:

```text
- Ước lượng khoảng tin cậy 95% theo phân phối Student-t:
  x_bar ± t(0.025, df) * SE
- Hồi quy tuyến tính OLS cho lc_rate_100k theo pm25_per10.
- Khi dữ liệu lệch mạnh hoặc có ngoại lai: Bootstrap phi tham số
  (B = 1.000 đối chiếu SPSS; B = 10.000 kiểm tra hội tụ).
- Khi vi phạm phương sai đồng nhất: sai số chuẩn vững HC3.
```

**Kiểm chứng:**

```bash
git show 543c17b --stat
git show a861d38 --stat
git diff 7003cdc..a861d38 -- docs/01_CLINICAL_QUESTION_TEMPLATE.md
```

**Kết quả:** bộ câu hỏi PECO, tổng quan y văn và SAP có trước khi phân tích. Đây là “hợp đồng phương pháp” để các notebook sau bám theo.

---

### Giai đoạn 2 — PR #2: Kiểm toán và làm sạch dữ liệu

**Nhánh:** `data/audit-cleaning`  
**Base:** `a861d38`  
**Tip:** `b756d02`  
**Commit riêng:** `61c0653`, `850ee3c`, `b756d02`  
**Merge:** `de58f9e` (PR #2)

#### `61c0653` — 12/12/2026 20:00

**Message:** `data: document provenance and variable dictionary`  
**Tệp:** `data/manifest.yml` (6 dòng), `data/data_dictionary.csv` (22 biến + header)

Manifest khai báo nguồn dữ liệu:

```yaml
datasets:
  - file: data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv
    source: "https://doi.org/10.6084/m9.figshare.7871747"
    license: "CC BY 4.0"
    redistributable: true
    synthetic: false
```

Từ điển dữ liệu có 22 dòng biến, mỗi dòng gồm:

```text
file,column,description,type,unit,valid_range
```

Ví dụ:

```csv
...csv,city_id,Ma dinh danh duy nhat cua tung khu vuc do thi trong bo du lieu,integer,id,1..250
...csv,pm25_ugm3,Nong do bui min PM2.5 trung binh nam co trong so dan so,float,ug/m3,> 0
...csv,lc_rate_100k,Ti suat tu vong ung thu phoi do PM2.5 tren 100.000 dan,float,deaths/100k,>= 0
```

**Vai trò:** từ điển là “hợp đồng tên cột” giữa dữ liệu sạch, notebook làm sạch và `run.py check`. Notebook `01` sẽ assert tập cột CSV bằng đúng tập `column` trong từ điển.

#### `850ee3c` — 12/12/2026 20:20

**Message:** `docs: add data audit template`  
**Tệp:** `docs/02_DATA_AUDIT_TEMPLATE.md` (61 dòng)

Tài liệu kiểm toán ghi rõ:

- Dữ liệu thô: 250 bản ghi × 19 biến, khoảng 38,3 KB.
- Dữ liệu sạch: 250 × 22, khoảng 35 KB, có thêm 4 biến dẫn xuất và bỏ cột `cluster`.
- Giấy phép CC BY 4.0; dữ liệu tổng hợp cấp thành phố, không có PII/PHI.
- 0% giá trị khuyết trên cả 4.750 ô dữ liệu thô và 5.500 ô dữ liệu sạch.
- Ngoại lai là biến thiên thật, không xóa khỏi tập chính; chỉ dùng trong phân tích độ nhạy.
- Bốn quy tắc làm sạch: kiểm tra trùng lặp, chuẩn hóa tên biến, đổi `%` sang thập phân, tạo 4 biến dẫn xuất.

#### `b756d02` — 12/12/2026 20:40

**Message:** `feat: add cleaning notebook and processed dataset`  
**Tệp:** `notebooks/01_cleaning.ipynb` (411 dòng), `data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv` (250 dòng dữ liệu + header)

Đây là commit đầu tiên tạo ra sản phẩm dữ liệu thực sự. Notebook 01 thực hiện tuần tự:

1. Đọc `data/raw/Anenberg_NS_2019_supplemental_data.csv`.
2. Assert không có giá trị khuyết và không trùng `(city, country)`.
3. Bỏ cột `cluster`.
4. Đổi tên cột sang chuẩn `snake_case`.
5. Đổi 5 cột phần trăm từ chuỗi `%` sang thập phân `0..1`.
6. Tạo 4 biến dẫn xuất.
7. Đối chiếu tên cột với từ điển.
8. Assert kích thước `(250, 22)` và 0 giá trị khuyết.
9. Ghi CSV sạch.

Đoạn code chính:

```python
df_clean = df_raw.drop(columns=["cluster"]).copy()

rename_map = {
    "id": "city_id",
    "pop.2016": "pop_2016",
    "popw.pm": "pm25_ugm3",
    "pmdeaths": "pm_deaths_total",
    "pmdeaths_2.5prctl": "pm_deaths_low95",
    "pmdeaths_97.5prctl": "pm_deaths_high95",
}
df_clean = df_clean.rename(columns=rename_map)

pct_cols = ["pct_ihd", "pct_stroke", "pct_copd", "pct_lc", "pct_lri"]
for col in pct_cols:
    if df_clean[col].dtype == object:
        df_clean[col] = df_clean[col].astype(str).str.rstrip("%").astype(float) / 100.0

df_clean["pm25_per10"] = df_clean["pm25_ugm3"] / 10.0
df_clean["lc_deaths"] = (df_clean["pm_deaths_total"] * df_clean["pct_lc"]).round(4)
df_clean["lc_rate_100k"] = ((df_clean["lc_deaths"] / df_clean["pop_2016"]) * 100000.0).round(3)
```

Phần kiểm tra cuối notebook:

```python
assert set(df_clean.columns) == set(data_dict["column"]), "Tên cột không khớp data_dictionary.csv!"
assert df_clean.shape == (250, 22), f"Kích thước sai kỳ vọng: {df_clean.shape}"
assert int(df_clean.isna().sum().sum()) == 0, "Tệp sạch không được có giá trị khuyết!"
```

**Kết quả thực tế:** 250 dòng × 22 cột, 0 giá trị khuyết. Header CSV sạch:

```text
city_id,city,country,iso3c,gbd_region,gbd_superregion,lat,lon,pop_2016,
pm25_ugm3,pm25_per10,pm_deaths_total,pm_deaths_low95,pm_deaths_high95,
pct_lc,lc_deaths,lc_rate_100k,pct_copd,pct_ihd,pct_stroke,pct_lri,region_code
```

**Kiểm chứng:**

```bash
git show b756d02 --stat
python -c "import pandas as pd; df=pd.read_csv('data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv'); print(df.shape, int(df.isna().sum().sum()))"
```

---

### Giai đoạn 3 — PR #3: Runner và kế hoạch tái lập

**Nhánh:** `build/reproducible-runner`  
**Base:** `b756d02`  
**Tip:** `641efa6`  
**Commit riêng:** `e28922c`, `d077497`, `641efa6`  
**Merge:** `f581f56` (PR #3)

#### `e28922c` — 12/12/2026 21:00

**Message:** `build: add python dependencies and gitignore`  
**Tệp:** `.gitignore` (24 dòng), `requirements.txt` (12 dòng)

`requirements.txt` khóa các thư viện phân tích:

```text
pandas>=2.0,<3.0
numpy>=1.24,<3.0
scipy>=1.11,<2.0
statsmodels>=0.14,<1.0
matplotlib>=3.7,<4.0
seaborn>=0.12,<1.0
openpyxl>=3.1,<4.0
pyyaml>=6.0,<7.0
jupyter>=1.0,<2.0
nbformat>=5.9,<6.0
nbconvert>=7.0,<8.0
ipykernel>=6.25,<7.0
```

`.gitignore` loại dữ liệu thô khỏi Git nhưng giữ `.gitkeep`:

```text
# Raw dataset kept locally (see docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md)
data/raw/*.csv
data/raw/*.xlsx
!data/raw/.gitkeep
```

**Hệ quả:** người clone repo không có dữ liệu thô; muốn chạy lại notebook 01 phải tải từ Figshare và đặt đúng tên tệp.

#### `d077497` — 12/12/2026 21:20

**Message:** `feat: add project check and reproducible runner`  
**Tệp:** `run.py` (186 dòng)

`run.py` có hai lệnh:

```bash
python run.py check
python run.py run
```

`check` kiểm tra:

- 7 thư mục bắt buộc.
- `README.md` tồn tại và không rỗng.
- 9 tài liệu thiết kế `docs/01`–`08` + `AI_USAGE_DECLARATION.md`.
- Không còn placeholder `[ĐIỀN ...]` trong tài liệu.
- CSV sạch và từ điển dữ liệu tồn tại.
- Số dòng CSV sạch là 250; tên cột CSV khớp từ điển.
- 3 notebook tồn tại.
- `claims/claim_register.csv` đúng cột; mỗi claim có `effect_or_ci_or_level`; `author` khác `reviewer`.
- `prompts/PROMPT_LOG.md` tồn tại và không rỗng.

Đoạn kiểm tra claim:

```python
for row in claim_rows:
    cid = row.get("claim_id", "?")
    if not row.get("effect_or_ci_or_level", "").strip():
        errors.append(f"Claim {cid} thiếu cột bắt buộc effect_or_ci_or_level.")
    if row.get("author", "").strip() == row.get("reviewer", "").strip():
        errors.append(f"Claim {cid} có author và reviewer trùng nhau.")
```

`run` chạy tuần tự 3 notebook bằng `jupyter nbconvert --execute --inplace`:

```python
cmd = [
    sys.executable, "-m", "jupyter", "nbconvert",
    "--to", "notebook", "--execute", "--inplace",
    str(nb_path),
]
res = subprocess.run(cmd, cwd=str(ROOT / "notebooks"))
```

**Điểm cần biết:** `check_project()` không kiểm tra `reports/final_report.md`. Vì vậy, nếu các claim được sửa, `check` có thể báo đạt ngay cả khi báo cáo cuối kỳ vẫn thiếu. Đây là khoảng trống của runner, không phải lỗi dữ liệu.

Tại commit này, `check` chưa thể đạt vì nhiều tài liệu và notebook của các bước sau chưa tồn tại. Điều đó là bình thường trong tiến trình: runner được thêm trước khi có đủ đầu vào.

#### `641efa6` — 12/12/2026 21:40

**Message:** `docs: add reproducibility plan`  
**Tệp:** `docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md` (48 dòng)

Tài liệu chốt trình tự chạy:

```text
1. pip install -r requirements.txt
2. Đặt dữ liệu thô Figshare vào data/raw/
3. Chạy lần lượt 01_cleaning.ipynb -> 02_eda.ipynb -> 03_inference.ipynb
4. Chạy lại python run.py check
```

Các điểm tái lập:

- Python `3.13.17`.
- `SEED = 42` cho các bước lấy mẫu lặp.
- Dữ liệu thô chỉ lưu cục bộ; dữ liệu sạch được đưa lên Git.
- Kết quả đối chiếu SPSS được ghi trong tài liệu.

**Kiểm chứng:**

```bash
python -m py_compile run.py
git show 641efa6 --stat
```

`py_compile` hiện trả về mã 0. Tuy nhiên, `docs/04` có ghi kết quả `[ĐẠT]` và ngày chạy `13/12/2026`, trong khi commit được đặt ngày `12/12/2026`; đây là dấu hiệu tài liệu được hoàn thiện sau và timestamp được đặt lại. Không nên đọc dòng `[ĐẠT]` trong tài liệu lịch sử như trạng thái hiện tại — xem mục 5.

---

### Giai đoạn 4 — PR #4: Phân tích khám phá dữ liệu

**Nhánh:** `analysis/eda`  
**Base:** `641efa6`  
**Tip:** `32fbae4`  
**Commit riêng:** `7665c00`, `32fbae4`  
**Merge:** `723fb4b` (PR #4)

#### `7665c00` — 12/12/2026 22:00

**Message:** `feat: add exploratory data analysis notebook`  
**Tệp:** `notebooks/02_eda.ipynb` (780 dòng)

Notebook 02 tạo hai bảng và ba biểu đồ:

- Bảng 1: thống kê mô tả toàn cầu `N = 250`, gồm mean, SD, 95% CI, median, IQR, skewness, kurtosis, min–max.
- Bảng 2: phân tầng theo 7 siêu vùng GBD.
- Kiểm tra ngoại lai theo IQR.
- Ba boxplot: PM2.5, tỉ suất tử vong, `pct_lc`.

Hàm thống kê mô tả:

```python
def summary_stats(series: pd.Series, pct: bool = False) -> pd.Series:
    n = len(series)
    mean = series.mean()
    sd = series.std(ddof=1)
    se = sd / np.sqrt(n)
    ci_low, ci_high = stats.t.interval(0.95, df=n - 1, loc=mean, scale=se)
    median = series.median()
    q1, q3 = series.quantile(0.25), series.quantile(0.75)
    iqr = q3 - q1
    skew = stats.skew(series, bias=False)
    kurt = stats.kurtosis(series, bias=False)
    ...
```

Vòng lặp vẽ 3 hình:

```python
box_configs = [
    ("pm25_ugm3", "Nồng độ PM2.5 (µg/m³)", "Hình 1...", "Hinh_1_Boxplot_PM25.png"),
    ("lc_rate_100k", "Tỉ suất tử vong (ca/100.000 dân)", "Hình 2...", "Hinh_2_Boxplot_Ti_suat_UTP.png"),
    ("pct_lc", "Tỷ lệ tử vong quy cho PM2.5 (tỷ lệ thập phân)", "Hình 3...", "Hinh_3_Boxplot_Ty_le_pct_lc.png"),
]
```

**Kết quả đã lưu trong notebook:**

| Chỉ số | Mean | SD | 95% CI | Skewness | Min–Max |
|---|---:|---:|---|---:|---|
| `pm25_ugm3` | 44,30 | 43,29 | 38,90 – 49,69 | 2,978 | 5,00 – 365,00 |
| `lc_rate_100k` | 4,14 | 3,91 | 3,65 – 4,63 | 1,209 | 0,13 – 15,15 |
| `pct_lc` | 7,75% | 5,00 | 7,13% – 8,37% | 0,21 | 1,00% – 20,00% |

Phân tầng 7 siêu vùng có cỡ mẫu từ 14 đến 69. PM2.5 cao nhất ở Châu Phi hạ Sahara (`85,13 ± 84,54`), Bắc Phi & Trung Đông (`83,72 ± 73,38`), Nam Á (`81,68 ± 34,16`); thấp nhất ở nhóm thu nhập cao (`13,87 ± 5,99`). Notebook ghi nhận 7 ngoại lai PM2.5 toàn cầu và 26 ngoại lai `lc_rate_100k` theo ngưỡng IQR.

#### `32fbae4` — 13/12/2026 18:49

**Message:** `feat: add descriptive EDA figures`  
**Tệp:** 3 PNG

| Tệp | Kích thước |
|---|---:|
| `reports/figures/Hinh_1_Boxplot_PM25.png` | 46.030 bytes |
| `reports/figures/Hinh_2_Boxplot_Ti_suat_UTP.png` | 45.272 bytes |
| `reports/figures/Hinh_3_Boxplot_Ty_le_pct_lc.png` | 55.435 bytes |

Commit này chỉ thêm ảnh, không sửa code. Ảnh được tạo bởi cell 5 của notebook 02. Đây là bằng chứng trực quan cho Bảng 1–2 và cho các claim C01–C04 sau này.

**Kiểm chứng:**

```bash
git show 32fbae4 --stat
Get-ChildItem reports/figures/Hinh_*.png
git show 7665c00:notebooks/02_eda.ipynb > eda.ipynb
```

---

### Giai đoạn 5 — PR #5: Suy luận thống kê và kiểm chứng độ vững

**Nhánh:** `analysis/inference`  
**Base:** `32fbae4`  
**Tip:** `f4d331f`  
**Commit riêng:** `5c52bc0`, `4dc7581`, `f4d331f`  
**Merge:** `d3d2ec0` (PR #5)

#### `5c52bc0` — 13/12/2026 19:09

**Message:** `feat: add inference and bootstrap analysis`  
**Tệp:** `notebooks/03_inference.ipynb` (625 dòng)

Notebook 03 thực thi SAP:

1. Kruskal–Wallis so sánh 7 siêu vùng + hậu kiểm Holm–Bonferroni.
2. OLS đơn biến `lc_rate_100k ~ pm25_per10`.
3. Chẩn đoán: LOWESS, Q–Q, Shapiro–Wilk, Breusch–Pagan, Cook's distance.
4. Bootstrap `B = 1.000` và `B = 10.000`, `SEED = 42`.
5. Sai số vững HC3.
6. Hồi quy đa biến điều chỉnh theo siêu vùng.
7. Phân tích độ nhạy loại ngoại lai IQR và Cook's D.

Hàm bootstrap:

```python
def run_bootstrap_slope(x_arr, y_arr, n_boot: int, seed: int = 42):
    local_rng = np.random.default_rng(seed)
    n = len(x_arr)
    slopes = np.empty(n_boot)
    intercepts = np.empty(n_boot)
    for i in range(n_boot):
        idx = local_rng.integers(0, n, size=n)
        xb, yb = x_arr[idx], y_arr[idx]
        dx = xb - xb.mean()
        b1 = np.sum(dx * (yb - yb.mean())) / np.sum(dx ** 2)
        b0 = yb.mean() - b1 * xb.mean()
        slopes[i] = b1
        intercepts[i] = b0
    se_b1 = slopes.std(ddof=1)
    ci_perc = np.percentile(slopes, [2.5, 97.5])
    p_boot = 2 * min(np.mean(slopes <= 0), np.mean(slopes >= 0))
    return slopes, se_b1, ci_perc, p_boot
```

Mô hình chính:

```python
X = sm.add_constant(df["pm25_per10"])
y = df["lc_rate_100k"]
ols_model = sm.OLS(y, X).fit()

hc3_model = ols_model.get_robustcov_results(cov_type="HC3")
multi_model = smf.ols(
    "lc_rate_100k ~ pm25_per10 + C(gbd_superregion, Treatment(reference='High-income'))",
    data=df
).fit()
```

**Kết quả đã lưu trong notebook:**

- Kruskal–Wallis: `H = 118.730`, `p = 3.012e-23`.
- OLS: `B1 = 0.171`, `SE = 0.056`, `95% CI = [0.060; 0.282]`, `p = 0.0026`, `R² = 0.036`, `RMSE = 3.833`.
- Chẩn đoán: Shapiro–Wilk `W = 0.8778`, `p = 2.838e-13`; Breusch–Pagan `LM = 68.0198`; 16 điểm Cook's D `> 4/N`.
- Bootstrap `B = 1.000`: `SE = 0.090`, `95% CI = [0.052; 0.412]`, `p_boot = 0.0020`.
- Bootstrap `B = 10.000`: `SE = 0.091`, `95% CI = [0.052; 0.400]`, `p_boot = 0.0010`.
- HC3 đơn biến: `B1 = 0.171`, `SE_HC3 = 0.099`, `95% CI = [-0.023; 0.366]`, `p = 0.0839`.
- Đa biến điều chỉnh siêu vùng: `R² = 0.553`, `R²_adj = 0.540`, `B1 = 0.318`, `SE_HC3 = 0.152`, `95% CI = [0.019; 0.617]`, `p = 0.037`.

#### `4dc7581` — 13/12/2026 19:29

**Message:** `feat: add regression and diagnostic figures`  
**Tệp:** 2 PNG

| Tệp | Kích thước |
|---|---:|
| `reports/figures/Hinh_4_Hoi_quy_PM25.png` | 108.414 bytes |
| `reports/figures/Hinh_5_Chan_doan_gia_dinh.png` | 210.565 bytes |

Hình 4 là scatter + đường hồi quy OLS, nhãn phương trình được sinh động từ mô hình:

```python
b0 = ols_model.params["const"]
b1 = ols_model.params["pm25_per10"]
r2_val = ols_model.rsquared
p_val = ols_model.pvalues["pm25_per10"]
eq_label = f"ŷ = {b0:.3f} + {b1:.3f}x (R² = {r2_val:.3f}; p = {p_val:.3f})"
```

Hình 5 là lưới 4 chẩn đoán: scatter + LOWESS, residuals vs fitted, Q–Q plot, Cook's distance.

#### `f4d331f` — 13/12/2026 19:49

**Message:** `docs: add model evaluation template`  
**Tệp:** `docs/06_MODEL_EVALUATION_TEMPLATE.md` (65 dòng)

Đây là bước “đóng vòng” kết quả vào tài liệu thiết kế. `docs/06` ghi lại:

- Phương trình OLS: `lc_rate_100k = 3,380 + 0,171 * pm25_per10`.
- `R = 0.190`, `R² = 0.036`, `RMSE = 3.833`, `F(1,248) = 9.261`, `p = 0.003`.
- 95% CI của `beta_0` và `beta_1`.
- Bootstrap SPSS `B = 1.000`: `95% CI = [0,055; 0,407]`, `SE = 0,092`.
- Bootstrap Python `B = 10.000`: `95% CI = [0,052; 0,400]`, `SE = 0,091`.
- HC3 đơn biến: `95% CI = [-0,023; 0,366]`, `p = 0,0839`.
- Đa biến điều chỉnh: `B1 = 0,318`, `95% CI = [0,019; 0,617]`, `R² = 0,553`.
- Độ nhạy Cook's D: `B1 = 0,258`, `95% CI = [0,113; 0,403]`, `n = 234`.
- Độ nhạy IQR: `B1 = 0,020`, `95% CI = [-0,106; 0,147]`, `p = 0,7515`, `n = 217`.

**Kiểm chứng:**

```bash
git show 4dc7581 --stat
git show f4d331f -- docs/06_MODEL_EVALUATION_TEMPLATE.md
```

**Kết quả:** toàn bộ chuỗi EDA → OLS → chẩn đoán → Bootstrap → HC3 → độ nhạy đã có code và hình. Đây là phần phân tích chính của dự án.

---

### Giai đoạn 6 — PR #6: Đạo đức, AI và sổ bằng chứng

**Nhánh:** `docs/ethics-evidence`  
**Base:** `f4d331f`  
**Tip:** `f37fc11`  
**Commit riêng:** `d16efb0`, `f37fc11`  
**Merge:** `573401b` (PR #6)

#### `d16efb0` — 13/12/2026 20:09

**Message:** `docs: add ethics review and AI usage declaration`  
**Tệp:** `docs/07_ETHICAL_REVIEW_TEMPLATE.md` (41 dòng), `docs/08_PROJECT_REFLECTION_TEMPLATE.md` (27 dòng), `docs/AI_USAGE_DECLARATION.md` (13 dòng)

Nội dung đạo đức:

- Dữ liệu tổng hợp cấp thành phố, không có PII/PHI; không cần chấp thuận lại.
- Không có nguy cơ tái định danh cá nhân.
- Nêu bất bình đẳng cỡ mẫu giữa các siêu vùng và sai lệch ghi nhận ung thư.
- Kết quả chỉ hỗ trợ hoạch định chính sách, không phải hệ thống chẩn đoán tự động.

Khai báo AI ghi 3 mốc:

| Ngày | Công cụ | Mục đích chính |
|---|---|---|
| 2026-10-04 | Elicit | Gợi ý từ khóa Boolean, tổng hợp phương pháp |
| 2026-10-15 | Google Gemini | Cấu trúc bảng Markdown, thuật ngữ |
| 2026-12-13 | Antigravity AI (Gemini) | Kiểm toán cấu trúc, hỗ trợ pipeline `run.py`, notebook, hồ sơ |

Tài liệu cũng ghi nhận các lỗi đã phát hiện: 2 DOI sai, lệch tên biến `paf_lc`/`pop_2015`, tên tạp chí *Nature Sustainability* thay vì *Scientific Reports*.

#### `f37fc11` — 13/12/2026 20:29

**Message:** `docs: add prompt log and claim register`  
**Tệp:** `claims/CLAIM_REGISTER.md` (14 dòng), `claims/README.md` (12 dòng), `claims/claim_register.csv` (8 claim + header), `prompts/PROMPT_LOG.md` (9 dòng)

`claim_register.csv` có 8 dòng C01–C08, cột:

```text
claim_id,claim,evidence_path,effect_or_ci_or_level,p_value,author,reviewer
```

Ví dụ C01:

```csv
C01,"Nồng độ bụi mịn PM2.5 trung bình năm ... là 44,30 µg/m³ ...",
"notebooks/02_eda.ipynb#bảng-1","Mean = 44.30 µg/m³; SD = 43.30; 95% CI: 38.90 - 49.69 µg/m³",
N/A,Thao.ntp2414577,Thao.ntp2414577
```

**Vấn đề hiện tại:** cả 8 claim đều có `author == reviewer == Thao.ntp2414577`. `run.py check` coi đây là lỗi vì chưa có review độc lập. Đây là lý do chính khiến kiểm tra cuối cùng không đạt.

`prompts/PROMPT_LOG.md` ghi 3 prompt lớn, tương ứng 3 mốc AI ở trên, kèm mục đích, đầu ra và cách kiểm chứng.

**Kiểm chứng:**

```bash
python run.py check
# hoặc trên Windows console:
$env:PYTHONIOENCODING='utf-8'; python run.py check
```

Kết quả hiện tại: 8 lỗi `Claim C01`–`C08` có `author` và `reviewer` trùng nhau.

---

### Giai đoạn 7 — PR #7: Đóng gói báo cáo và phát hành

**Nhánh:** `docs/reporting-release`  
**Base:** `f37fc11`  
**Tip:** `af3a03f`  
**Commit riêng:** `5a9ed11`, `af3a03f`  
**Merge:** `a4eff3a` (PR #7)

#### `5a9ed11` — 13/12/2026 20:49

**Message:** `docs: add README, progress notes and case study`  
**Tệp:** `README.md` (84 dòng), `reports/progress/M1.md`–`M4.md`, `reports/case_study/` (3 tệp)

`README.md` trở thành cửa vào của dự án, gồm 5 mục:

1. Mục tiêu nghiên cứu.
2. Mô tả dữ liệu.
3. Quy trình làm việc.
4. Cài đặt và thực thi.
5. Giới hạn nghiên cứu.

Sơ đồ quy trình trong README:

```text
data/raw/Anenberg_NS_2019_supplemental_data.csv (250 x 19)
   │
   ▼  [notebooks/01_cleaning.ipynb]
data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv (250 x 22)
   │
   ├──▶ [notebooks/02_eda.ipynb]        ──▶ Bảng 1–2, Hình 1–3
   │
   └──▶ [notebooks/03_inference.ipynb]  ──▶ 95% CI, OLS, Bootstrap, HC3, Hình 4–5
```

Báo cáo tiến độ M1–M4 ghi lại các mốc:

- M1: câu hỏi PECO, giả thuyết, khai báo AI.
- M2: kiểm toán dữ liệu, từ điển 22 biến, làm sạch, tổng quan y văn, SAP.
- M3: thống kê mô tả, 95% CI, boxplot, OLS + Bootstrap trên SPSS.
- M4: rà soát chéo, sửa DOI, hoàn thiện hồ sơ, chuẩn bị PR/Release.

**Điểm chưa hoàn thiện:** `reports/case_study/CASE_STUDY.md` vẫn còn các placeholder `[ĐIỀN CASE: ...]`. Đây là mẫu case study, chưa phải case study hoàn chỉnh.

#### `af3a03f` — 13/12/2026 21:09

**Message:** `release: prepare v1.0.0 notes`  
**Tệp:** `releases/README.md` (3 dòng), `releases/v1.0.0.md` (15 dòng)

Ghi chú phát hành tuyên bố:

- Hoàn thiện 7 thư mục chuẩn và README.
- Hoàn thiện 8/8 biểu mẫu, AI declaration, prompt log, claim register và `final_report.md`.
- `py run.py check` trả về `[ĐẠT]`.
- `py run.py run` chạy thành công 3 notebook, xuất 5 hình.

**Đối chiếu hiện trạng:** `reports/final_report.md` không tồn tại trong cây làm việc và không có trong bất kỳ commit nào. `run.py check` hiện trả về `[CHƯA ĐẠT]` do 8 claim trùng reviewer. Vì vậy, các tuyên bố `[ĐẠT]` và `final_report.md` trong release notes chưa khớp với trạng thái hiện tại. Đây là nợ tài liệu cần xử lý trước khi tạo GitHub Release chính thức.

**Kiểm chứng:**

```bash
Test-Path reports/final_report.md
# False

git log --all --oneline -- reports/final_report.md
# không có kết quả

python run.py check
# [CHƯA ĐẠT] + 8 lỗi claim
```

---

### Giai đoạn 8 — Tích hợp 7 PR vào `main`

Sau khi 7 nhánh hoàn tất, các PR được merge liên tiếp trong khoảng **2 phút 11 giây**:

| Thứ tự | PR | Nhánh | Merge commit | Thời điểm |
|---:|---:|---|---|---|
| 1 | #1 | `docs/research-protocol` | `c42de94` | 13/12 22:00:24 |
| 2 | #2 | `data/audit-cleaning` | `de58f9e` | 13/12 22:00:47 |
| 3 | #3 | `build/reproducible-runner` | `f581f56` | 13/12 22:01:05 |
| 4 | #4 | `analysis/eda` | `723fb4b` | 13/12 22:01:24 |
| 5 | #5 | `analysis/inference` | `d3d2ec0` | 13/12 22:01:42 |
| 6 | #6 | `docs/ethics-evidence` | `573401b` | 13/12 22:02:11 |
| 7 | #7 | `docs/reporting-release` | `a4eff3a` | 13/12 22:02:35 |

#### Vì sao `git log main` thấy toàn bộ commit?

Các nhánh được tạo **nối tiếp** nhau: nhánh sau lấy tip của nhánh trước làm base. Khi merge bằng merge commit (không squash), toàn bộ commit của nhánh trở thành tổ tiên của `main`.

Ví dụ:

```bash
# PR #1 chỉ có 2 commit riêng
git log --oneline 7003cdc..a861d38
# 543c17b docs: add PECO question and literature review
# a861d38 docs: add statistical analysis plan

# PR #6 có 2 commit riêng, nhưng lịch sử nhánh chứa cả PR #1–#5
git log --oneline f4d331f..f37fc11
# d16efb0 docs: add ethics review and AI usage declaration
# f37fc11 docs: add prompt log and claim register
```

Vì vậy, `main` có 25 commit, nhưng mỗi PR chỉ đóng góp một phần nhỏ:

- 1 commit nền.
- 17 commit nội dung.
- 7 merge commit.

Muốn `main` chỉ có một commit cho mỗi PR thì phải dùng squash merge; lịch sử hiện tại dùng merge commit nên giữ nguyên toàn bộ commit.

---

## 3. Bảng nhánh, commit riêng và PR

| Nhánh | Base | Tip | Commit riêng | PR | Merge commit |
|---|---|---|---|---|---|
| `docs/research-protocol` | `7003cdc` | `a861d38` | `543c17b`, `a861d38` | #1 | `c42de94` |
| `data/audit-cleaning` | `a861d38` | `b756d02` | `61c0653`, `850ee3c`, `b756d02` | #2 | `de58f9e` |
| `build/reproducible-runner` | `b756d02` | `641efa6` | `e28922c`, `d077497`, `641efa6` | #3 | `f581f56` |
| `analysis/eda` | `641efa6` | `32fbae4` | `7665c00`, `32fbae4` | #4 | `723fb4b` |
| `analysis/inference` | `32fbae4` | `f4d331f` | `5c52bc0`, `4dc7581`, `f4d331f` | #5 | `d3d2ec0` |
| `docs/ethics-evidence` | `f4d331f` | `f37fc11` | `d16efb0`, `f37fc11` | #6 | `573401b` |
| `docs/reporting-release` | `f37fc11` | `af3a03f` | `5a9ed11`, `af3a03f` | #7 | `a4eff3a` |

**Cách đọc bảng:**

- “Base” là commit mà nhánh được tạo ra.
- “Tip” là commit cuối của nhánh.
- “Commit riêng” là các commit chỉ có trên nhánh đó, không tính commit của các nhánh trước.
- `git log --oneline <base>..<tip>` cho đúng danh sách “commit riêng”.
- `git log --oneline <tip>` cho toàn bộ lịch sử mà nhánh nhìn thấy, gồm cả các nhánh trước.

---

## 4. Phụ lục: lệnh replay và kiểm chứng

### 4.1. Xem toàn bộ lịch sử

```bash
git log --first-parent --oneline main
git log --reverse --format='%h %ad %s' --date=format:'%d/%m/%Y %H:%M' 7003cdc..main
git rev-list --count main
```

Kết quả mong đợi: 25 commit.

### 4.2. Xem một commit

```bash
git show <hash> --stat
git show <hash>
git diff <hash>^ <hash>
```

Ví dụ:

```bash
git show b756d02 --stat
git show d077497 -- run.py
git show f37fc11 -- claims/claim_register.csv
```

### 4.3. Xem file tại đúng commit

```bash
git show <hash>:<path>
```

Ví dụ:

```bash
git show 543c17b:docs/01_CLINICAL_QUESTION_TEMPLATE.md
git show 7665c00:notebooks/02_eda.ipynb
git show 5c52bc0:notebooks/03_inference.ipynb
```

### 4.4. So sánh nhánh với base

```bash
git diff --stat <base>..<tip>
git log --reverse --oneline <base>..<tip>
```

### 4.5. Kiểm tra hiện tại

```powershell
# Cú pháp runner
python -m py_compile run.py

# Kiểm tra cấu trúc, tài liệu, dữ liệu và claim (Windows PowerShell)
$env:PYTHONIOENCODING='utf-8'
python run.py check
```

```bash
# Linux/macOS
PYTHONIOENCODING=utf-8 python run.py check
```

Kết quả hiện tại:

```text
[CHƯA ĐẠT]
  - Claim C01 có author và reviewer trùng nhau.
  - Claim C02 có author và reviewer trùng nhau.
  - ...
  - Claim C08 có author và reviewer trùng nhau.
```

Nếu chạy trên Windows console mặc định không đặt `PYTHONIOENCODING`, `run.py` có thể ném `UnicodeEncodeError` khi in `[CHƯA ĐẠT]` do code page `cp1252`. Đây là lỗi môi trường hiển thị, không phải lỗi logic kiểm tra.

### 4.6. Kiểm tra dữ liệu sạch

```bash
python -c "import pandas as pd; df=pd.read_csv('data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv'); print(df.shape); print(int(df.isna().sum().sum()))"
```

Kết quả mong đợi:

```text
(250, 22)
0
```

### 4.7. Kiểm tra 5 hình

```bash
Get-ChildItem reports/figures/*.png
```

Kết quả mong đợi: 5 tệp `Hinh_1`–`Hinh_5`, tổng dung lượng khoảng 466 KB.

---

## 5. Hiện trạng và các điểm cần lưu ý

### 5.1. `run.py check` chưa đạt

8 claim C01–C08 đều có:

```text
author   = Thao.ntp2414577
reviewer = Thao.ntp2414577
```

`run.py` coi đây là lỗi vì chưa có review độc lập. Cần thành viên còn lại rà soát, sửa cột `reviewer`, rồi chạy lại:

```bash
python run.py check
```

### 5.2. Thiếu `reports/final_report.md`

`README.md`, `reports/progress/M4.md` và `releases/v1.0.0.md` đều nhắc tới `reports/final_report.md`, nhưng tệp này:

- Không có trong cây làm việc hiện tại.
- Không có trong bất kỳ commit nào (`git log --all -- reports/final_report.md` không trả kết quả).
- Không được `run.py check` kiểm tra.

Đây là khoảng trống lớn nhất giữa hồ sơ tài liệu và sản phẩm thực tế.

### 5.3. Release notes chưa khớp hiện trạng

`releases/v1.0.0.md` ghi:

- `py run.py check` trả về `[ĐẠT]`.
- Đã hoàn thiện `final_report.md`.

Hiện tại cả hai đều không đúng. Trước khi tạo GitHub Release `v1.0.0`, cần cập nhật lại release notes hoặc hoàn thiện các mục còn thiếu.

### 5.4. Case study còn placeholder

`reports/case_study/CASE_STUDY.md` vẫn chứa các mục `[ĐIỀN CASE: ...]`. Đây là mẫu, chưa phải nội dung hoàn chỉnh.

### 5.5. Merge PR mang tính tích hợp cuối

7 PR được tạo và merge trong khoảng 2 phút 11 giây, không có khoảng thời gian review thực tế. Đây là đợt tích hợp sau khi công việc đã hoàn tất trên các nhánh, không phải timeline review rải theo ngày. Cần ghi trung thực nếu báo cáo quy trình.

### 5.6. Dữ liệu thô không có trên GitHub

`data/raw/*.csv` bị `.gitignore` loại trừ. Muốn chạy lại `01_cleaning.ipynb`, phải tải tệp từ Figshare:

```text
https://doi.org/10.6084/m9.figshare.7871747
```

và đặt tại:

```text
data/raw/Anenberg_NS_2019_supplemental_data.csv
```

### 5.7. Mốc thời gian cần đọc đúng

- `7665c00` (notebook EDA) mang mốc `12/12/2026 22:00`.
- Phiên merge mang mốc `13/12/2026 22:00:24–22:02:35`.
- Các commit nội dung còn lại nằm trong khoảng `12/12 19:00` đến `13/12 21:09`.

Tài liệu này giữ nguyên timestamp git, không làm tròn hay sửa lại.

### 5.8. Lịch sử đã được viết lại

PR #8–#10 và các tài liệu quy trình tương ứng đã bị loại khỏi `main`; các hash cũ không còn nằm trong lịch sử `main`. Tài liệu này chỉ mô tả 25 commit hiện có. Nếu đối chiếu với link PR cũ trên GitHub, một số merge commit sẽ không khớp với `main` hiện tại.

---

## 6. Kết luận

Dự án phát triển theo một trình tự khá rõ:

```text
Khung repo
  → Câu hỏi PECO + tổng quan y văn
  → SAP
  → Kiểm toán + từ điển dữ liệu
  → Làm sạch dữ liệu (250 × 22)
  → Runner + kế hoạch tái lập
  → EDA + 3 hình
  → Suy luận OLS/Bootstrap/HC3 + 2 hình
  → Đạo đức, AI, claim register
  → README, tiến độ, case study, release notes
  → Merge 7 PR
```

Điểm mạnh:

- Dữ liệu có nguồn, giấy phép, từ điển và kiểm tra khớp cột.
- Phân tích có SAP trước, có chẩn đoán giả định và kiểm chứng độ vững.
- Có notebook tái lập, runner, hình và claim register.
- Có ý thức về đạo đức, PII/PHI và khai báo AI.

Điểm cần hoàn thiện:

1. Gán reviewer khác cho 8 claim và chạy lại `python run.py check`.
2. Tạo `reports/final_report.md` thực sự.
3. Sửa `releases/v1.0.0.md` cho khớp hiện trạng.
4. Hoàn thiện case study hoặc ghi rõ đây chỉ là mẫu.
5. Cân nhắc thêm kiểm tra `reports/final_report.md` vào `run.py check`.
6. Ghi trung thực việc merge PR là đợt tích hợp cuối, không phải review rải ngày.

Sau khi xử lý 6 điểm trên, hồ sơ mới thực sự khép kín từ dữ liệu thô đến báo cáo cuối kỳ và release.
