# 08. Tổng kết và bài học

## Phản tư

**Khó khăn và cách vượt qua** (ví dụ cụ thể)

- **Khó khăn 1 – Phân bố dữ liệu thực tế lệch phải cực trị:** Khi trực quan hóa và chạy thống kê mô tả, nồng độ `pm25_ugm3` có độ lệch rất lớn (`Skewness = 2,978`, cực đại `365,00 ug/m3` tại các đô thị ngoại lai ở Châu Phi và Trung Đông), làm sai số chuẩn OLS truyền thống (`SE = 0,056`) lạc quan hơn thực tế. **Cách vượt qua:** Nhóm giữ nguyên dữ liệu thực tế để bảo toàn tính đại diện toàn cầu, đồng thời áp dụng kỹ thuật tái lấy mẫu **Bootstrap (`B = 1.000` mẫu trên SPSS và thiết kế thêm `B = 10.000` mẫu + sai số vững `HC3` trong Python)** để thu được khoảng tin cậy 95% bền vững `[0,055 ; 0,407]`.
- **Khó khăn 2 – Sai sót đồng bộ tài liệu và kiểm chứng trích dẫn AI:** Trong quá trình kiểm toán lại kho lưu trữ từ báo cáo SPSS sẵn có, nhóm phát hiện các lỗi không đồng bộ nghiêm trọng: (i) tên biến trong bản nháp `05_STATISTICAL_ANALYSIS_PLAN.md` viết nhầm (`paf_lc`, `pop_2015`, `gbd_super_region`) so với CSV thực tế (`pct_lc`, `pop_2016`, `gbd_superregion`); (ii) hai mã DOI trong `03_LITERATURE_REVIEW_TEMPLATE.md` (`10.1038/srep08124` cho Cui 2015 và `10.3390/ijerph17051479` cho Guo 2020) khi kiểm tra thực tế trên Crossref/PubMed bị trỏ nhầm sang bài báo khác lĩnh vực. **Cách vượt qua:** Nhóm đã kiểm tra chéo từng dòng file CSV, sửa lại toàn bộ tên biến thống nhất và xác minh thủ công từng bài báo qua công cụ tìm kiếm học thuật để thay đúng DOI thực (`10.1093/eurpub/cku145` và `10.3390/ijerph17051481`), đồng thời sửa thống nhất tên tạp chí của Anenberg et al. (2019) là *Scientific Reports*.

**Quyết định sẽ làm khác** (và lý do)

- **Thiết kế pipeline Python tái lập ngay từ đầu song song với SPSS:** Ban đầu nhóm chạy thống kê mô tả và hồi quy trên giao diện IBM SPSS rồi chép kết quả sang báo cáo, sau đó mới chuyển hóa thành kho lưu trữ GitHub với 3 notebook Python. Nếu làm lại từ đầu, nhóm sẽ viết `01_cleaning.ipynb` -> `02_eda.ipynb` -> `03_inference.ipynb` ngay sau khi hoàn thành SAP (`docs/05`), rồi dùng SPSS chỉ để kiểm tra chéo, giúp tránh lệch tên biến và tiết kiệm thời gian tổng hợp `claims/` và hình ảnh.
- **Kiểm chứng DOI và khóa dữ liệu trước khi viết báo cáo:** Áp dụng nguyên tắc kiểm chứng 100% DOI ngay tại bước tổng quan y văn (`docs/03`) và chạy kiểm tra tên cột tự động bằng `run.py check` trước mỗi cột mốc M1–M4.

**Hướng phát triển** (dữ liệu, phân tích, ứng dụng)

- **Về dữ liệu:** Bổ sung thêm các biến đồng biến cấp thành phố/quốc gia từ GBD và WHO như tỷ lệ hút thuốc lá theo giới tính, cơ cấu tuổi dân số (% dân số ≥ 60 tuổi), thu nhập bình quân đầu người (GDP/người) và nguồn phát thải PM2.5 (bụi tự nhiên vs đốt nhiên liệu hóa thạch).
- **Về phân tích:** Mở rộng từ hồi quy tuyến tính đơn biến sang **mô hình hồi quy đa biến hỗn hợp (Mixed-effects model)** theo cụm siêu vùng GBD hoặc hồi quy phân vị (Quantile Regression) và mô hình không tuyến tính (Spline/GAM) để mô tả chính xác đường cong liều - đáp ứng tại các đô thị siêu ô nhiễm (`> 100 ug/m3`).
- **Về ứng dụng:** Kết hợp bản đồ tương tác cấp thành phố để trực quan hóa `95% CI` gánh nặng ung thư phổi, hỗ trợ cơ quan y tế địa phương xác định điểm nóng cần ưu tiên sàng lọc ung thư phổi sớm (LDCT).

## Tiêu chí đạt

- Nêu ít nhất một sai lầm thật và cách sửa.

## Lỗi thường gặp

- Viết chung chung.
