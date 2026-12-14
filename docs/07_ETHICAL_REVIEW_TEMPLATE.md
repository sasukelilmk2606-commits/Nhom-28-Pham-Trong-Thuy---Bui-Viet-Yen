# 07. Đánh giá đạo đức

> Ví dụ đã điền: [07_ETHICAL_REVIEW_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/07_ETHICAL_REVIEW_TEMPLATE.md)

| Mục đích | Sàng lọc sớm quyền dùng dữ liệu, rồi đánh giá đầy đủ |
|---|---|
| Chuẩn đầu ra | CLO7 |
| Hạn | Phần A: M2; phần B: M4 |

## Phần A. Sàng lọc

**Có dữ liệu về người không** (loại dữ liệu)

Có, dùng lại dữ liệu khảo sát sinh viên đã công bố ở dạng mã bản ghi.

**Quyền sử dụng và chấp thuận** (giấy phép, hội đồng đạo đức, chấp thuận tham gia)

[Bài gốc](https://doi.org/10.1371/journal.pone.0289123) báo cáo đồng thuận bằng văn bản và phê duyệt của hội đồng đạo đức số 227/DHYD-HDDD. N28 phân tích thứ cấp tệp dữ liệu mở, không tuyển người mới trong phân tích này.

**Nguy cơ định danh** (biến có thể tái định danh và cách xử lý)

Tổ hợp tuổi, BMI, thông tin sức khỏe và mã có thể tạo nhóm rất nhỏ. Không lưu dữ liệu cá thể hoặc danh sách bản ghi bị loại trong kho công khai.

## Phần B. Đánh giá đầy đủ

**Riêng tư và bảo mật** (biện pháp đã thực hiện theo quy định áp dụng)

Tải dữ liệu từ nguồn chính thức về máy chạy. Git chỉ theo dõi notebook, tài liệu, số đếm và kết quả tổng hợp. Tránh đăng thông tin đăng nhập và không ghép nguồn để tìm danh tính.

**Công bằng và sai lệch** (kết quả theo phân nhóm, giới hạn cỡ mẫu phân nhóm)

Mẫu một trường không đại diện cho toàn bộ sinh viên. Biến ăn sáng tự khai và 41 ca FGID hạn chế so sánh nhóm nhỏ. Báo kết quả với đủ 400 bản ghi để kiểm tra độ nhạy với ngưỡng xử lý.

**An toàn khi triển khai** (vai trò hỗ trợ, giám sát của người chuyên môn)

Không áp dụng — kết quả dùng cho học phần và nghiên cứu thăm dò, không dùng để sàng lọc hoặc ra quyết định lâm sàng.

## Tiêu chí đạt

- Phần A hoàn thành trước khi phân tích dữ liệu về người.

## Lỗi thường gặp

- Cho rằng bỏ tên là đã ẩn danh.
- Kết luận công bằng từ phân nhóm quá nhỏ.
