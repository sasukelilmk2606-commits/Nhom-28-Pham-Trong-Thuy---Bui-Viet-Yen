# Quyết định thiết kế của mẫu

Đề cương học phần được ưu tiên khi khác sổ tay dự án.

| Điểm | Quyết định |
|---|---|
| Rubric | Dùng rubric của đề cương; đối chiếu trong `RUBRIC.md` |
| Phạm vi phân tích | Không gồm học máy, học sâu |
| Dữ liệu hạn chế truy cập hoặc nhận diện được | Chỉ commit script và manifest |
| Chế độ repo | Repo mẫu công khai; repo nhóm mặc định private |
| Mục không áp dụng | Ghi `Không áp dụng — <lý do>` |
| Thư mục `releases/` | Chỉ chứa ghi chú; gói chính thức có thể dùng thêm GitHub Releases |
| Mốc | M1–M4 ở tuần 4, 8, 12, 15 |
| Đạo đức | Sàng lọc ở M2, đầy đủ ở M4 |
| Sổ tuyên bố | Bắt buộc cỡ hiệu ứng, khoảng tin cậy hoặc mức bằng chứng; p-value chỉ bổ sung |
| Phiên bản phát hành (không bắt buộc) | `v0.5.0` giữa kỳ, `v1.0.0` cuối kỳ |

## Quyết định của nhóm
| Quyết định | Căn cứ |
|---|---|
| Dùng 397 bản ghi làm phân tích chính | Dùng đủ 400 để kiểm tra độ nhạy với quy tắc tuổi và BMI |
| Giữ ăn sáng trong logistic | Đây là biến chính của PECO |
| Dùng logistic thường và Firth | Báo OR, độ bất định và độ nhạy khi chỉ có 41 ca |
| Giữ kết quả tổng hợp trên Git | Các tệp cấp cá thể được tái tạo cục bộ |
