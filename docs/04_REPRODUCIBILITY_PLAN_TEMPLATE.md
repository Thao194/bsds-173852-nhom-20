# 04. Kế hoạch tái lập

## Quản lý

**Quy ước nhánh và commit**

- **Nhánh làm việc:** Nhánh `main` lưu trữ các tệp tài liệu, dữ liệu sạch và notebook đã kiểm tra hoàn chỉnh; khi chỉnh sửa nhiều tệp thì tạo nhánh phụ rồi gộp vào `main`.
- **Quy ước ghi chú cập nhật (commit):** Ghi rõ loại thay đổi ở đầu câu (`docs:` sửa tài liệu, `data:` cập nhật dữ liệu/từ điển biến, `feat:` thêm mã phân tích, `fix:` sửa lỗi kiểm tra).
- **Quản lý tệp dữ liệu:** Tệp dữ liệu gốc từ Figshare chỉ lưu trên máy cá nhân tại `data/raw/` (không đưa lên GitHub nhờ khai báo trong `.gitignore`), chỉ đưa tệp đã làm sạch lên thư mục `data/processed/`. Toàn bộ code đều viết đường dẫn ngắn gọn bắt đầu từ thư mục dự án (`data/processed/...`) để máy nào tải về cũng chạy được.

**Môi trường**

- **Phiên bản Python:** Python `3.13.17`.
- **Tệp thư viện cần cài đặt:** Liệt kê trong `requirements.txt` ở thư mục gốc (gồm `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `seaborn`, `openpyxl`, `jupyter`).
- **Phần mềm đối chiếu:** IBM SPSS Statistics 

**Từ điển dữ liệu**

- **Vị trí:** `data/data_dictionary.csv` (mô tả đầy đủ 22 cột của tệp sạch `data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv`, kèm thông tin nguồn gốc tại `data/manifest.yml`).
- **Người cập nhật:** Nguyễn Thị Phương Thảo

## Thực thi

**Trình tự chạy**

1. Mở terminal tại thư mục gốc dự án, chạy lần lượt hai lệnh `pip install -r requirements.txt` (hoặc `py -m pip install -r requirements.txt` trên Windows) và `python run.py check` (hoặc `py run.py check`) để cài đặt thư viện và kiểm tra cấu trúc kho lưu trữ.
2. Đặt tệp gốc từ Figshare (`https://doi.org/10.6084/m9.figshare.7871747`) vào `data/raw/Anenberg_NS_2019_supplemental_data.csv` (hoặc dùng trực tiếp tệp đã làm sạch tại `data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv`).
3. Mở và chạy lần lượt từ đầu đến cuối (`Restart & Run All`) 3 tệp notebook trong thư mục `notebooks/`:
   - **Notebook 1:** Làm sạch dữ liệu, đổi cột phần trăm sang số thập phân, tạo 4 biến mới (`pm25_per10`, `lc_deaths`, `lc_rate_100k`, `region_code`) và lưu tệp sạch vào `data/processed/`.
   - **Notebook 2:** Thống kê mô tả, kiểm tra phân phối chuẩn và vẽ biểu đồ phân bố PM2.5, tỉ suất tử vong ung thư phổi theo 7 siêu vùng GBD.
   - **Notebook 3:** Tính khoảng tin cậy 95% (`95% CI`), chạy mô hình hồi quy tuyến tính theo mức tăng `10 ug/m3` PM2.5 và kiểm tra độ nhạy khi loại ngoại lai.
4. Chạy lại lệnh `python run.py check` để xác nhận toàn bộ hệ thống đạt chuẩn.

**Hạt giống ngẫu nhiên** (mặc định 42)

- Đặt cố định hạt giống ngẫu nhiên bằng `42` (`np.random.seed(42)` và `random_state=42`) trong các bước lấy mẫu lặp lại (Bootstrap 95% CI) để kết quả không bị thay đổi giữa các lần chạy.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

- **Người chạy:** Nguyễn Thị Phương Thảo.
- **Ngày chạy:** 13/12/2026 (Windows, `Python 3.13.17`).
- **Lệnh thực thi & kết quả:**
  - `py -m pip install -r requirements.txt`: cài đặt thành công đầy đủ các thư viện phụ thuộc (`pandas 2.3.3`, `numpy 2.5.5`, `scipy 1.18.1`, `statsmodels 0.15.0`, `matplotlib 3.11.2`, `seaborn 0.13.2`, `nbconvert 7.18.0`).
  - `py run.py check`: trả về `[ĐẠT] Toàn bộ kiểm tra cấu trúc, tài liệu và khớp cột dữ liệu đều hợp lệ.`
  - `py run.py run`: thực thi tuần tự từ đầu đến cuối không lỗi cả 3 notebook (`01_cleaning.ipynb` → `02_eda.ipynb` → `03_inference.ipynb`), tạo tệp sạch `250 dòng x 22 cột` (`0` khuyết, `0` trùng) và xuất đủ 5 biểu đồ (`Hinh_1_Boxplot_PM25.png` đến `Hinh_5_Chan_doan_gia_dinh.png`) vào `reports/figures/`.
- **Khác biệt so với IBM SPSS:**
  - Các chỉ số trung bình, `SD`, `95% CI` toàn cầu/theo vùng và mô hình OLS đơn biến khớp hoàn toàn (`b0 = 3,380`, `b1 = 0,171`, `SE = 0,056`, `t = 3,043`, `F = 9,261`, `R = 0,190`, `R² = 0,036`, `p = 0,0026`).
  - Ở bước Bootstrap (`B = 1.000`), Python (`np.random.default_rng(42)`) cho `SE = 0,090`, `95% CI: [0,052 ; 0,412]` (và hội tụ ở `B = 10.000`: `SE = 0,091`, `95% CI: [0,052 ; 0,400]`, `p = 0,0010`), chênh lệch nhỏ không đáng kể so với SPSS (`SE = 0,092`, `95% CI: [0,055 ; 0,407]`) do khác bộ sinh số ngẫu nhiên; cả hai đều khẳng định khoảng tin cậy dương bền vững. Ở biến `IQR` toàn cầu, phương pháp nội suy mặc định của Pandas cho `48,75` (`pm25_ugm3`) và `4,19` (`lc_rate_100k`) so với `49,00` và `4,22` của SPSS.
