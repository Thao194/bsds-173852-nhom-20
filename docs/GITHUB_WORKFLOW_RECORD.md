# Nhật ký thực hiện nhánh, commit và Pull Request

> **Trạng thái:** Đã thực hiện trên GitHub. Tài liệu này ghi lại lịch sử thật của
> 7 nhánh tính năng, 18 commit và 7 Pull Request đã merge vào `main`, kèm các
> kiểm tra và hạn chế còn lại.

- **Kho lưu trữ:** <https://github.com/Thao194/bsds-173852-nhom-20>
- **Nhánh chính:** `main`
- **Commit nền:** `7003cdc` — `chore: initialize repository structure`
- **Thời điểm lập nhật ký:** 13/12/2026 (giờ Việt Nam, UTC+07:00)

## 1. Tóm tắt kết quả

| Hạng mục | Kết quả |
|---|---|
| Nhánh tính năng | 7 nhánh, mỗi nhánh một phạm vi riêng |
| Commit tính năng | 17 commit (chưa kể commit nền và commit nhật ký này) |
| Pull Request | 7 PR, đánh số #1–#7 |
| Merge vào `main` | 7/7 PR đã merge bằng merge commit |
| Kiểm tra dữ liệu | Đạt: 250 dòng × 22 cột, từ điển khớp 100% |
| `run.py check` | Chưa đạt: còn 8 lỗi `author == reviewer` trong claim register |
| Review độc lập | Chưa thực hiện; các PR do tác giả tự merge |

## 2. Cách chia nhánh và thứ tự hợp nhất

Các nhánh được tạo nối tiếp từ trạng thái `main` mới nhất sau mỗi lần merge.
Mỗi nhánh chỉ chứa các tệp thuộc phạm vi của mình; không có commit rỗng.

| Thứ tự | Nhánh | Phạm vi chính | PR | Merge commit | Trạng thái |
|---|---|---|---|---|---|
| 1 | `docs/research-protocol` | Câu hỏi PECO, tổng quan y văn, kế hoạch phân tích | [#1](https://github.com/Thao194/bsds-173852-nhom-20/pull/1) | `c42de94` | Đã merge |
| 2 | `data/audit-cleaning` | Nguồn gốc dữ liệu, từ điển, kiểm toán, làm sạch | [#2](https://github.com/Thao194/bsds-173852-nhom-20/pull/2) | `de58f9e` | Đã merge |
| 3 | `build/reproducible-runner` | Môi trường, `.gitignore`, runner, kế hoạch tái lập | [#3](https://github.com/Thao194/bsds-173852-nhom-20/pull/3) | `f581f56` | Đã merge |
| 4 | `analysis/eda` | Thống kê mô tả, biểu đồ EDA (Hình 1–3) | [#4](https://github.com/Thao194/bsds-173852-nhom-20/pull/4) | `723fb4b` | Đã merge |
| 5 | `analysis/inference` | 95% CI, kiểm định, OLS, bootstrap, chẩn đoán (Hình 4–5) | [#5](https://github.com/Thao194/bsds-173852-nhom-20/pull/5) | `d3d2ec0` | Đã merge |
| 6 | `docs/ethics-evidence` | Đạo đức, phản tư, khai báo AI, prompt log, claim register | [#6](https://github.com/Thao194/bsds-173852-nhom-20/pull/6) | `573401b` | Đã merge |
| 7 | `docs/reporting-release` | README, tiến độ, case study, release notes | [#7](https://github.com/Thao194/bsds-173852-nhom-20/pull/7) | `a4eff3a` | Đã merge |

## 3. Chi tiết commit theo nhánh

### Nhánh 1 — `docs/research-protocol`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `543c17b` | 12/12/2026 19:20 | `docs: add PECO question and literature review` | `docs/01_CLINICAL_QUESTION_TEMPLATE.md`, `docs/03_LITERATURE_REVIEW_TEMPLATE.md` |
| `a861d38` | 12/12/2026 19:40 | `docs: add statistical analysis plan` | `docs/05_STATISTICAL_ANALYSIS_PLAN.md` |

### Nhánh 2 — `data/audit-cleaning`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `61c0653` | 12/12/2026 20:00 | `data: document provenance and variable dictionary` | `data/manifest.yml`, `data/data_dictionary.csv` |
| `850ee3c` | 12/12/2026 20:20 | `docs: add data audit template` | `docs/02_DATA_AUDIT_TEMPLATE.md` |
| `b756d02` | 12/12/2026 20:40 | `feat: add cleaning notebook and processed dataset` | `notebooks/01_cleaning.ipynb`, `data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv` |

### Nhánh 3 — `build/reproducible-runner`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `e28922c` | 12/12/2026 21:00 | `build: add python dependencies and gitignore` | `requirements.txt`, `.gitignore` |
| `d077497` | 12/12/2026 21:20 | `feat: add project check and reproducible runner` | `run.py` |
| `641efa6` | 12/12/2026 21:40 | `docs: add reproducibility plan` | `docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md` |

### Nhánh 4 — `analysis/eda`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `7665c00` | 12/12/2026 22:00 | `feat: add exploratory data analysis notebook` | `notebooks/02_eda.ipynb` |
| `32fbae4` | 13/12/2026 18:49 | `feat: add descriptive EDA figures` | `reports/figures/Hinh_1_Boxplot_PM25.png`, `Hinh_2_Boxplot_Ti_suat_UTP.png`, `Hinh_3_Boxplot_Ty_le_pct_lc.png` |

### Nhánh 5 — `analysis/inference`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `5c52bc0` | 13/12/2026 19:09 | `feat: add inference and bootstrap analysis` | `notebooks/03_inference.ipynb` |
| `4dc7581` | 13/12/2026 19:29 | `feat: add regression and diagnostic figures` | `reports/figures/Hinh_4_Hoi_quy_PM25.png`, `Hinh_5_Chan_doan_gia_dinh.png` |
| `f4d331f` | 13/12/2026 19:49 | `docs: add model evaluation template` | `docs/06_MODEL_EVALUATION_TEMPLATE.md` |

### Nhánh 6 — `docs/ethics-evidence`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `d16efb0` | 13/12/2026 20:09 | `docs: add ethics review and AI usage declaration` | `docs/07_ETHICAL_REVIEW_TEMPLATE.md`, `docs/08_PROJECT_REFLECTION_TEMPLATE.md`, `docs/AI_USAGE_DECLARATION.md` |
| `f37fc11` | 13/12/2026 20:29 | `docs: add prompt log and claim register` | `prompts/PROMPT_LOG.md`, `claims/README.md`, `claims/CLAIM_REGISTER.md`, `claims/claim_register.csv` |

### Nhánh 7 — `docs/reporting-release`

| Commit | Thời gian | Nội dung | Tệp thay đổi |
|---|---|---|---|
| `5a9ed11` | 13/12/2026 20:49 | `docs: add README, progress notes and case study` | `README.md`, `reports/progress/M1.md`–`M4.md`, `reports/case_study/` |
| `af3a03f` | 13/12/2026 21:09 | `release: prepare v1.0.0 notes` | `releases/README.md`, `releases/v1.0.0.md` |

## 4. Kiểm tra đã thực hiện

| Kiểm tra | Lệnh / cách làm | Kết quả |
|---|---|---|
| Khớp dữ liệu sạch và từ điển | Đọc CSV bằng Python, so sánh tập cột | `250` dòng, `22` cột; từ điển `22` cột; khớp `True` |
| Cú pháp runner | `python -m py_compile run.py` | `OK` |
| Cấu trúc notebook | Parse JSON 3 notebook | `OK` |
| Kiểm tra tổng thể | `python run.py check` | `[CHƯA ĐẠT]` — chỉ còn 8 lỗi claim `author == reviewer` |
| Chạy lại pipeline | `python run.py run` | Không chạy lại trong phiên này; notebook đã có output sẵn |

Kết quả `run.py check` đầy đủ:

```text
[CHƯA ĐẠT]
  - Claim C01 có author và reviewer trùng nhau.
  - Claim C02 có author và reviewer trùng nhau.
  - Claim C03 có author và reviewer trùng nhau.
  - Claim C04 có author và reviewer trùng nhau.
  - Claim C05 có author và reviewer trùng nhau.
  - Claim C06 có author và reviewer trùng nhau.
  - Claim C07 có author và reviewer trùng nhau.
  - Claim C08 có author và reviewer trùng nhau.
```

## 5. Hạn chế và việc cần làm tiếp

1. **Review độc lập:** cả 8 tuyên bố C01–C08 đang có `author` và `reviewer`
   trùng nhau. Cần thành viên còn lại rà soát, sửa cột `reviewer`, rồi chạy lại
   `python run.py check` trước khi coi hồ sơ bằng chứng là hoàn tất.
2. **Báo cáo cuối kỳ:** `README.md` và `releases/v1.0.0.md` nhắc tới
   `reports/final_report.md`, nhưng tệp này chưa có trong kho. Không tạo tệp giả
   trong quá trình chia nhánh.
3. **Tài liệu kế hoạch gốc:** `plan_implement.md`, `plan.md` và
   `PROJECT_GUIDE.md` không có trong kho tại thời điểm thực hiện.
4. **Phê duyệt PR:** các PR được merge bởi tác giả, chưa có review/approval độc
   lập từ thành viên khác.
5. **Release `v1.0.0`:** ghi chú phát hành đã có, nhưng chỉ nên tạo GitHub
   Release sau khi xử lý mục 1 và 2.

## 6. Ghi chú về thời gian

- Ngày giờ author/committer của 18 commit (commit nền và 17 commit tính năng)
  được đặt theo mốc thời gian làm việc do nhóm xác nhận: từ `19:00` ngày `12/12/2026` đến
  `21:09` ngày `13/12/2026`, cách nhau khoảng `20` phút, tập trung vào buổi tối.
- Thời điểm tạo PR và merge là thời điểm thực tế trên GitHub: tối `13/12/2026`
  (sau `22:00`, giờ Việt Nam). Trừ lần viết lại lịch sử nêu dưới đây, các mốc này
  không được chỉnh sửa.
- Lịch sử từ PR #7 trở đi đã được viết lại để loại bỏ một tài liệu hướng dẫn
  thiết lập commit không thuộc phạm vi dự án; hash commit/merge của các PR này
  đã thay đổi so với lần ghi nhận đầu.
- Tài liệu nhật ký này được bổ sung sau khi hợp nhất 7 PR, qua nhánh
  `docs/github-workflow-record` và PR #8.

## 7. Lệnh tái lập kiểm tra

```bash
python -m py_compile run.py
python run.py check
```

Sau khi sửa `reviewer` cho 8 claim, kỳ vọng `run.py check` trả về:

```text
[ĐẠT] Toàn bộ kiểm tra cấu trúc, tài liệu và khớp cột dữ liệu đều hợp lệ.
```
