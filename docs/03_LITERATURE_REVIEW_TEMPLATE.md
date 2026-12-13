# 03. Tổng quan y văn

## Tìm kiếm

**Chiến lược tìm kiếm** (từ khoá, toán tử Boolean, cơ sở dữ liệu, ngày tìm)

- **Cơ sở dữ liệu tìm kiếm:** PubMed/MEDLINE, PubMed Central (PMC), Google Scholar, ScienceDirect và kho dữ liệu mở Figshare.
- **Chuỗi từ khóa và toán tử Boolean:** `("PM2.5" OR "fine particulate matter" OR "ambient air pollution") AND ("lung cancer" OR "tracheal, bronchus, and lung cancer") AND ("mortality" OR "disease burden" OR "urban areas") AND ("confidence interval" OR "relative risk")`
- **Quy trình sàng lọc:** Nhóm đã thu thập và rà soát sơ bộ **30 bài báo khoa học** liên quan đến phơi nhiễm bụi mịn PM2.5 và ung thư phổi (tổng hợp trong hồ sơ tài liệu tham khảo của nhóm), sau đó bổ sung công trình gốc của bộ dữ liệu 250 đô thị (Anenberg et al., 2019) và chọn lọc ra **5 nghiên cứu định lượng cốt lõi** có đầy đủ khoảng tin cậy/khoảng bất định và mã DOI xác thực trên Crossref để đưa vào ma trận bằng chứng.
- **Thời gian thực hiện tìm kiếm:** Từ ngày 04/10/2026 đến cuối tháng 10 (sàng lọc sơ bộ 30 tài liệu y văn công bố bằng tiếng Anh giai đoạn 2002–2024, sau đó bổ sung công trình gốc Anenberg et al., 2019 và đối chiếu DOI hoàn chỉnh ở mốc M2).

**Công cụ AI đã dùng** (công cụ, mục đích; ghi vào prompts/)

- **Công cụ sử dụng:** Google Gemini và Elicit.
- **Mục đích sử dụng:** Hỗ trợ gợi ý tổ hợp từ khóa Boolean chuẩn dịch tễ học, tóm tắt cấu trúc phương pháp thống kê và chỉ số kết quả từ danh sách các bài báo nhóm thu thập, đồng thời định dạng bảng ma trận bằng chứng theo chuẩn Markdown. (Nhật ký truy vấn chi tiết được lưu tại `prompts/PROMPT_LOG.md`; nhóm tự đối chiếu lại toàn bộ thông tin bài báo gốc, không dùng AI tự tạo nguồn trích dẫn).

**Cách kiểm chứng trích dẫn** (đối chiếu thủ công tác giả, năm, DOI, số liệu gốc)

- Thành viên nhóm loại bỏ các bản ghi chưa rõ nguồn hoặc có sai lệch năm xuất bản trong bảng tổng hợp sơ bộ, sau đó truy cập trực tiếp từng liên kết DOI của 5 bài báo được chọn để đối chiếu trên trang thông tin chính thức (PubMed/MEDLINE, PubMed Central đối với các bài truy cập mở như Anenberg et al., 2019; Guo et al., 2020; hoặc trang công bố và phụ lục số liệu của tạp chí đối với Pope et al., 2002; Raaschou-Nielsen et al., 2013; Cui et al., 2015). Trong quá trình rà soát lại DOI, nhóm phát hiện và chỉnh sửa 2 mã DOI bị nhầm từ gợi ý ban đầu (`Cui et al., 2015` sửa thành `10.1093/eurpub/cku145` thay cho mã nhầm sang bài sinh học tế bào; `Guo et al., 2020` sửa thành `10.3390/ijerph17051481` thay cho mã nhầm bài thuốc trừ sâu `1479`).
- Đối chiếu thủ công 4 thông tin bắt buộc trước khi đưa vào ma trận: (1) Họ tên nhóm tác giả và năm xuất bản; (2) Thiết kế nghiên cứu và cỡ mẫu thực tế; (3) Giá trị ước lượng điểm và khoảng tin cậy 95% (95% CI) của nguy cơ tương đối (RR/HR) hoặc gánh nặng ung thư phổi quy cho PM2.5; (4) Xác thực mã DOI hoạt động chính xác trên hệ thống Crossref.

## Bằng chứng

**Ma trận bằng chứng** (bảng: Tác giả/Năm, Thiết kế, Cỡ mẫu, Phương pháp, Kết quả chính, Hạn chế, DOI)

| Tác giả / Năm | Thiết kế | Cỡ mẫu | Phương pháp | Kết quả chính | Hạn chế | DOI |
|---|---|---|---|---|---|---|
| Pope et al. (2002) | Đoàn hệ tiến cứu (ACS CPS-II, theo dõi 16 năm) | ~500.000 người trưởng thành tại các vùng đô thị Hoa Kỳ | Mô hình hồi quy tỷ lệ nguy cơ Cox hiệu chỉnh tuổi, giới, hút thuốc, nghề nghiệp | Mỗi mức tăng `10 ug/m3` bụi mịn PM2.5 làm tăng nguy cơ tử vong do ung thư phổi lên `8%` (`RR = 1,08`; `95% CI: 1,01 – 1,16`) và `14%` khi xét nồng độ trung bình dài hạn (`HR = 1,14`; `95% CI: 1,04 – 1,26`). | Chỉ đại diện cho dân số Hoa Kỳ giai đoạn cuối thế kỷ 20 với dải nồng độ PM2.5 thấp hơn so với các đô thị đang phát triển hiện nay. | `https://doi.org/10.1001/jama.287.9.1132` |
| Raaschou-Nielsen et al. (2013) | Phân tích gộp đa đoàn hệ tiến cứu (dự án ESCAPE) | 312.944 người tham gia từ 17 đoàn hệ tại 9 quốc gia châu Âu | Mô hình hồi quy sử dụng đất (LUR) ước tính phơi nhiễm và hồi quy Cox hiệu chỉnh đa biến | Mỗi mức tăng `5 ug/m3` nồng độ PM2.5 làm tăng nguy cơ mắc ung thư phổi với `HR = 1,18` (`95% CI: 0,96 – 1,46`), đặc biệt có ý nghĩa thống kê với ung thư biểu mô tuyến (`HR = 1,55`; `95% CI: 1,05 – 2,29`). | Dải nồng độ PM2.5 tại châu Âu tương đối hẹp, chưa phản ánh được các siêu đô thị ô nhiễm nghiêm trọng ở châu Á và Trung Đông. | `https://doi.org/10.1016/S1470-2045(13)70279-1` |
| Cui et al. (2015) | Phân tích gộp các nghiên cứu đoàn hệ tiến cứu | Tổng hợp dữ liệu nhiều đoàn hệ quy mô lớn tại Bắc Mỹ, châu Âu và châu Á | Mô hình hiệu ứng ngẫu nhiên đánh giá liều - đáp ứng theo mỗi `10 ug/m3` PM2.5 | Mỗi mức tăng thêm `10 ug/m3` nồng độ PM2.5 làm tăng nguy cơ tử vong do ung thư phổi lên `9%` (`RR = 1,09`; `95% CI: 1,06 – 1,11`; đăng trên *European Journal of Public Health*, 25(2), 324–329). | Kết quả tập trung vào nguy cơ tương đối cá thể (`RR`), chưa lượng hóa gánh nặng tử vong chuẩn hóa trên 100.000 dân theo từng khu vực đô thị. | `https://doi.org/10.1093/eurpub/cku145` |
| Anenberg et al. (2019) | Nghiên cứu sinh thái học cắt ngang toàn cầu (lát cắt 2016) | `N = 250` khu vực đô thị lớn trên toàn cầu (thuộc 7 siêu vùng GBD) | Kết hợp nồng độ PM2.5 có trọng số dân số (độ phân giải cao) với hàm nguy cơ tử vong đặc hiệu theo tuổi và nguyên nhân (*Scientific Reports*, 9, 11552) | Tổng số ca tử vong sớm quy cho PM2.5 tại 250 đô thị phân bố rất bất bình đẳng giữa các siêu vùng; tỷ trọng tử vong do ung thư phổi (`pct_lc`) cao nhất ở Đông Á và các đô thị thu nhập cao. | Thiết kế sinh thái học cấp đô thị không hiệu chỉnh trực tiếp tỷ lệ hút thuốc lá riêng lẻ từng thành phố và chưa lượng hóa riêng khoảng tin cậy 95% của độ dốc hồi quy theo từng siêu vùng. | `https://doi.org/10.1038/s41598-019-48057-9` |
| Guo et al. (2020) | Nghiên cứu sinh thái học không gian cấp quốc gia | 295 đơn vị hành chính cấp quận/huyện tại Trung Quốc | Mô hình hồi quy trễ không gian (Spatial lag model) đánh giá tương quan PM2.5 và tỷ lệ ung thư phổi | Tồn tại tương quan thuận có ý nghĩa thống kê giữa nồng độ PM2.5 và tỷ lệ ung thư phổi hằng năm; mỗi mức tăng `10 ug/m3` PM2.5 tương ứng mức tăng `5–7%` tỷ lệ mắc mới cấp quận. | Phạm vi giới hạn trong một quốc gia (Trung Quốc), chưa so sánh chéo với các siêu vùng đô thị khác trên toàn cầu. | `https://doi.org/10.3390/ijerph17051481` |

**Khoảng trống** (điều y văn chưa trả lời)

- **Thiếu chuẩn hóa gánh nặng tử vong theo quy mô dân số tại cấp độ đô thị toàn cầu:** Các phân tích gộp đoàn hệ (Pope et al., 2002; Raaschou-Nielsen et al., 2013; Cui et al., 2015) chủ yếu cung cấp nguy cơ tương đối (`RR`/`HR`) ở cấp độ cá thể, còn Anenberg et al. (2019) báo cáo tổng số ca tử vong quy cho PM2.5 mà chưa tách riêng và chuẩn hóa **tỉ suất tử vong ung thư phổi trên 100.000 dân (`lc_rate_100k`)** kèm theo **khoảng tin cậy 95% (95% CI)** cho từng siêu vùng GBD.
- **Thiếu lượng hóa trực tiếp độ dốc liên kết tuyến tính theo bậc tăng phơi nhiễm đô thị:** Nghiên cứu sinh thái học của Guo et al. (2020) mới chỉ khảo sát trong phạm vi 295 quận của Trung Quốc; hiện chưa có ước lượng hệ số hồi quy tuyến tính kèm khoảng tin cậy 95% phản ánh mức tăng thực tế của tỉ suất tử vong ung thư phổi (`ca/100.000 dân`) ứng với mỗi bậc tăng `10 ug/m3` PM2.5 trên tập mẫu chuẩn 250 đô thị toàn cầu. Đây chính là khoảng trống mà nghiên cứu của nhóm tập trung giải quyết.
