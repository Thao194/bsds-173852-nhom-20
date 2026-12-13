# Khai báo sử dụng AI

> Ví dụ đã điền: [AI_USAGE_DECLARATION.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/AI_USAGE_DECLARATION.md)

Nếu không dùng, thay toàn bộ bảng bằng câu: "Không sử dụng công cụ AI tạo sinh khi thực hiện bài nộp này."

| Công cụ và phiên bản | Ngày | Mục đích | Phần bị ảnh hưởng | Cách kiểm chứng | Sai sót đã phát hiện |
|---|---|---|---|---|---|
| Elicit (tìm kiếm y văn) | 2026-10-04 | Hỗ trợ gợi ý từ khóa Boolean và tổng hợp nhanh thông tin phương pháp từ các bài báo thu thập | `docs/03_LITERATURE_REVIEW_TEMPLATE.md` | Đối chiếu thủ công từng bài báo trên PubMed/PMC và xác thực liên kết DOI gốc | Phát hiện 2 mã DOI nhầm sang bài báo khác lĩnh vực khi đối chiếu lại (`Cui et al., 2015` và `Guo et al., 2020`); nhóm đã tra cứu lại và thay bằng DOI thật (`10.1093/eurpub/cku145`, `10.3390/ijerph17051481`). |
| Google Gemini | 2026-10-15 | Gợi ý cấu trúc bảng Markdown và diễn đạt thuật ngữ dịch tễ học môi trường | `docs/01`, `docs/02`, `docs/03` | Đọc kiểm tra thủ công bởi toàn bộ thành viên và đối chiếu với số liệu trong bộ dữ liệu Anenberg et al. (2019) | Một số tên biến và tên tạp chí ban đầu chưa đồng nhất (`paf_lc`/`pop_2015` trong nháp `docs/05`, *Nature Sustainability* thay vì *Scientific Reports*); nhóm đã rà soát và chuẩn hóa lại. |
| Antigravity AI (Gemini) | 2026-12-13 | Kiểm toán cấu trúc kho lưu trữ, phát hiện lỗi lệch tên cột/DOI, hỗ trợ xây dựng pipeline `run.py`, 3 notebook Python và chuẩn hóa hồ sơ `docs/06–08`, `claims/`, `README.md` | Toàn bộ khung tái lập (`notebooks/`, `run.py`, `docs/`, `claims/`, `reports/Bao_cao_CK_PM25.pdf`, `README.md`) | Kiểm tra đối chiếu trực tiếp từng số liệu trên tệp CSV bằng script PowerShell và so khớp với đầu ra IBM SPSS trong báo cáo gốc | Nhắc nhở sửa lỗi nhúng dữ liệu base64 trong script nháp, sửa đường dẫn `__file__` trong `.ipynb`, sửa 2 DOI sai và cập nhật trạng thái kiểm thử trung thực khi máy chưa có Python runtime. |

Chúng tôi chịu trách nhiệm hoàn toàn về bài nộp. Không đưa dữ liệu nhận diện được hoặc dữ liệu hạn chế truy cập vào công cụ AI.
