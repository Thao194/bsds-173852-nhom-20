# Ước lượng khoảng tin cậy cho tác động của bụi mịn PM2.5 đến sự gia tăng tỉ suất tử vong do ung thư phổi

Kho lưu trữ dự án học phần **Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh** — **Nhóm 20** (`bsds-173852-nhom-20`).  
Thành viên: Nguyễn Thị Phương Thảo, Dương Đại Phát.

---

## 1. Mục tiêu dự án (Objectives)

Nghiên cứu sử dụng thiết kế sinh thái học cắt ngang trên `N = 250` thành phố lớn toàn cầu (lát cắt năm 2016) nhằm:
1. **Ước lượng khoảng tin cậy 95% (`95% CI`)** cho nồng độ bụi mịn `PM2.5` trung bình năm (`pm25_ugm3`), tỉ suất tử vong ung thư phổi quy cho `PM2.5` trên 100.000 dân (`lc_rate_100k`) và tỷ trọng tử vong ung thư phổi trong tổng số ca tử vong do `PM2.5` (`pct_lc`), trên toàn cầu và phân tầng theo `7` siêu vùng dịch tễ GBD.
2. **Định lượng tác động tuyến tính** của mỗi mức tăng `10 µg/m³` nồng độ `PM2.5` (`pm25_per10`) lên tỉ suất tử vong ung thư phổi (`lc_rate_100k`) bằng mô hình hồi quy tuyến tính OLS kết hợp kiểm định độ vững phi tham số **Bootstrap**, sai số chuẩn vững `HC3` và phân tích độ nhạy loại ngoại lai.

---

## 2. Mô tả dữ liệu (Dataset Description)

* **Nguồn gốc:** Bộ dữ liệu công khai *"PM2.5 disease burdens in cities worldwide"* từ kho lưu trữ **Figshare** (`DOI: https://doi.org/10.6084/m9.figshare.7871747`), đi kèm công bố của Anenberg et al. (2019), *Scientific Reports*, 9, 11552 (`DOI: https://doi.org/10.1038/s41598-019-48057-9`).
* **Kích thước mẫu:** `N = 250` khu vực đô thị lớn toàn cầu thuộc `7` siêu vùng GBD; dữ liệu thô gồm `19` biến (`data/raw/Anenberg_NS_2019_supplemental_data.csv`, lưu cục bộ theo `.gitignore`), dữ liệu sạch gồm `22` biến (`data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv`), **0% giá trị khuyết**.
* **Các biến chính:**
  * Phơi nhiễm: `pm25_ugm3` (`µg/m³`), `pm25_per10` (`= pm25_ugm3 / 10`).
  * Kết cục: `lc_rate_100k` (`ca tử vong / 100.000 dân`), `lc_deaths` (`ca`), `pct_lc` (`0..1`).
  * Phân tầng: `gbd_superregion`, `region_code` (`1..7`), `pop_2016`.
  * Chi tiết đầy đủ 22 biến xem tại [data/data_dictionary.csv](data/data_dictionary.csv).
* **Bản quyền & Cấp phép:** Giấy phép **CC BY 4.0** (xem [data/manifest.yml](data/manifest.yml)); dữ liệu tổng hợp cấp thành phố, không chứa thông tin định danh cá nhân (PII/PHI).

---

## 3. Quy trình làm việc (Workflow)

```text
data/raw/Anenberg_NS_2019_supplemental_data.csv (250 x 19)
   │
   ▼  [notebooks/01_cleaning.ipynb]  (chuẩn hóa tên cột, đổi % -> thập phân, tạo 4 biến mới)
data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv (250 x 22)
   │
   ├──▶ [notebooks/02_eda.ipynb]        ──▶ Bảng 1–2, phát hiện ngoại lai, Hình 1–3 (reports/figures/)
   │
   └──▶ [notebooks/03_inference.ipynb]  ──▶ 95% CI, OLS, chẩn đoán giả định, Bootstrap, HC3, độ nhạy, Hình 4–5
                                        ──▶ Đối chiếu bằng chứng (claims/CLAIM_REGISTER.md) & Báo cáo (reports/Bao_cao_CK_PM25.pdf)
```

### Cấu trúc thư mục chuẩn (7 thư mục)
* `docs/`: 8 tài liệu thiết kế từ `01` đến `08` và `AI_USAGE_DECLARATION.md`.
* `data/`: Dữ liệu thô cục bộ (`raw/`), dữ liệu đã làm sạch (`processed/`), `data_dictionary.csv`, `manifest.yml`.
* `notebooks/`: 3 Jupyter Notebook thực thi tuần tự (`01_cleaning.ipynb` -> `02_eda.ipynb` -> `03_inference.ipynb`) với `SEED = 42`.
* `prompts/`: Nhật ký sử dụng AI (`PROMPT_LOG.md`).
* `claims/`: Sổ đăng ký tuyên bố khoa học gắn với bằng chứng ([`claim_register.csv`](claims/claim_register.csv), xem quy ước tại [`claims/README.md`](claims/README.md)).
* `reports/`: Báo cáo cuối kỳ (`Bao_cao_CK_PM25.pdf`), tài liệu tham khảo (`tai_lieu_tham_khao.xlsx`), báo cáo tiến độ (`progress/M1..M4.md`), biểu đồ (`figures/`), slide (`slides/`), mẫu case study (`case_study/`).
* `releases/`: Ghi chú phát hành các phiên bản chính thức (`v1.0.0.md`).

---

## 4. Hướng dẫn cài đặt & Thực thi (Setup Instructions)

* **Yêu cầu môi trường:** Python `3.11+` (cùng các thư viện trong [requirements.txt](requirements.txt)).

```bash
# 1. Tạo và kích hoạt môi trường ảo (khuyến nghị)
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

# 2. Cài đặt thư viện phụ thuộc
pip install -r requirements.txt

# 3. Kiểm tra cấu trúc kho lưu trữ, tài liệu và từ điển dữ liệu
python run.py check

# 4. Chạy lại toàn bộ pipeline 3 notebook tuần tự (yêu cầu đặt tệp raw từ Figshare vào data/raw/ nếu chạy từ bước 01)
python run.py run
```

*(Ngoài ra có thể mở từng file trong `notebooks/` theo thứ tự `01` -> `02` -> `03` và bấm `Restart & Run All`.*

---

## 5. Giới hạn của nghiên cứu

* **Thiết kế sinh thái học cắt ngang:** Sử dụng số liệu tổng hợp cấp thành phố tại lát cắt năm `2016`, do đó không suy diễn trực tiếp quan hệ nhân quả cho từng cá nhân (tránh *ecological fallacy*).
* **Biến gây nhiễu chưa hiệu chỉnh ở cấp cá thể:** Bộ dữ liệu không có biến tỷ lệ hút thuốc lá, phơi nhiễm nghề nghiệp, cơ cấu tháp tuổi hay chất lượng chẩn đoán y tế tại từng thành phố; riêng biến `PM2.5` giải thích `3,6%` biến thiên toàn cầu (`R² = 0,036`).
* **Cỡ mẫu phân nhóm & ngoại lai:** Một số siêu vùng có cỡ mẫu nhỏ (*Trung Âu, Đông Âu & Trung Á* `n = 14`; *Châu Phi hạ Sahara* `n = 15`) và phân bố `PM2.5` lệch phải mạnh (`Skewness = 2,978`), đòi hỏi phải diễn giải kèm khoảng tin cậy 95% và kiểm chứng bằng Bootstrap.
