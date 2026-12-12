# 05. Kế hoạch phân tích thống kê (SAP)

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

- **Biến kết cục chính:** `lc_rate_100k` (biến dẫn xuất chuẩn hóa theo quy mô dân số từ số ca tử vong ung thư khí quản, phế quản và phổi quy cho PM2.5), kiểu số thực liên tục (`float64`), đơn vị: **ca tử vong / 100.000 dân**.
- **Biến kết cục bổ trợ:** `lc_deaths` (số ca tử vong ung thư phổi quy cho PM2.5 tuyệt đối tại từng thành phố), kiểu số thực (`float64`), đơn vị: **ca tử vong/năm**; và `pct_lc` (tỷ lệ phần trăm gánh nặng tử vong ung thư phổi trong tổng số ca tử vong quy cho PM2.5), kiểu số thực (`float64`), đơn vị: **tỷ lệ thập phân (0–1)**.

**Biến giải thích và gây nhiễu** (lý do chọn)

- **Biến giải thích chính:** `pm25_ugm3` (nồng độ bụi mịn PM2.5 trung bình năm có trọng số dân số, kiểu `float64`, đơn vị: `ug/m3`) và biến quy đổi `pm25_per10` (`= pm25_ugm3 / 10`, đơn vị: bậc tăng `10 ug/m3`, giúp diễn giải trực tiếp hệ số hồi quy theo chuẩn dịch tễ học quốc tế).
- **Biến phân tầng & kiểm soát nhiễu:** `gbd_superregion` / `region_code` (7 siêu vùng dịch tễ GBD, kiểu phân loại danh định `category`/`int64`) và `pop_2016` (quy mô dân số thành phố năm 2016, kiểu `int64`/`float64`, đơn vị: người). Lý do chọn: cấu trúc tuổi dân số, tỷ lệ hút thuốc nền và chất lượng y tế chẩn đoán ung thư phổi khác biệt lớn giữa các khu vực địa lý (ví dụ: Đông Á so với Tây Âu hay Châu Phi cận Sahara).

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

- **Ước lượng khoảng tin cậy 95% (95% CI) cho tham số tổng thể:** Tính trung bình mẫu, sai số chuẩn (`SE`) và khoảng tin cậy 95% theo phân phối Student-t (`x_bar ± t_{0.025, df} * SE`) cho nồng độ `pm25_ugm3` và tỉ suất tử vong `lc_rate_100k` trên toàn bộ `N = 250` thành phố và phân tầng theo từng siêu vùng GBD.
- **Mô hình hóa mối liên hệ (Hồi quy tuyến tính OLS):** Hồi quy `lc_rate_100k` theo `pm25_per10` (mô hình đơn biến) và mô hình điều chỉnh theo siêu vùng `region_code` (mô hình đa biến kiểm soát yếu tố khu vực).
- **Cỡ hiệu ứng và khoảng tin cậy báo cáo:** Hệ số góc `beta_1` kèm khoảng tin cậy **95% CI** (biểu thị mức thay đổi tỉ suất tử vong ung thư phổi trên 100.000 dân ứng với mỗi mức tăng `10 ug/m3` PM2.5), hệ số tương quan Pearson `r` (kèm 95% CI) và hệ số xác định hiệu chỉnh `R^2_adj`.

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

- **Tính độc lập của quan sát:** Mỗi dòng đại diện cho 1 thành phố độc lập (`N = 250` thành phố toàn cầu); kiểm tra tương quan phần dư theo cụm siêu vùng GBD.
- **Tính tuyến tính (Linearity):** Kiểm tra qua biểu đồ phân tán (`Scatter plot` kèm đường xu hướng LOWESS) giữa `pm25_per10` và `lc_rate_100k`, và biểu đồ phần dư so với giá trị dự đoán (`Residuals vs Fitted`).
- **Phân phối chuẩn của phần dư và mẫu (Normality):** Kiểm tra bằng biểu đồ `Q-Q plot`, độ lệch (`Skewness`), độ nhọn (`Kurtosis`) và kiểm định `Shapiro-Wilk`. (Với `N = 250 >= 30`, định lý giới hạn trung tâm CLT đảm bảo tính vững của ước lượng khoảng tin cậy trung bình ngay cả khi dữ liệu hơi lệch).
- **Phương sai đồng nhất (Homoscedasticity):** Kiểm tra trực quan trên biểu đồ phần dư chuẩn hóa và kiểm định `Breusch-Pagan`.
- **Tỷ lệ nguy cơ (Proportional Hazards):** Không áp dụng — thiết kế nghiên cứu là phân tích cắt ngang sinh thái ở cấp độ thành phố, không phải nghiên cứu theo dõi thời gian sống còn (survival analysis).

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

- **Cỡ mẫu cố định sẵn có:** Toàn bộ `N = 250` thành phố lớn trên thế giới từ bộ dữ liệu Anenberg et al. (2019).
- **Mức ý nghĩa thống kê:** `alpha = 0.05` (hai phía, tương ứng độ tin cậy `1 - alpha = 95%`).
- **Độ rộng khoảng tin cậy mục tiêu & lực kiểm định:** Với `N = 250`, sai số chuẩn của ước lượng trung bình giảm xuống mức `SE = s / sqrt(250) ≈ 0.063s`, đảm bảo nửa độ rộng khoảng tin cậy 95% (`ME = t_{0.025, 249} * SE ≈ 0.124s`) đủ hẹp để phân biệt rõ ràng sự chênh lệch gánh nặng ung thư phổi giữa các nhóm mức độ ô nhiễm PM2.5 (đạt lực kiểm định `> 90%` để phát hiện hệ số tương quan mức trung bình `r >= 0.25` ở mức `alpha = 0.05`).

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

- **Khi dữ liệu lệch mạnh hoặc có ngoại lai:** Sử dụng phương pháp lấy mẫu lặp lại **Bootstrap phi tham số (`B = 1.000` lần lặp để đối chiếu trực tiếp với kết quả SPSS, kèm kiểm chứng hội tụ ở `B = 10.000` lần lặp với `RANDOM_SEED = 42`, phương pháp Percentile & BCa)** để tính khoảng tin cậy 95% cho trung bình, trung vị và hệ số hồi quy `beta_1` mà không phụ thuộc giả định phân phối chuẩn.
- **Khi vi phạm phương sai đồng nhất:** Sử dụng sai số chuẩn vững **HC3 (Heteroskedasticity-Consistent)** để tính lại khoảng tin cậy 95% cho các hệ số hồi quy OLS.
- **Phân tích độ nhạy (Sensitivity Analysis):** Chạy lại mô hình sau khi loại bỏ các thành phố ngoại lai cực trị (vượt ngưỡng `Q3 + 1.5 * IQR` hoặc chỉ số ảnh hưởng Cook's distance `> 4/N`) và đối chiếu sự ổn định của khoảng tin cậy 95%.

**Đa so sánh** (cách kiểm soát)

- Phân tích chính tập trung vào một tham số mục tiêu duy nhất (`beta_1` của `pm25_per10` trên toàn mẫu `N = 250`) nên không phát sinh đa so sánh ở giả thuyết chính.
- Khi ước lượng khoảng tin cậy 95% và so sánh theo cặp giữa 7 siêu vùng GBD (`k = 7` nhóm), áp dụng hiệu chỉnh **Bonferroni** (hoặc **Holm-Bonferroni**) cho các kiểm định hậu kiểm (post-hoc) để kiểm soát tỷ lệ sai lầm loại I toàn cục (`FWER <= 0.05`).
