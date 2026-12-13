# 06. Đánh giá kết quả và mô hình

## Hiệu năng

**Chỉ số phù hợp** (ví dụ độ chệch và giới hạn đồng thuận; Se, Sp, PPV, NPV, AUC; RMSE, R²; tỷ số nguy cơ)

- **Mô hình chính (Hồi quy tuyến tính đơn biến OLS, `N = 250` thành phố):**
  - Phương trình ước lượng: `lc_rate_100k = 3,380 + 0,171 * pm25_per10`.
  - Hệ số góc `beta_1 = 0,171` (ca tử vong/100.000 dân cho mỗi mức tăng `10 ug/m3` PM2.5), hệ số chặn `beta_0 = 3,380`.
  - Mức độ phù hợp & độ lớn sai số: tương quan Pearson `R = 0,190`, hệ số xác định `R^2 = 0,036`, `R^2_adj = 0,032`, `RMSE = 3,833` ca/100.000 dân, kiểm định tổng thể `F(1, 248) = 9,261` (`p = 0,003`).
- **Ước lượng mô tả tham số mục tiêu toàn cầu (`N = 250`):** Nồng độ PM2.5 trung bình `44,30 ug/m3` (`SD = 43,30`), tỉ suất tử vong `lc_rate_100k` trung bình `4,14` ca/100.000 dân (`SD = 3,91`), tỷ trọng `pct_lc` trung bình `7,75%` (`SD = 5,00%`).
- **Ghi chú bối cảnh đánh giá:** Do đây là nghiên cứu giải thích mối liên hệ sinh thái học trên toàn bộ tập mẫu hiện có (`N = 250`) chứ không phải bài toán dự báo ngoài mẫu, các chỉ số được đánh giá trên tập mẫu khớp toàn cục kết hợp kiểm chứng độ vững bằng tái lấy mẫu Bootstrap.

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

- **Khoảng tin cậy 95% (95% CI) theo phân phối Student-t (toàn cầu `N = 250`):**
  - `pm25_ugm3`: `38,90 – 49,69` ug/m3.
  - `lc_rate_100k`: `3,65 – 4,63` ca/100.000 dân (phân tầng cao nhất ở *Đông Nam Á, Đông Á & Châu Đại Dương*: `8,05`, `95% CI: 6,90 – 9,21`; thấp nhất ở *Châu Phi hạ Sahara*: `0,78`, `95% CI: 0,36 – 1,19`).
  - `pct_lc`: `7,13% – 8,37%`.
- **Khoảng tin cậy 95% của các tham số hồi quy OLS (tham số lý thuyết):**
  - Hệ số chặn `beta_0 = 3,380` (`SE = 0,349`; `95% CI: 2,694 – 4,067`; `t = 9,697`; `p < 0,001`).
  - Hệ số góc `beta_1 = 0,171` (`SE = 0,056`; `95% CI: 0,060 – 0,282`; `t = 3,043`; `p = 0,003`).
- **Khoảng tin cậy 95% phi tham số bằng Bootstrap (1.000 mẫu lặp lại trên SPSS, `RANDOM_SEED` cố định):**
  - `beta_0`: `SE_boot = 0,361`; `95% CI Percentile: 2,580 – 3,956`; `p < 0,001`.
  - `beta_1`: `SE_boot = 0,092`; `95% CI Percentile: 0,055 – 0,407`; `p = 0,044` (toàn bộ khoảng tin cậy nằm trong miền dương, khẳng định mối liên kết thuận chiều vẫn bền vững khi loại trừ giả định phân phối chuẩn).
  - Trong `notebooks/03_inference.ipynb` (`np.random.default_rng(42)`):
    - `B = 1.000` mẫu: `SE_boot = 0,090`; `95% CI Percentile: 0,052 – 0,412`; `p_boot = 0,0020`.
    - `B = 10.000` mẫu: `SE_boot = 0,091`; `95% CI Percentile: 0,052 – 0,400`; `p_boot = 0,0010` (khoảng tin cậy hội tụ ổn định).
  - **Sai số chuẩn vững HC3 (OLS đơn biến):** `B1 = 0,171`, `SE_HC3 = 0,099`, `95% CI: -0,023 – 0,366` (`p = 0,0839`) — cho thấy khi không kiểm soát siêu vùng, phương sai thay đổi làm khoảng tin cậy tham số mở rộng chạm ngưỡng 0.
  - **Mô hình đa biến điều chỉnh theo 7 siêu vùng (`gbd_superregion`, sai số vững `HC3`):** `R² = 0,553`, `R²_adj = 0,540`, `F = 64,22` (`p = 1,15e-51`), hệ số của `pm25_per10` tăng lên `0,318` (`SE_HC3 = 0,152`; `95% CI: 0,019 – 0,617`; `p = 0,037`), khẳng định tác động dương rõ rệt sau khi kiểm soát khác biệt khu vực.
  - **Phân tích độ nhạy (Sensitivity):** Loại 16 điểm ảnh hưởng cao (`Cook's D > 4/N = 0,0160`, còn `n = 234`) cho `B1 = 0,258` (`95% CI: 0,113 – 0,403`; `p = 0,0006`); khi loại toàn bộ 33 đô thị vượt ngưỡng `Q3 + 1,5*IQR` trên cả 2 biến (`n = 217`), biến thiên còn lại hẹp nên `B1 = 0,020` (`95% CI: -0,106 – 0,147`; `p = 0,7515`).

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

- **Độc lập quan sát:** Mỗi bản ghi là 1 khu vực đô thị độc lập (`N = 250`), tuy nhiên các thành phố trong cùng một siêu vùng GBD chia sẻ đặc điểm nhân khẩu – kinh tế tương đồng nên cần mô hình đa biến hiệu chỉnh theo `gbd_superregion` trong `notebooks/03_inference.ipynb`.
- **Phân phối chuẩn & ngoại lai:** Dữ liệu đầu vào lệch phải rất mạnh (`pm25_ugm3`: `Skewness = 2,978`, `Kurtosis = 15,040`, giá trị cực trị lên tới `365,00 ug/m3`; `lc_rate_100k`: `Skewness = 1,209`), biểu đồ Boxplot ghi nhận nhiều đô thị ngoại lai ở Bắc Phi & Trung Đông, Châu Phi hạ Sahara và Nam Á. Do đó, sai số chuẩn OLS truyền thống (`SE = 0,056`) bị thu hẹp hơn so với sai số chuẩn Bootstrap (`SE_boot = 0,092`).
- **Tuyến tính & phương sai đồng nhất:** Kiểm định trên `notebooks/03_inference.ipynb` cho thấy phần dư vi phạm giả định phân phối chuẩn (`Shapiro-Wilk W = 0,8778`, `p = 2,84e-13`) và phương sai chưa đồng nhất (`Breusch-Pagan LM = 68,0198`, `p < 0,0001`), kèm `16` quan sát có chỉ số ảnh hưởng `Cook's D > 4/N = 0,0160`. Toàn bộ 4 đồ thị chẩn đoán (`Scatter + LOWESS`, `Residuals vs Fitted`, `Q-Q plot`, `Cook's distance`) đã xuất tại `reports/figures/Hinh_5_Chan_doan_gia_dinh.png`.
- **Kết luận chẩn đoán:** Do phần dư lệch chuẩn và phương sai không đồng nhất, nhóm sử dụng kết quả **Bootstrap 95% CI (`[0,055 ; 0,407]` trên SPSS; `[0,052 ; 0,400]` với `B = 10.000` trên Python)** kết hợp **mô hình đa biến hiệu chỉnh theo siêu vùng với sai số vững `HC3` (`B1 = 0,318`, `95% CI: [0,019 ; 0,617]`, `p = 0,037`)** làm bằng chứng chính thức.

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất; nếu không có, ghi Không áp dụng và lý do)

- **Không áp dụng.** Mô hình nghiên cứu là hồi quy tuyến tính ước lượng biến kết cục định lượng liên tục (`lc_rate_100k`, đơn vị `ca/100.000 dân`), không phải mô hình phân loại nhị phân hay dự báo xác suất mắc bệnh cấp cá thể nên không có đường cong hiệu chuẩn xác suất (Calibration curve) hay chỉ số Brier/Hosmer-Lemeshow. Thay vào đó, nhóm kiểm tra độ phù hợp của khoảng ước lượng thông qua so sánh `95% CI` tham số OLS với `95% CI` Bootstrap phi tham số.

**Hệ quả của sai lầm** (âm tính giả, dương tính giả hoặc sai số đo trong bối cảnh lâm sàng)

- **Sai số ước lượng dương quá mức (tương tự Dương tính giả ở cấp chính sách):** Nếu khoảng tin cậy hệ số góc bị ước lượng quá hẹp hoặc thiên lệch tăng (do bỏ qua ngoại lai/lệch chuẩn), nhà hoạch định chính sách có thể phân bổ nguồn lực y tế lệch trọng tâm chỉ dựa vào nồng độ PM2.5 mà bỏ qua yếu tố nền như hút thuốc lá hoặc già hóa dân số.
- **Sai số ước lượng âm hoặc bỏ sót tác động (tương tự Âm tính giả ở cấp cộng đồng):** Với `R^2 = 0,036`, nếu hiểu nhầm `R^2` thấp là "PM2.5 không quan trọng" hoặc dùng một hệ số trung bình toàn cầu áp cho các siêu đô thị Đông Á (nơi `lc_rate_100k` trung bình đạt `8,05 ca/100.000 dân`), các cơ quan y tế có thể đánh giá thấp mức độ khẩn cấp của việc siết chuẩn phát thải PM2.5 và tầm soát sớm ung thư phổi (LDCT) tại khu vực nguy cơ cao.
- **Hệ quả từ dữ liệu mô hình hóa GBD:** Các biến tử vong (`pm_deaths_total`, `pct_lc`) là ước tính từ mô hình gánh nặng bệnh tật chứ không phải số đo bệnh viện trực tiếp từng ca, nên sai số đo lường ở các vùng thiếu hệ thống đăng ký tử vong chuẩn xác (như Châu Phi hạ Sahara hay một phần Nam Á) có thể làm giảm độ tin cậy tuyệt đối của khoảng ước lượng.

**Giới hạn** (phạm vi không được suy rộng)

- **Ngụy biện sinh thái (Ecological fallacy):** Dữ liệu tổng hợp ở cấp độ thành phố (`N = 250`), tuyệt đối **không suy diễn** hệ số `beta_1 = 0,171 ca/100.000 dân` thành nguy cơ tử vong trực tiếp cho một cá nhân cụ thể khi phơi nhiễm thêm `10 ug/m3` PM2.5.
- **Thiếu biến gây nhiễu cá thể và vùng:** Mô hình đơn biến chưa kiểm soát tỷ lệ hút thuốc lá, cấu trúc tháp tuổi dân số, phơi nhiễm khói bếp nhiên liệu rắn, thành phần hóa học khác nhau của bụi mịn (bụi khoáng sa mạc ở Bắc Phi so với bụi đốt nhiên liệu hóa thạch ở Đông Á) và tiếp cận chẩn đoán y tế giữa các quốc gia.
- **Phạm vi thời gian và không gian:** Số liệu phản ánh lát cắt năm `2016` tại `250` khu vực đô thị lớn; không tự động suy rộng cho khu vực nông thôn hoặc các giai đoạn sau khi chính sách kiểm soát khí thải đã thay đổi mạnh.

## Tiêu chí đạt

- Mọi chỉ số chính có khoảng tin cậy hoặc nêu lý do không có.

## Lỗi thường gặp

- Chỉ báo p-value.
- Đánh giá mô hình trên chính dữ liệu khớp mà không nói rõ.
