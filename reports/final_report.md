# Ước lượng khoảng tin cậy cho tác động của bụi mịn PM2.5 đến sự gia tăng tỉ lệ tử vong do ung thư phổi

**Đại học Bách khoa Hà Nội — Trường Điện - Điện tử**

**Tác giả:**
- Nguyễn Thị Phương Thảo — Trường Điện – Điện tử, Đại học Bách khoa Hà Nội — MSSV: 202414577
- Trần Anh Vũ — Trường Điện – Điện tử, Đại học Bách khoa Hà Nội — vu.trananh@hust.edu.vn
- Dương Đại Phát — Trường Điện – Điện tử, Đại học Bách khoa Hà Nội — MSSV: 202414560
- Hoàng Quang Huy — Trường Điện – Điện tử, Đại học Bách khoa Hà Nội — huy.hoangquang@hust.edu.vn

---

## Tóm tắt

Bụi mịn PM2.5 là tác nhân đã được xác nhận gây ung thư phổi, nhưng gánh nặng ở quy mô đô thị thường được trình bày bằng ước lượng điểm. Nghiên cứu này ước lượng khoảng tin cậy (CI) 95% cho mối liên quan giữa nồng độ PM2.5 và tỉ suất tử vong do ung thư phổi quy cho PM2.5 tại 250 đô thị thuộc 7 siêu vùng GBD, dựa trên dữ liệu mở năm 2016 của Anenberg và cộng sự. CI 95% của giá trị trung bình được tính theo phân phối t. Mô hình hồi quy tuyến tính đơn biến được kiểm tra bằng Bootstrap 1.000 mẫu, sau đó mở rộng thành mô hình đa biến có biến giả siêu vùng. Nồng độ PM2.5 trung bình là 44,30 µg/m³ (CI 95%: 38,90–49,69) và tỉ suất tử vong trung bình là 4,14 ca/100.000 dân (CI 95%: 3,65–4,63). Mỗi 10 µg/m³ PM2.5 tăng thêm đi kèm mức tăng 0,171 ca/100.000 dân ở mô hình đơn biến (CI 95% OLS: 0,060–0,282; Bootstrap: 0,055–0,407) và 0,318 ca/100.000 dân khi kiểm soát siêu vùng (CI 95%: 0,220–0,416), trong khi R² tăng từ 3,6% lên 55,3%. Mối liên quan dương có ý nghĩa thống kê ở cả hai mô hình, nhưng độ lớn phụ thuộc rõ vào khu vực và chưa thể diễn giải thành quan hệ nhân quả ở cấp cá nhân.

**Từ khóa:** PM2.5, ung thư phổi, khoảng tin cậy, Bootstrap, hồi quy tuyến tính.

---

## Đặt vấn đề

Ung thư phổi là nguyên nhân gây tử vong do ung thư hàng đầu thế giới, với khoảng 1,8 triệu ca tử vong trong năm 2022, chiếm 18,7% tổng số ca tử vong do ung thư [1]. Bên cạnh thuốc lá, ô nhiễm không khí là một yếu tố nguy cơ quan trọng. Năm 2013, Cơ quan Nghiên cứu Ung thư Quốc tế (IARC) xếp ô nhiễm không khí ngoài trời và bụi mịn vào Nhóm 1, tức nhóm tác nhân gây ung thư ở người [2]. Về cơ chế, bụi mịn PM2.5 đi sâu vào phổi, kích hoạt phản ứng viêm và tạo điều kiện cho các tế bào biểu mô đã mang sẵn đột biến phát triển thành khối u [3].

Mức phơi nhiễm hiện nay vượt xa khuyến nghị. Tổ chức Y tế Thế giới (WHO) đề xuất ngưỡng trung bình năm của PM2.5 là 5 µg/m³ từ năm 2021 [4], trong khi khoảng 86% cư dân đô thị toàn cầu sống ở nơi vượt cả ngưỡng cũ 10 µg/m³ của năm 2005 [5].

Nhiều nghiên cứu đã lượng hóa mối liên quan này. Phân tích gộp 18 nghiên cứu của Hamra và cộng sự cho thấy nguy cơ ung thư phổi tăng 9% khi PM2.5 tăng 10 µg/m³, với nguy cơ tương đối 1,09 (CI 95%: 1,04–1,14) [6]. Dự án ESCAPE trên 17 đoàn hệ châu Âu ghi nhận tỉ số nguy hại 1,18 cho mỗi 5 µg/m³, nhưng CI 95% là 0,96–1,46, tức vẫn chứa giá trị 1 [7]. Ví dụ này cho thấy nếu chỉ đọc ước lượng điểm thì rất dễ kết luận quá mức. Ở quy mô gánh nặng bệnh tật, Burnett và cộng sự xây dựng hàm phơi nhiễm – đáp ứng tích hợp (IER) [8], và Anenberg và cộng sự áp dụng hàm này để ước tính số ca tử vong quy cho PM2.5 tại 250 đô thị lớn [9]. Theo dữ liệu GBD 2019, khoảng 0,31 triệu ca tử vong do ung thư phổi được quy cho PM2.5 ngoài trời, trong đó Đông Á chiếm hơn một nửa [10].

Tuy vậy, các ước tính ở cấp đô thị thường gộp nhiều nhóm bệnh, nên phần đóng góp riêng của ung thư phổi ít được phân tích kèm khoảng tin cậy. Dữ liệu đô thị cũng có độ biến thiên lớn, phân bố lệch và nhiều điểm ngoại lai, có thể làm các ước lượng tham số truyền thống kém tin cậy.

Nghiên cứu này hướng tới ba mục tiêu: (1) ước lượng CI 95% cho nồng độ PM2.5, tỉ suất tử vong do ung thư phổi quy cho PM2.5 và tỷ trọng của ung thư phổi, trên toàn mẫu và theo 7 siêu vùng GBD; (2) lượng hóa mối liên quan giữa PM2.5 và tỉ suất tử vong bằng hồi quy tuyến tính đơn biến, kiểm tra độ vững bằng Bootstrap; (3) mở rộng sang hồi quy đa biến để kiểm soát khác biệt giữa các siêu vùng. Kết quả nhằm bổ sung bằng chứng định lượng cho việc kiểm soát phát thải đô thị và sàng lọc sớm ung thư phổi.

---

## Phương pháp

Quy trình nghiên cứu gồm ba giai đoạn chính: chuẩn bị dữ liệu, mô tả dữ liệu và ước lượng khoảng tin cậy cho các tham số (Hình 1).

![Hình 1. Sơ đồ quy trình nghiên cứu](figures/hinh-1-so-do-quy-trinh.png)

*Hình 1. Sơ đồ quy trình nghiên cứu*

### A. Mô tả tệp dữ liệu

Nhóm rà soát các nghiên cứu tổng quan toàn cầu, loại những bài chỉ công bố số liệu tổng hợp, rồi chọn bộ dữ liệu mở đi kèm bài báo của Anenberg và cộng sự trên tạp chí Scientific Reports [9]. Bộ dữ liệu gồm 250 đô thị tại 73 quốc gia và vùng lãnh thổ, chia thành 7 siêu vùng GBD, có 19 trường và không có giá trị khuyết. Các trường thuộc bốn nhóm: định danh và tọa độ; dân số và phơi nhiễm PM2.5; tổng số ca tử vong quy cho PM2.5; và tỷ trọng của 5 nhóm bệnh trong tổng số ca này, trong đó có ung thư phổi.

Cần lưu ý rằng số ca tử vong trong dữ liệu gốc không phải số đếm trực tiếp. Chúng được tính từ nồng độ PM2.5, dân số, tỉ suất bệnh nền cấp quốc gia và hàm IER [9]. Đặc điểm này ảnh hưởng đến cách diễn giải kết quả hồi quy và được bàn ở mục III.E.

### B. Tiền xử lý dữ liệu

Quá trình tiền xử lý gồm ba bước. Bước 1, làm sạch: bỏ cột cluster trùng lặp và giữ nguyên các điểm ngoại lai, vì chúng phản ánh mức ô nhiễm thực tế của đô thị. Bước 2, chuẩn hóa: đổi tên biến theo quy tắc của SPSS và chuyển phần trăm về số thực trong khoảng [0; 1]. Bước 3, tạo các biến dẫn xuất như trong Bảng 1.

**Bảng 1: Các biến sử dụng trong phân tích**

| Biến | Định nghĩa | Vai trò |
|---|---|---|
| pm25_ugm3 | Nồng độ PM2.5 trung bình năm (µg/m³) | Biến gốc |
| pct_lc | Tỷ trọng ung thư phổi trong tổng số ca tử vong quy cho PM2.5 | Biến gốc |
| pm25_per10 | pm25_ugm3 / 10 | Biến độc lập |
| lc_deaths | pm_deaths_total × pct_lc | Biến trung gian |
| lc_rate_100k | (lc_deaths / pop_2016) × 100.000 | Biến phụ thuộc |
| region_code | Mã siêu vùng GBD, từ 1 đến 7 | Phân tầng |
| Region_1 đến Region_7 | Biến giả 0/1; Region_1 (Trung Âu, Đông Âu và Trung Á) là nhóm tham chiếu | Biến kiểm soát |

### C. Ước lượng khoảng tin cậy cho giá trị trung bình

Phân bố của từng biến được mô tả bằng trung bình, độ lệch chuẩn (SD), trung vị, khoảng tứ phân vị (IQR), hệ số bất đối xứng và biểu đồ hộp. CI 95% của giá trị trung bình được tính theo phân phối t:

![Công thức 1](figures/congthuc-1.png)

**(1)**

trong đó x̄ là trung bình mẫu, s là độ lệch chuẩn mẫu và n là số đô thị. Công thức (1) được áp dụng cho toàn mẫu (N = 250) và cho từng siêu vùng.

### D. Mô hình hồi quy

#### 1. Hồi quy tuyến tính đơn biến

Mô hình được ước lượng bằng phương pháp bình phương nhỏ nhất (OLS):

![Công thức 2](figures/congthuc-2.png)

**(2)**

trong đó Y là lc_rate_100k, X là pm25_per10 và ε là sai số ngẫu nhiên.

Hệ số β1 cho biết mức thay đổi của tỉ suất tử vong, tính bằng số ca trên 100.000 dân, khi PM2.5 tăng 10 µg/m³. Do y văn đã xác định PM2.5 làm tăng nguy cơ ung thư phổi [2], [6], nhóm kiểm định một phía: H0: β1 ≤ 0 với đối thuyết Ha: β1 > 0, ở mức ý nghĩa α = 0,05. SPSS báo cáo trị số p hai phía, nên khi hệ số ước lượng mang dấu dương, trị số p một phía bằng một nửa giá trị này.

#### 2. Kiểm tra độ vững bằng Bootstrap

Sai số chuẩn OLS dựa trên giả định phần dư có phương sai không đổi và gần chuẩn, trong khi dữ liệu ở đây lệch và có ngoại lai. Vì vậy nhóm dùng Bootstrap [11]: lấy ngẫu nhiên có hoàn lại 250 đô thị từ mẫu gốc, ước lượng lại β1, và lặp lại B = 1.000 lần (Hình 2). CI 95% là khoảng giữa phân vị 2,5% và 97,5% của các giá trị thu được:

![Công thức 3](figures/congthuc-3.png)

**(3)**

![Hình 2. Phương pháp Bootstrap cho hệ số hồi quy β1](figures/hinh-2-bootstrap.png)

*Hình 2. Phương pháp Bootstrap cho hệ số hồi quy β1*

#### 3. Hồi quy tuyến tính đa biến

Để tách ảnh hưởng của khu vực, mô hình (2) được bổ sung 6 biến giả siêu vùng:

![Công thức 4](figures/congthuc-4.png)

**(4)**

trong đó Dj là biến giả Region_j và Region_1 là nhóm tham chiếu. Khi đó β1 là mức thay đổi của tỉ suất tử vong giữa các đô thị trong cùng một siêu vùng. Hai mô hình được so sánh qua CI 95% của β1, R² và R² hiệu chỉnh.

---

## Kết quả

### A. Đặc điểm phơi nhiễm và gánh nặng trên toàn mẫu

Nồng độ PM2.5 trung bình là 44,30 µg/m³ (Bảng 2). Ngay cả cận dưới của CI 95%, 38,90 µg/m³, cũng cao gấp gần 8 lần ngưỡng 5 µg/m³ của WHO. Tỉ suất tử vong do ung thư phổi quy cho PM2.5 trung bình là 4,14 ca/100.000 dân. Ung thư phổi chiếm trung bình 7,75% tổng số ca tử vong quy cho PM2.5, gần với mức khoảng 7% mà nghiên cứu gốc ước tính cho toàn cầu [9].

**Bảng 2: Thống kê mô tả và khoảng tin cậy 95% trên toàn mẫu (N = 250)**

| Chỉ số | PM2.5 (µg/m³) | Tỉ suất tử vong (ca/100.000 dân) | Tỷ trọng ung thư phổi (%) |
|---|---|---|---|
| Trung bình | 44,30 | 4,14 | 7,75 |
| Độ lệch chuẩn | 43,30 | 3,91 | 5,00 |
| CI 95% | 38,90–49,69 | 3,65–4,63 | 7,13–8,37 |
| Trung vị | 28,50 | 2,42 | 7,00 |
| IQR | 49,00 | 4,22 | 9,00 |
| Min–Max | 5,00–365,00 | 0,13–15,15 | 1,00–20,00 |

Cả PM2.5 (hệ số bất đối xứng 2,98) và tỉ suất tử vong (1,21) đều lệch phải. Trung bình cao hơn hẳn trung vị do một số đô thị có giá trị rất lớn (Hình 3). Vì vậy trung vị và IQR được báo cáo kèm trung bình, và Bootstrap được dùng để kiểm tra mô hình hồi quy.

![Hình 3. Biểu đồ hộp của nồng độ PM2.5 (trái) và tỉ suất tử vong do ung thư phổi quy cho PM2.5 (phải) trên 250 đô thị](figures/hinh-3-bieudohop-toanmau.png)

*Hình 3. Biểu đồ hộp của nồng độ PM2.5 (trái) và tỉ suất tử vong do ung thư phổi quy cho PM2.5 (phải) trên 250 đô thị*

### B. Phân tầng theo 7 siêu vùng GBD

Ba siêu vùng có PM2.5 trung bình cao nhất là Châu Phi hạ Sahara (85,13 µg/m³), Bắc Phi và Trung Đông (83,72) và Nam Á (81,68). CI 95% của ba vùng này chồng lấn nhau (Bảng 3, Hình 4), nên chưa đủ cơ sở để kết luận vùng nào ô nhiễm nhất. Riêng CI của Châu Phi hạ Sahara rất rộng (38,31–131,95) do chỉ có 15 đô thị và một điểm cực trị 365 µg/m³ (Hình 5).

**Bảng 3: Trung bình ± SD và khoảng tin cậy 95% theo 7 siêu vùng GBD (N = 250)**

| Siêu vùng GBD | n | PM2.5 (µg/m³) | Tỉ suất tử vong (ca/100.000) | Tỷ trọng ung thư phổi (%) |
|---|---|---|---|---|
| 1. Trung Âu, Đông Âu và Trung Á | 14 | 28,93 ± 13,87 (20,92–36,93) | 5,39 ± 3,61 (3,31–7,48) | 6,57 (3,97–9,17) |
| 2. Các nước thu nhập cao | 69 | 13,87 ± 5,99 (12,43–15,31) | 3,80 ± 1,52 (3,44–4,16) | 11,09 (10,37–11,80) |
| 3. Mỹ Latinh và Caribe | 34 | 21,12 ± 8,56 (18,13–24,10) | 1,05 ± 0,49 (0,87–1,22) | 4,32 (3,87–4,78) |
| 4. Bắc Phi và Trung Đông | 18 | 83,72 ± 73,38 (47,23–120,21) | 2,16 ± 1,44 (1,44–2,87) | 5,39 (3,18–7,59) |
| 5. Nam Á | 31 | 81,68 ± 34,17 (69,15–94,21) | 1,79 ± 0,97 (1,43–2,14) | 2,42 (1,89–2,95) |
| 6. Đông Nam Á, Đông Á và Châu Đại Dương | 69 | 53,30 ± 25,84 (47,10–59,51) | 8,05 ± 4,82 (6,90–9,21) | 10,62 (9,45–11,80) |
| 7. Châu Phi hạ Sahara | 15 | 85,13 ± 84,54 (38,31–131,95) | 0,78 ± 0,75 (0,36–1,19) | 1,87 (1,15–2,59) |

![Hình 4. Trung bình và khoảng tin cậy 95% theo siêu vùng. Đường đứt nét là trung bình toàn mẫu](figures/hinh-4-ci-sieu-vung.png)

*Hình 4. Trung bình và khoảng tin cậy 95% theo siêu vùng. Đường đứt nét là trung bình toàn mẫu*

![Hình 5. Biểu đồ hộp nồng độ PM2.5 theo 7 siêu vùng GBD](figures/hinh-5-bieudohop-pm25-sieu-vung.png)

*Hình 5. Biểu đồ hộp nồng độ PM2.5 theo 7 siêu vùng GBD*

Thứ hạng về tỉ suất tử vong lại khác hẳn. Đông Nam Á, Đông Á và Châu Đại Dương có tỉ suất cao nhất, 8,05 ca/100.000 dân (CI 95%: 6,90–9,21), gần gấp đôi trung bình toàn mẫu (Hình 6). Khoảng này tách biệt với năm siêu vùng khác và chỉ chồng lấn một phần với Trung Âu, Đông Âu và Trung Á (3,31–7,48). Trong khi đó, Châu Phi hạ Sahara có tỉ suất thấp nhất, 0,78 ca/100.000 dân, dù nồng độ PM2.5 thuộc nhóm cao nhất.

![Hình 6. Biểu đồ hộp tỉ suất tử vong do ung thư phổi quy cho PM2.5 theo 7 siêu vùng GBD](figures/hinh-6-bieudohop-tisuat-sieu-vung.png)

*Hình 6. Biểu đồ hộp tỉ suất tử vong do ung thư phổi quy cho PM2.5 theo 7 siêu vùng GBD*

Sự lệch pha giữa phơi nhiễm và tử vong có thể liên quan đến ba yếu tố. Thứ nhất là cấu trúc tuổi: dân số trẻ có tỉ suất ung thư phổi nền thấp. Thứ hai là các yếu tố hiệp đồng như tỷ lệ hút thuốc ở nam giới và khói bếp từ nhiên liệu rắn. Thứ ba là thành phần bụi: bụi ở Bắc Phi và Trung Đông có nhiều khoáng sa mạc, còn bụi ở các đô thị công nghiệp Đông Á chứa nhiều sản phẩm đốt nhiên liệu hóa thạch. Dữ liệu hiện có không có các biến này, nên đây là giả thuyết cần kiểm chứng chứ không phải kết luận của nghiên cứu.

Tỷ trọng ung thư phổi cũng khác nhau rõ rệt (Hình 7). Các nước thu nhập cao có nồng độ PM2.5 thấp nhất nhưng tỷ trọng cao nhất, 11,09% (CI 95%: 10,37–11,80). Điều này cho thấy cơ cấu bệnh nền của từng khu vực chi phối kết quả mạnh không kém mức phơi nhiễm, và là lý do cần kiểm soát siêu vùng trong mô hình hồi quy.

![Hình 7. Biểu đồ hộp tỷ trọng ung thư phổi trong tổng số ca tử vong quy cho PM2.5 theo 7 siêu vùng GBD](figures/hinh-7-bieudohop-tytrong-sieu-vung.png)

*Hình 7. Biểu đồ hộp tỷ trọng ung thư phổi trong tổng số ca tử vong quy cho PM2.5 theo 7 siêu vùng GBD*

### C. Hồi quy đơn biến và kiểm tra Bootstrap

Kết quả được trình bày trong Bảng 4. Phương trình ước lượng là lc_rate_100k = 3,380 + 0,171 × pm25_per10, với R = 0,190, R² = 0,036 và F(1, 248) = 9,261 (p = 0,003). Mỗi 10 µg/m³ PM2.5 tăng thêm đi kèm 0,171 ca tử vong trên 100.000 dân, tương đương khoảng 4% tỉ suất trung bình của toàn mẫu. Trị số p một phía là 0,0013 < 0,05, và CI 95% nằm hoàn toàn ở miền dương, nên bác bỏ H0 và chấp nhận Ha: β1 > 0. Với Bootstrap, trị số p một phía là 0,022, vẫn nhỏ hơn 0,05.

**Bảng 4: Kết quả hồi quy đơn biến: OLS và Bootstrap (1.000 mẫu)**

| Đại lượng | Hệ số chặn (β0) | PM2.5, mỗi 10 µg/m³ (β1) |
|---|---|---|
| Hệ số | 3,380 | 0,171 |
| SE (OLS) | 0,349 | 0,056 |
| CI 95% (OLS) | 2,694–4,067 | 0,060–0,282 |
| t | 9,697 | 3,043 |
| p (OLS) | < 0,001 | 0,003 |
| SE (Bootstrap) | 0,361 | 0,092 |
| CI 95% (Bootstrap) | 2,580–3,956 | 0,055–0,407 |
| p (Bootstrap) | < 0,001 | 0,044 |

![Hình 8. Biểu đồ phân tán, đường hồi quy đơn biến và dải tin cậy 95% của giá trị trung bình](figures/hinh-8-phantan-hoiquy-donbien.png)

*Hình 8. Biểu đồ phân tán, đường hồi quy đơn biến và dải tin cậy 95% của giá trị trung bình*

Bootstrap giữ nguyên kết luận về chiều của mối liên quan, nhưng cho thấy OLS đánh giá thấp độ bất định. Sai số chuẩn Bootstrap là 0,092, gấp khoảng 1,6 lần sai số chuẩn OLS (0,056). CI Bootstrap rộng hơn và kéo dài về phía giá trị lớn (0,055–0,407), còn trị số p tăng từ 0,003 lên 0,044. Hình 8 gợi ý nguyên nhân: các đô thị tách thành hai nhánh, một nhánh có tỉ suất tăng nhanh theo PM2.5 và một nhánh gần như nằm ngang, cùng một số điểm PM2.5 rất cao nhưng tỉ suất thấp. Giả định phương sai không đổi vì thế khó được thỏa mãn, và CI Bootstrap là khoảng đáng tin cậy hơn để báo cáo.

R² = 0,036 nghĩa là riêng PM2.5 chỉ giải thích 3,6% biến thiên của tỉ suất tử vong giữa các đô thị. Trị số p nhỏ cho biết mối liên quan khó có thể do ngẫu nhiên, nhưng không có nghĩa là mô hình dự báo tốt. Hai nhánh trong Hình 8 cho thấy còn thiếu một biến quan trọng, và siêu vùng là ứng viên đầu tiên.

### D. Hồi quy đa biến có kiểm soát siêu vùng

Khi thêm biến siêu vùng, R² tăng từ 3,6% lên 55,3% và R² hiệu chỉnh đạt 54,0% (Bảng 5). Như vậy phần lớn khả năng giải thích đến từ khác biệt giữa các siêu vùng. Hệ số β1 tăng gần gấp đôi, từ 0,171 lên 0,318 ca/100.000 dân (CI 95%: 0,220–0,416), đồng thời CI hẹp hơn so với mô hình đơn biến (Hình 9).

**Bảng 5: So sánh mô hình đơn biến và đa biến**

| Đại lượng | Đơn biến | Đa biến (thêm 6 biến giả siêu vùng) |
|---|---|---|
| β1 (mỗi 10 µg/m³) | 0,171 | 0,318 |
| CI 95% của β1 | 0,060–0,282 | 0,220–0,416 |
| t (p) | 3,043 (0,003) | 6,332 (< 0,001) |
| R² | 3,6% | 55,3% |
| R² hiệu chỉnh | 3,2% | 54,0% |
| F toàn mô hình | F(1, 248) = 9,261; p = 0,003 | F(7, 242) = 42,746; p < 0,001 |

![Hình 9. Hệ số β1 và khoảng tin cậy 95% theo ba cách ước lượng](figures/hinh-9-beta1-ci.png)

*Hình 9. Hệ số β1 và khoảng tin cậy 95% theo ba cách ước lượng*

Việc β1 thay đổi mạnh cho thấy khu vực là yếu tố gây nhiễu theo hướng che lấp. Châu Phi hạ Sahara, Bắc Phi và Trung Đông, và Nam Á có PM2.5 cao nhưng tỉ suất tử vong thấp. Khi gộp chung, các vùng này kéo đường hồi quy nằm ngang và làm mối liên quan yếu đi. So sánh trong cùng siêu vùng loại bỏ phần chênh lệch đó nên mối liên quan hiện rõ hơn.

![Hình 10. Quan hệ giữa PM2.5 và tỉ suất tử vong theo từng siêu vùng, kèm R² của đường hồi quy riêng](figures/hinh-10-hoiquy-theo-vung.png)

*Hình 10. Quan hệ giữa PM2.5 và tỉ suất tử vong theo từng siêu vùng, kèm R² của đường hồi quy riêng*

Độ dốc cũng không giống nhau giữa các vùng (Hình 10). Mối liên quan tuyến tính rất chặt ở Đông Nam Á, Đông Á và Châu Đại Dương (R² = 0,867), ở mức trung bình tại các nước thu nhập cao (R² = 0,483), nhưng gần như không có ở Bắc Phi và Trung Đông (R² = 0,004) hay Trung Âu, Đông Âu và Trung Á (R² = 0,019). Giá trị 0,318 vì vậy nên được hiểu là mức trung bình của cả mẫu, không phải con số áp dụng được cho mọi khu vực.

---

## Bàn luận

### E. Thảo luận

Cả ba cách ước lượng đều cho CI 95% của β1 nằm trên 0, phù hợp với chiều của mối liên quan trong y văn (Bảng 6). Tuy nhiên, độ lớn không so sánh trực tiếp được: các nghiên cứu đoàn hệ báo cáo nguy cơ tương đối ở cấp cá nhân, còn nghiên cứu này báo cáo chênh lệch tuyệt đối của tỉ suất ở cấp đô thị.

**Bảng 6: Đối chiếu với một số nghiên cứu liên quan**

| Nghiên cứu | Thiết kế | Kết quả chính | Năm |
|---|---|---|---|
| Raaschou-Nielsen và cs. [7] | 17 đoàn hệ châu Âu | HR 1,18 (0,96–1,46) mỗi 5 µg/m³ | 2013 |
| Hamra và cs. [6] | Phân tích gộp 18 nghiên cứu | RR 1,09 (1,04–1,14) mỗi 10 µg/m³ | 2014 |
| Anenberg và cs. [9] | 250 đô thị, hàm IER, gộp 5 nhóm bệnh | Trung vị 39 ca/100.000 dân (13–125) | 2019 |
| Nghiên cứu này | 250 đô thị, OLS và Bootstrap, riêng ung thư phổi | β1 = 0,171 (Bootstrap: 0,055–0,407); kiểm soát vùng: 0,318 (0,220–0,416) | 2026 |

So với nghiên cứu gốc của Anenberg và cộng sự, nghiên cứu này có ba điểm bổ sung (Bảng 7): tách riêng ung thư phổi và quy đổi thành tỉ suất trên 100.000 dân, phân tầng CI 95% theo siêu vùng, và lượng hóa mối liên quan bằng hồi quy có kiểm tra Bootstrap.

**Bảng 7: So sánh với nghiên cứu gốc**

| Khía cạnh | Anenberg và cs. [9] | Nghiên cứu này |
|---|---|---|
| Kết cục | Gộp 5 nhóm bệnh, đối chiếu với phát thải CO2 | Riêng ung thư phổi |
| Chỉ số | Tỉ suất tử vong chung quy cho PM2.5 | Tỉ suất tử vong do ung thư phổi quy cho PM2.5 |
| Mô hình | Hàm IER phi tuyến | Hồi quy tuyến tính đơn biến và đa biến |
| Độ bất định | 1.000 lần rút tham số của hàm IER | CI theo phân phối t, CI của OLS và CI Bootstrap 1.000 mẫu |

Kết quả cần được đọc cùng các giới hạn sau.

Biến phụ thuộc có chứa thông tin của biến độc lập. Số ca tử vong trong dữ liệu gốc được tính từ chính nồng độ PM2.5 qua hàm IER [9], nên một phần mối liên quan dương là hệ quả của cách xây dựng dữ liệu. Nghiên cứu này mô tả gánh nặng ước tính thay đổi ra sao theo PM2.5 và theo vùng, chứ không phải bằng chứng độc lập rằng PM2.5 gây ung thư phổi. Bằng chứng nhân quả đến từ các nghiên cứu đoàn hệ và đánh giá của IARC [2], [6].

Các đô thị không hoàn toàn độc lập. Tỉ suất bệnh nền được lấy ở cấp quốc gia [9], nên các đô thị cùng nước có giá trị tương quan với nhau. Các CI ở trên, kể cả CI Bootstrap lấy mẫu theo từng đô thị, có thể hẹp hơn thực tế.

Thiết kế sinh thái cắt ngang. Dữ liệu chỉ phản ánh năm 2016 và ở cấp đô thị, nên không suy ra được nguy cơ cá nhân [12] và chưa tính đến thời gian tiềm ẩn nhiều năm của ung thư phổi. Mô hình cũng chưa kiểm soát tỷ lệ hút thuốc, cấu trúc tuổi và thu nhập.

Dạng hàm tuyến tính. Hàm IER có dạng cong, với mức tăng nguy cơ giảm dần ở nồng độ cao, nên đường thẳng không mô tả tốt các đô thị ô nhiễm nặng. Ngoài ra, Bootstrap mới được áp dụng cho mô hình đơn biến.

### Kết luận

Trên 250 đô thị toàn cầu, nồng độ PM2.5 trung bình là 44,30 µg/m³ (CI 95%: 38,90–49,69), cao gấp gần 9 lần ngưỡng khuyến nghị của WHO. Tỉ suất tử vong do ung thư phổi quy cho PM2.5 trung bình là 4,14 ca/100.000 dân (CI 95%: 3,65–4,63), cao nhất ở Đông Nam Á, Đông Á và Châu Đại Dương với 8,05 ca (CI 95%: 6,90–9,21).

Mỗi 10 µg/m³ PM2.5 tăng thêm đi kèm 0,171 ca/100.000 dân ở mô hình đơn biến (CI 95% Bootstrap: 0,055–0,407) và 0,318 ca/100.000 dân khi kiểm soát siêu vùng (CI 95%: 0,220–0,416; R² = 55,3%). Việc dùng khoảng tin cậy cho thấy hai điều mà ước lượng điểm không thể hiện: sai số chuẩn OLS đánh giá thấp độ bất định khi dữ liệu có ngoại lai, và khu vực là yếu tố gây nhiễu đáng kể.

Về thực tiễn, kết quả ủng hộ việc siết chuẩn phát thải PM2.5 và ưu tiên tầm soát ung thư phổi bằng chụp cắt lớp vi tính liều thấp (LDCT) cho nhóm nguy cơ cao, nhất là tại các đô thị Đông Á và Đông Nam Á. Các bước tiếp theo gồm bổ sung biến hút thuốc, tuổi và thu nhập, thêm tương tác giữa PM2.5 và siêu vùng, thử dạng hàm phi tuyến, áp dụng Bootstrap theo cụm quốc gia cho mô hình đa biến, và dùng số liệu tử vong quan sát được theo chuỗi thời gian.

---

## Tài liệu tham khảo

[1] F. Bray et al., "Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries," *CA: A Cancer Journal for Clinicians*, vol. 74, no. 3, pp. 229–263, 2024. DOI: [10.3322/caac.21834](https://doi.org/10.3322/caac.21834)

[2] D. Loomis et al., "The carcinogenicity of outdoor air pollution," *The Lancet Oncology*, vol. 14, no. 13, pp. 1262–1263, 2013. DOI: [10.1016/S1470-2045(13)70487-X](https://doi.org/10.1016/S1470-2045(13)70487-X)

[3] W. Hill et al., "Lung adenocarcinoma promotion by air pollutants," *Nature*, vol. 616, pp. 159–167, 2023. DOI: [10.1038/s41586-023-05874-3](https://doi.org/10.1038/s41586-023-05874-3)

[4] World Health Organization, *WHO global air quality guidelines: particulate matter (PM2.5 and PM10), ozone, nitrogen dioxide, sulfur dioxide and carbon monoxide*. Geneva: WHO, 2021. https://www.ncbi.nlm.nih.gov/books/NBK574591/

[5] V. A. Southerland et al., "Global urban temporal trends in fine particulate matter (PM2.5) and attributable health burdens: estimates from global datasets," *The Lancet Planetary Health*, vol. 6, no. 2, pp. e139–e146, 2022. DOI: [10.1016/S2542-5196(21)00350-8](https://doi.org/10.1016/S2542-5196(21)00350-8)

[6] G. B. Hamra et al., "Outdoor particulate matter exposure and lung cancer: a systematic review and meta-analysis," *Environmental Health Perspectives*, vol. 122, no. 9, pp. 906–911, 2014. DOI: [10.1289/ehp.1408092](https://doi.org/10.1289/ehp.1408092)

[7] O. Raaschou-Nielsen et al., "Air pollution and lung cancer incidence in 17 European cohorts: prospective analyses from the European Study of Cohorts for Air Pollution Effects (ESCAPE)," *The Lancet Oncology*, vol. 14, no. 9, pp. 813–822, 2013. DOI: [10.1016/S1470-2045(13)70279-1](https://doi.org/10.1016/S1470-2045(13)70279-1)

[8] R. T. Burnett et al., "An integrated risk function for estimating the global burden of disease attributable to ambient fine particulate matter exposure," *Environmental Health Perspectives*, vol. 122, no. 4, pp. 397–403, 2014. DOI: [10.1289/ehp.1307049](https://doi.org/10.1289/ehp.1307049)

[9] S. C. Anenberg, P. Achakulwisut, M. Brauer, D. Moran, J. S. Apte, and D. K. Henze, "Particulate matter-attributable mortality and relationships with carbon dioxide in 250 urban areas worldwide," *Scientific Reports*, vol. 9, art. 11552, 2019. Dữ liệu: https://figshare.com/articles/_/7871747. DOI: [10.1038/s41598-019-48057-9](https://doi.org/10.1038/s41598-019-48057-9)

[10] X. Yang, T. Zhang, X. Zhang, C. Chu, and S. Sang, "Global burden of lung cancer attributable to ambient fine particulate matter pollution in 204 countries and territories, 1990–2019," *Environmental Research*, vol. 204, art. 112023, 2022. DOI: [10.1016/j.envres.2021.112023](https://doi.org/10.1016/j.envres.2021.112023)

[11] B. Efron, "Bootstrap methods: another look at the jackknife," *The Annals of Statistics*, vol. 7, no. 1, pp. 1–26, 1979. DOI: [10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)

[12] H. Morgenstern, "Ecologic studies in epidemiology: concepts, principles, and methods," *Annual Review of Public Health*, vol. 16, pp. 61–81, 1995. DOI: [10.1146/annurev.pu.16.050195.000425](https://doi.org/10.1146/annurev.pu.16.050195.000425)
