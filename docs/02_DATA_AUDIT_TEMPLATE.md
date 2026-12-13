# 02. Kiểm toán dữ liệu

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

- **Dữ liệu thô (Raw):** Lưu cục bộ tại `data/raw/Anenberg_NS_2019_supplemental_data.csv` (không đưa lên Git theo quy định cấu trúc kho lưu trữ). Định dạng CSV, dung lượng ~38,3 KB (`38.307` bytes), gồm N = 250 bản ghi (khu vực đô thị) và p = 19 biến gốc.
- **Dữ liệu đã làm sạch (Cleaned):** `data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv` — Định dạng CSV chuẩn mở (kèm bản `.xlsx` phục vụ nhập SPSS), dung lượng ~35 KB, gồm N = 250 bản ghi và p = 22 biến chuẩn hóa (bổ sung 4 biến dẫn xuất và loại bỏ cột chuỗi phụ `cluster`).

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

- **Nơi thu thập:** Kho lưu trữ dữ liệu mở Figshare (*"PM2.5 disease burdens in cities worldwide"*, Item ID `7871747`, công bố ngày 01/08/2019), đi kèm nghiên cứu *"Particulate matter-attributable mortality and relationships with carbon dioxide in 250 urban areas worldwide"* của nhóm tác giả Susan C. Anenberg, P. Achakulwisut, M. Brauer, D. Moran, J.S. Apte và D. Henze (2019), công bố trên *Scientific Reports* (`9, 11552`, DOI: `https://doi.org/10.1038/s41598-019-48057-9`).
- **Thời gian số liệu:** Số liệu ước tính gánh nặng bệnh tật và nồng độ PM2.5 tại 250 khu vực đô thị toàn cầu phản ánh lát cắt năm 2016 (công bố dữ liệu tháng 08/2019).
- **Cách lấy:** Tải trực tiếp từ kho lưu trữ công khai Figshare qua mã định danh DOI `https://doi.org/10.6084/m9.figshare.7871747` (file ID `14666570`).

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

- **Giấy phép sử dụng:** Công bố công khai theo giấy phép Creative Commons Attribution 4.0 International (**CC BY 4.0**), cho phép chia sẻ và tái sử dụng cho mục đích nghiên cứu/giáo dục khi trích dẫn đầy đủ nguồn gốc, không yêu cầu thỏa thuận sử dụng dữ liệu hạn chế (DUA).
- **Quyền phân phối lại:** Được phép lưu trữ và tái phân phối bản dữ liệu đã xử lý trong kho lưu trữ học thuật của nhóm (đã khai báo đồng bộ trong `data/manifest.yml`).

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

- **Tình trạng ẩn danh:** Dữ liệu tổng hợp hoàn toàn ở cấp độ quần thể khu vực đô thị (Aggregate Urban-level Data), không thu thập và không chứa bất kỳ thông tin định danh cá nhân (PII/PHI) nào theo chuẩn HIPAA/GDPR (không có họ tên, ngày sinh, mã bệnh nhân hay địa chỉ cá nhân).
- **Xác nhận:** Nhóm 20 đã rà soát toàn bộ 19 cột gốc và 22 cột sau làm sạch trước khi đưa lên kho lưu trữ công khai.

## FAIR

**Findable** (định danh, DOI, mô tả)

- Đạt chuẩn: Bộ dữ liệu được lưu trữ công khai trên Figshare với định danh số quốc tế vĩnh viễn `https://doi.org/10.6084/m9.figshare.7871747` và đi kèm đầy đủ từ điển dữ liệu 22 biến tại `data/data_dictionary.csv`.

**Accessible** (cách truy cập, điều kiện)

- Đạt chuẩn: Truy cập trực tiếp qua giao thức HTTPS công khai từ Figshare và kho lưu trữ GitHub của nhóm mà không bị khóa sau tường phí hoặc yêu cầu cấp quyền đặc biệt.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

- Đạt chuẩn: Tệp lưu ở định dạng văn bản phân cách dấu phẩy chuẩn mở (`.csv`), đọc và xử lý đồng bộ trên Python, R và IBM SPSS. Mọi biến đều chuẩn hóa đơn vị đo lường quốc tế (`ug/m3`, `deaths/100k`, `proportion`) và ánh xạ 1-1 với `data/data_dictionary.csv`.

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

- Đạt chuẩn: Đi kèm đầy đủ Từ điển dữ liệu 22 biến (`data/data_dictionary.csv`), khai báo siêu dữ liệu nguồn gốc (`data/manifest.yml`) và ghi rõ nguồn trích dẫn gốc theo giấy phép CC BY 4.0.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

- **Tỷ lệ dữ liệu thiếu:** `0,0%` (0 ô khuyết / `NA` / `NaN`) trên toàn bộ 250 bản ghi × 19 biến gốc (4.750 giá trị) và 250 bản ghi × 22 biến sau làm sạch (5.500 giá trị).
- **Cơ chế khuyết (MCAR, MAR, MNAR):** Không áp dụng — bộ dữ liệu hoàn chỉnh 100% ở tất cả các biến, không phát sinh giá trị thiếu nên không cần thực hiện phép gán khuyết (imputation).

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

- **Cách phát hiện:** Kiểm tra bằng quy tắc khoảng tứ phân vị (IQR) và trực quan hóa bằng biểu đồ hộp (Boxplot) theo 7 siêu vùng GBD.
- **Kết quả & Quyết định xử lý:** Phát hiện một số đô thị có nồng độ PM2.5 và tỉ suất tử vong ung thư phổi cao vượt trội (ví dụ: Kano - Nigeria, Riyadh - Ả Rập Xê Út, một số đô thị công nghiệp Đông Á). Qua đối chiếu với nguồn nghiên cứu gốc, đây là **biến thiên thực tế của mức độ ô nhiễm đô thị** (không phải lỗi đo lường thiết bị hay lỗi nhập liệu). Vì vậy, nhóm **không xóa ngoại lai** trong tập dữ liệu chính để bảo toàn tính đại diện toàn cầu, đồng thời thiết kế kịch bản loại bỏ ngoại lai trong bước **Phân tích độ nhạy (Sensitivity Analysis)** để kiểm chứng độ vững của mô hình.

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

- **Quy tắc 1 (Kiểm tra trùng lặp):** Kiểm tra khóa định danh tên đô thị và quốc gia; phát hiện `0` bản ghi trùng lặp (giữ nguyên N = 250 đô thị độc lập).
- **Quy tắc 2 (Chuẩn hóa tên biến cho SPSS):** Đổi tên và chuẩn hóa ký tự phân cách sang dấu gạch dưới (`_`) (ví dụ: `id` -> `city_id`, `pop.2016` -> `pop_2016`, `popw.pm` -> `pm25_ugm3`, `pmdeaths_2.5prctl` -> `pm_deaths_low95`) và loại bỏ cột chuỗi danh sách thành phố vệ tinh `cluster` — áp dụng trên toàn bộ `250` bản ghi.
- **Quy tắc 3 (Chuyển đổi định dạng phần trăm sang số thực):** Lược bỏ ký tự chuỗi `%` và chia cho `100` ở 5 cột tỷ trọng bệnh lý (`pct_ihd`, `pct_stroke`, `pct_copd`, `pct_lc`, `pct_lri`) để chuyển từ kiểu chuỗi (`String`) sang kiểu số thực (`Numeric`, khoảng `0,00 - 1,00`) — áp dụng trên toàn bộ `250` bản ghi.
- **Quy tắc 4 (Tính toán các biến dẫn xuất phục vụ mô hình):** Tạo mới 4 biến trên toàn bộ `250` bản ghi: `pm25_per10 = pm25_ugm3 / 10`, `lc_deaths = pm_deaths_total * pct_lc`, `lc_rate_100k = (lc_deaths / pop_2016) * 100000`, và mã hóa phân nhóm `region_code` (1–7) từ 7 siêu vùng GBD.
