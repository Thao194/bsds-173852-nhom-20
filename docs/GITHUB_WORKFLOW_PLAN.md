# Kế hoạch nhánh, commit và Pull Request

> **Trạng thái:** Kế hoạch đề xuất, chưa phải lịch sử GitHub. Các commit, PR,
> review và thời điểm merge chỉ được ghi nhận sau khi chúng thực sự diễn ra.
> Không sửa ngày giờ commit để mô phỏng tiến độ trong quá khứ.

## 1. Mục tiêu

Tổ chức kho nghiên cứu PM2.5 và tỉ suất tử vong ung thư phổi thành các phần
thay đổi có phạm vi rõ ràng. Mỗi tính năng được thực hiện trên một nhánh riêng,
mở Pull Request (PR), được kiểm tra và review trước khi merge vào `main`.

Kế hoạch dựa trên `plan_implement.md`, `plan.md` và `PROJECT_GUIDE.md` được
cung cấp. Các tài liệu này không hoàn toàn đồng nhất:

- `plan_implement.md` ghi phần lớn pipeline và tài liệu đã hoàn tất.
- `plan.md` mô tả một trạng thái sớm hơn, trong đó nhiều đầu việc còn chưa làm.

Vì vậy, nội dung mỗi PR cần phản ánh đúng các tệp thực tế được thay đổi; không
đánh dấu một công việc là đã hoàn tất chỉ dựa trên kế hoạch.

## 2. Trạng thái Git cần xử lý trước

Tại thời điểm lập kế hoạch, bản sao cục bộ báo `No commits yet on main`; các
tệp dự án hiện có đều chưa được theo dõi. Remote `origin` đã được cấu hình.
Kiểm tra GitHub ngày `2026-12-13` cũng cho thấy repository chưa có branch,
commit hay Pull Request. Vì vậy hiện không tồn tại lịch sử commit/PR thực tế
để lập danh sách kèm thời điểm.

Trước khi tạo nhánh hoặc đẩy thay đổi:

1. Kiểm tra nhánh và lịch sử trên GitHub (`origin/main` nếu có), rồi xác định
   đúng commit nền. Không ghi đè hoặc thay lịch sử đã tồn tại.
2. Đối chiếu thư mục làm việc với nhánh nền để xác định các tệp thực sự là
   thay đổi mới.
3. Nếu repo trên GitHub chưa có lịch sử, thống nhất với nhóm cách tạo commit
   nền ban đầu. Không đưa toàn bộ thay đổi của mọi tính năng vào một PR đầu
   tiên nếu mục tiêu là review theo từng tính năng.
4. Chỉ bổ sung thông tin dự án hoặc thành viên khi nhóm đã xác nhận; không tự
   đoán danh tính hoặc thông tin cá nhân.

## 3. Đề xuất phân nhánh và thứ tự PR

Tên nhánh dùng dạng ngắn, mô tả phạm vi. Các commit message bên dưới là gợi ý
cho thay đổi tương ứng, không phải danh sách commit đã tồn tại. Không gán ngày
giờ giả cho các mục này.

| Thứ tự | Nhánh đề xuất | Phạm vi chính | Commit message gợi ý | Tiêu đề PR | Phụ thuộc |
|---|---|---|---|---|---|
| 1 | `docs/research-protocol` | Câu hỏi PECO, tổng quan y văn, SAP trong `docs/01`, `docs/03`, `docs/05` | `docs: clarify PECO and research protocol`; `docs: align statistical analysis plan` | `docs: hoàn thiện câu hỏi và kế hoạch phân tích` | Không |
| 2 | `data/audit-cleaning` | Nguồn gốc dữ liệu, từ điển, manifest, kiểm toán dữ liệu và làm sạch: `data/`, `docs/02`, `notebooks/01_cleaning.ipynb` | `data: document dataset provenance`; `feat: add reproducible data cleaning` | `data: kiểm toán và chuẩn hóa dữ liệu` | PR 1 nếu nội dung dựa trên SAP đã chốt |
| 3 | `build/reproducible-runner` | Môi trường và cách chạy: `requirements.txt`, `run.py`, `.gitignore`, `docs/04` | `build: define analysis dependencies`; `feat: add project validation and runner` | `build: thêm quy trình chạy và kiểm tra tái lập` | PR 2 |
| 4 | `analysis/eda` | Thống kê mô tả và biểu đồ EDA: `notebooks/02_eda.ipynb`, các hình 1–3 trong `reports/figures/` | `feat: add exploratory analysis`; `docs: record descriptive results` | `analysis: thêm EDA và biểu đồ mô tả` | PR 2–3 |
| 5 | `analysis/inference` | Khoảng tin cậy, kiểm định, hồi quy, chẩn đoán và đánh giá: `notebooks/03_inference.ipynb`, hình 4–5, `docs/06` | `feat: add inference and model diagnostics`; `docs: report model evaluation` | `analysis: thêm suy luận và đánh giá mô hình` | PR 1–4 |
| 6 | `docs/ethics-evidence` | Đạo đức, phản tư, khai báo AI, prompt log và sổ đăng ký tuyên bố: `docs/07`, `docs/08`, `docs/AI_USAGE_DECLARATION.md`, `prompts/`, `claims/` | `docs: complete ethics and AI disclosures`; `docs: link claims to evidence` | `docs: hoàn thiện đạo đức và hồ sơ bằng chứng` | PR 4–5 |
| 7 | `docs/reporting-release` | README, báo cáo, tiến độ và ghi chú phát hành: `README.md`, `reports/final_report.md`, `reports/progress/`, `releases/` | `docs: complete project report and progress`; `release: prepare v1.0.0 notes` | `docs: hoàn thiện báo cáo và hồ sơ phát hành` | PR 1–6 |

Nếu một PR không có thay đổi thực chất trong phạm vi của nó, hãy bỏ qua PR đó
hoặc điều chỉnh phạm vi; không tạo commit rỗng chỉ để làm dày lịch sử.

## 4. Quy trình làm việc cho từng nhánh

1. Tạo nhánh từ `main` mới nhất với tên trong bảng.
2. Chỉ đưa vào nhánh các tệp thuộc phạm vi của nhánh đó. Chia commit theo đơn
   vị logic và dùng message ngắn, mô tả đúng thay đổi.
3. Chạy kiểm tra phù hợp trước khi mở PR. Với các thay đổi pipeline, dùng các
   lệnh dự án quy định như `python run.py check` và `python run.py run` khi
   môi trường đã được cài đặt và dữ liệu cần thiết hiện diện.
4. Mở PR vào `main`, mô tả mục tiêu, các thay đổi, cách kiểm thử và các giới
   hạn đã biết. Liên kết Issue nếu nhóm đã tạo Issue liên quan.
5. Yêu cầu thành viên khác review. Tác giả không tự ghi nhận review thay cho
   thành viên khác. Sửa các góp ý và chờ các kiểm tra bắt buộc đạt.
6. Merge theo thứ tự phụ thuộc ở bảng; sau mỗi lần merge, cập nhật `main` trước
   khi bắt đầu nhánh kế tiếp.
7. Xác nhận PR đã merge và kiểm tra lại pipeline trên `main`. Chỉ tạo Release
   `v1.0.0` khi checklist phát hành thực tế đã đạt.

## 5. Mẫu nội dung PR

```text
## Mục tiêu
Mô tả vấn đề hoặc đầu việc mà PR giải quyết.

## Thay đổi
- Liệt kê các tệp/chức năng thay đổi.

## Kiểm tra
- Lệnh đã chạy và kết quả thực tế.
- Nếu chưa chạy được, nêu rõ lý do; không ghi là đạt.

## Review
- Issue liên quan (nếu có):
- Các giới hạn hoặc việc cần làm tiếp:
```
