# 01. Câu hỏi lâm sàng
## Bối cảnh

**Bối cảnh** (thực trạng y tế hoặc kỹ thuật và khoảng trống tri thức)

- **Thực trạng y tế:** Ô nhiễm bụi mịn PM2.5 tại các khu vực đô thị là một trong những yếu tố nguy cơ môi trường hàng đầu gây tử vong sớm toàn cầu, đặc biệt là ung thư phổi (khí quản, phế quản và phổi). Theo dữ liệu gánh nặng bệnh tật đô thị toàn cầu của Anenberg et al. (2019) (Figshare Dataset, DOI: `https://doi.org/10.6084/m9.figshare.7871747`), mức độ phơi nhiễm PM2.5 và tỉ suất tử vong do ung thư phổi quy cho PM2.5 biến thiên rất mạnh giữa các khu vực đô thị trên thế giới.
- **Khoảng trống tri thức:** Nhiều báo cáo dịch tễ học chỉ trình bày ước lượng điểm (point estimate) về số ca tử vong hoặc tỉ suất tử vong trung bình mà chưa lượng hóa đầy đủ **độ bất định thông qua khoảng tin cậy (Confidence Interval - CI)** cho tỉ suất tử vong ung thư phổi trên 100.000 dân và hệ số độ dốc liên kết giữa nồng độ PM2.5 với gánh nặng ung thư phổi giữa các siêu vùng địa lý - kinh tế khác nhau.

**Các bên liên quan** (ai hưởng lợi hoặc chịu tác động)

- **Người dân đô thị:** Nhóm trực tiếp chịu phơi nhiễm bụi mịn PM2.5 hằng ngày và hưởng lợi từ các chính sách kiểm soát chất lượng không khí.
- **Cơ quan hoạch định chính sách y tế công cộng và môi trường:** Sử dụng khoảng tin cậy của gánh nặng bệnh tật làm cơ sở khoa học để thiết lập ngưỡng tiêu chuẩn chất lượng không khí (như khuyến cáo của WHO) và phân bổ nguồn lực y tế dự phòng.
- **Cán bộ y tế và nhà nghiên cứu dịch tễ học môi trường:** Tham chiếu các ước lượng định lượng chuẩn hóa cấp độ đô thị phục vụ sàng lọc và đánh giá nguy cơ ung thư phổi theo vùng.

## Câu hỏi

**Quần thể** (đối tượng và tiêu chí chọn, loại)

- **Quần thể nghiên cứu:** N = 250 khu vực đô thị lớn trên toàn cầu (lát cắt năm 2016) thuộc 7 siêu vùng của hệ thống phân loại Gánh nặng Bệnh tật Toàn cầu (GBD), được trích xuất trong bộ dữ liệu sạch `data/processed/Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv`.
- **Tiêu chí chọn:** Tất cả các khu vực đô thị có đầy đủ thông tin định danh (`city_id`, `city`, `country`, `gbd_superregion`), dân số năm 2016 (`pop_2016 > 0`), nồng độ bụi mịn PM2.5 có trọng số dân số (`pm25_ugm3`) và ước tính tử vong quy cho PM2.5.
- **Tiêu chí loại:** Các bản ghi trùng lặp hoặc thiếu dữ liệu ở bất kỳ biến phân tích chính nào (thực tế kiểm toán ghi nhận 0 bản ghi bị loại, giữ nguyên toàn bộ 250 đô thị).

**Can thiệp hoặc phơi nhiễm** (PICO hoặc PECO; phép đo mới nếu là nghiên cứu đo lường)

- **Yếu tố phơi nhiễm (Exposure - PECO):** Mức độ phơi nhiễm bụi mịn PM2.5 trung bình năm có trọng số dân số tại mỗi khu vực đô thị (`pm25_ugm3`, đơn vị `ug/m3`), đồng thời chuẩn hóa theo mỗi bậc tăng thêm `10 ug/m3` (`pm25_per10 = pm25_ugm3 / 10`).

**So sánh** (nhóm hoặc phương pháp tham chiếu)

- **Nhóm/Mức tham chiếu:** So sánh chéo giữa các khu vực đô thị có mức phơi nhiễm PM2.5 thấp hơn so với các đô thị có mức phơi nhiễm cao hơn (mỗi chênh lệch `10 ug/m3`), đồng thời đối chiếu sự khác biệt theo 7 siêu vùng GBD (`region_code` từ 1 đến 7, lấy siêu vùng Thu nhập cao - `High-income` làm nhóm tham chiếu).

**Kết cục** (biến đo, đơn vị, thời điểm)

- **Kết cục chính (Primary Outcome):** Tỉ suất tử vong sớm do ung thư phổi quy cho PM2.5 chuẩn hóa trên 100.000 dân (`lc_rate_100k = (lc_deaths / pop_2016) * 100000`, đơn vị `ca tử vong / 100.000 dân`) tại lát cắt năm 2016.
- **Kết cục phụ (Secondary Outcome):** Số ca tử vong tuyệt đối do ung thư phổi quy cho PM2.5 (`lc_deaths`, đơn vị `ca`) và tỷ trọng tử vong ung thư phổi trong tổng tử vong do PM2.5 (`pct_lc`, đơn vị `tỷ lệ thập phân 0..1`).

**Câu hỏi nghiên cứu** (một câu hỏi chính)

- Trong số N = 250 khu vực đô thị toàn cầu năm 2016, ước lượng khoảng tin cậy 95% của tỉ suất tử vong sớm do ung thư phổi quy cho PM2.5 (`lc_rate_100k`) là bao nhiêu, và mức tăng thêm mỗi `10 ug/m3` nồng độ PM2.5 (`pm25_per10`) liên kết như thế nào (kèm khoảng tin cậy 95%) với tỉ suất tử vong này khi xét trên toàn cầu cũng như phân tầng theo 7 siêu vùng GBD?

## Giả thuyết và tác động

**Giả thuyết H0 và Ha** (nếu câu hỏi là ước lượng, nêu đại lượng cần ước lượng và ngưỡng chấp nhận)

- **Đại lượng cần ước lượng chính:**
  1. Giá trị trung bình quần thể (mu) và **khoảng tin cậy 95% (95% CI)** của tỉ suất tử vong ung thư phổi quy cho PM2.5 (`lc_rate_100k`) trên toàn bộ 250 đô thị và trong từng siêu vùng GBD.
  2. Hệ số hồi quy tuyến tính (beta_1) và **khoảng tin cậy 95% (95% CI)** biểu thị mức thay đổi của `lc_rate_100k` ứng với mỗi mức tăng `10 ug/m3` của `pm25_per10`.
- **Giả thuyết kiểm định bổ trợ (mức ý nghĩa alpha = 0,05):**
  - **Giả thuyết không (H0):** Không có mối liên kết tuyến tính có ý nghĩa thống kê giữa nồng độ bụi mịn PM2.5 (`pm25_per10`) và tỉ suất tử vong ung thư phổi (`lc_rate_100k`) tại các đô thị (beta_1 = 0, khoảng tin cậy 95% của beta_1 chứa giá trị 0).
  - **Giả thuyết đối (Ha):** Có mối liên kết dương có ý nghĩa thống kê giữa nồng độ PM2.5 và tỉ suất tử vong ung thư phổi tại các đô thị (beta_1 > 0, cận dưới của khoảng tin cậy 95% lớn hơn 0; ngưỡng chấp nhận ý nghĩa thống kê p < 0,05).

**Tác động kỳ vọng** (kết quả giúp cải thiện điều gì, trong giới hạn nào)

- **Giá trị ứng dụng:** Cung cấp các khoảng ước lượng định lượng (95% CI) trực quan, có độ tin cậy thống kê về gánh nặng ung thư phổi do bụi mịn PM2.5 tại 250 đô thị, giúp xác định nhóm siêu vùng đô thị chịu gánh nặng cao nhất để ưu tiên các biện pháp giảm phát thải và sàng lọc ung thư phổi sớm.
- **Giới hạn nghiên cứu:** Đây là nghiên cứu quan sát sinh thái học (ecological cross-sectional study) ở cấp độ tổng hợp đô thị năm 2016; kết quả phản ánh mối liên kết thống kê ở cấp quần thể đô thị, không suy diễn quan hệ nhân quả ở cấp độ cá nhân và chưa hiệu chỉnh trực tiếp các yếu tố nhiễu cá thể như tỷ lệ hút thuốc lá tại từng thành phố.
