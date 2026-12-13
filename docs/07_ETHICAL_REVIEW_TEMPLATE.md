# 07. Đánh giá đạo đức

## Phần A. Sàng lọc

**Có dữ liệu về người không** (loại dữ liệu)

- **Có dữ liệu về người (dữ liệu tổng hợp quần thể đô thị):** Bộ dữ liệu từ Anenberg et al. (2019) chỉ chứa số liệu **tổng hợp cấp độ khu vực đô thị** (`N = 250` thành phố: quy mô dân số `pop_2016`, nồng độ PM2.5 `pm25_ugm3`, và ước tính số ca tử vong mô hình hóa ở cấp thành phố), **không chứa hồ sơ bệnh án hay dữ liệu cấp cá nhân**.

**Quyền sử dụng và chấp thuận** (giấy phép, hội đồng đạo đức, chấp thuận tham gia)

- Dữ liệu được công bố công khai trên kho Figshare (`https://doi.org/10.6084/m9.figshare.7871747`) theo giấy phép **CC BY 4.0** (cho phép tái sử dụng cho mục đích nghiên cứu/giáo dục khi trích dẫn nguồn gốc). Do sử dụng dữ liệu tổng hợp thứ cấp công khai không can thiệp lên đối tượng người, nghiên cứu không cần xin chấp thuận lại của Hội đồng đạo đức hay thỏa thuận hạn chế dữ liệu (DUA).

**Nguy cơ định danh** (biến có thể tái định danh và cách xử lý)

- **Không có nguy cơ tái định danh cá nhân:** Không tồn tại mã bệnh nhân, họ tên, ngày sinh, giới tính, địa chỉ cư trú hay đặc điểm nhân khẩu cá thể nào (`0` biến PII/PHI theo HIPAA/GDPR). Các biến địa lý (`city`, `lat`, `lon`, `country`) chỉ xác định tên đô thị lớn và quốc gia ở mức độ công khai, không thể truy ngược tới bất kỳ cá nhân nào.

## Phần B. Đánh giá đầy đủ

**Riêng tư và bảo mật** (biện pháp đã thực hiện theo quy định áp dụng)

- Toàn bộ tệp dữ liệu gốc và dữ liệu sạch (`Anenberg_NS_2019_supplemental_data.csv`, `Du_lieu_PM25_UngThuPhoi_250_ThanhPho_SPSS.csv`) chỉ chứa số liệu tổng hợp cấp độ thành phố, đã loại bỏ hoàn toàn thông tin định danh cá nhân (0 trường PII/PHI theo HIPAA/GDPR).
- Tuyệt đối không đưa dữ liệu cá nhân hay khóa API nhạy cảm vào mã nguồn, nhật ký prompt (`prompts/PROMPT_LOG.md`) hoặc báo cáo; dữ liệu thô được khai báo loại trừ khỏi Git qua `.gitignore` theo quy ước quản lý kho lưu trữ của nhóm.

**Công bằng và sai lệch** (kết quả theo phân nhóm, giới hạn cỡ mẫu phân nhóm)

- **Chênh lệch cỡ mẫu và độ rộng 95% CI giữa 7 siêu vùng:** Các siêu vùng có cỡ mẫu chênh lệch đáng kể: *Đông Nam Á, Đông Á & Châu Đại Dương* (`n = 69`) và *Các nước thu nhập cao* (`n = 69`) có khoảng tin cậy tương đối hẹp, trong khi *Trung Âu, Đông Âu & Trung Á* (`n = 14`), *Châu Phi hạ Sahara* (`n = 15`) và *Bắc Phi & Trung Đông* (`n = 18`) có cỡ mẫu nhỏ và độ phân tán rộng (ví dụ PM2.5 tại Châu Phi hạ Sahara có `95% CI: 38,31 – 131,95 ug/m3`). Do đó, nhóm tránh kết luận vội vàng về sự công bằng giữa các nhóm nhỏ mà chỉ diễn giải kèm độ rộng `95% CI`.
- **Sai lệch ghi nhận dịch tễ (Surveillance & Reporting Bias):** Tỉ suất tử vong ung thư phổi rất thấp tại Châu Phi hạ Sahara (`0,78 ca/100.000 dân`) và Nam Á (`1,79 ca/100.000 dân`) một phần phản ánh dân số trẻ và tỷ lệ chẩn đoán/ghi nhận ung thư phổi còn hạn chế, chứ không có nghĩa là mức PM2.5 cao (`81–85 ug/m3`) tại đây an toàn. Việc nêu rõ nguyên nhân dịch tễ này giúp tránh hiểu sai gây bất công trong phân bổ chính sách môi trường.

**An toàn khi triển khai** (vai trò hỗ trợ, giám sát của người chuyên môn)

- Kết quả nghiên cứu **không phải hệ thống chẩn đoán y khoa tự động** cho bệnh nhân mà chỉ đóng vai trò tài liệu tham khảo dịch tễ học hỗ trợ hoạch định chính sách y tế công cộng và sàng lọc nguy cơ cộng đồng.
- Mọi đề xuất chính sách (như lồng ghép kiểm soát phát thải PM2.5 hoặc triển khai tầm soát sớm ung thư phổi bằng LDCT cho nhóm nguy cơ cao) đều cần sự thẩm định của chuyên gia dịch tễ học, bác sĩ chuyên khoa hô hấp – ung bướu và cơ quan quản lý môi trường địa phương (`Human-in-the-loop`).

## Tiêu chí đạt

- Phần A hoàn thành trước khi phân tích dữ liệu về người.

## Lỗi thường gặp

- Cho rằng bỏ tên là đã ẩn danh.
- Kết luận công bằng từ phân nhóm quá nhỏ.
