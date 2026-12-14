# 02. Kiểm toán dữ liệu

> Ví dụ đã điền: [02_DATA_AUDIT_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/02_DATA_AUDIT_TEMPLATE.md)

| Mục đích | Đánh giá nguồn gốc, quyền sử dụng và chất lượng trước khi phân tích |
|---|---|
| Chuẩn đầu ra | CLO2 |
| Hạn | M2 (tuần 8) |

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

S1 Data XLSX, 400 × 91. Hai bảng CSV sinh tại máy chạy gồm 400 × 25 và 397 × 25. Manifest và từ điển có trong `data/`.

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

[Bài báo PLOS ONE](https://doi.org/10.1371/journal.pone.0289123) và [S1 Data](https://doi.org/10.1371/journal.pone.0289123.s002). Nguồn ghi nhận 419 người được mời và 400 người hoàn tất bảng hỏi, cung cấp mẫu xét nghiệm.

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

Nguồn mở theo CC BY 4.0, cần ghi công và nêu thay đổi. Kho công khai liên kết tới tệp nguồn và cung cấp mã tái lập, chỉ lưu kết quả tổng hợp.

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

Tệp nguồn dùng mã bản ghi. Mã và các tổ hợp đặc điểm hiếm vẫn có thể tiết lộ thông tin nếu ghép nguồn, nên không đưa bản ghi cá thể lên kho.

## FAIR

**Findable** (định danh, DOI, mô tả)

DOI nghiên cứu và dữ liệu bổ sung có trong [manifest](../data/manifest.yml) và [tệp nguồn](https://doi.org/10.1371/journal.pone.0289123.s002).

**Accessible** (cách truy cập, điều kiện)

Chạy `python run.py data` hoặc dùng đường dẫn S1 Data trong manifest để tải về thư mục cục bộ.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

Đầu vào XLSX, đầu ra CSV UTF-8, từ điển có tên cột, đơn vị và cách mã hóa.

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

Ba notebook chạy theo thứ tự. Giấy phép và xuất xứ ghi ở manifest. Đầu ra tổng hợp và sổ tuyên bố dẫn đến bằng chứng.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

Phân biệt ô khuyết do câu hỏi không áp dụng với thiếu thực. Một mục PHQ-9 được suy ra là 0 từ tổng đã ghi và tám mục còn lại đều bằng 0.

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

Ba bản ghi vượt ngưỡng phân tích gồm một tuổi trên 22 và hai BMI trên 36,85. Chưa xác định đó là lỗi đo. Thử lại với đủ 400 bản ghi.

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

Xem [nhật ký tổng hợp](../reports/tables/t00_cleaning_log.csv) và notebook 01. Chuẩn hóa mã, xử lý cột thừa hoặc trùng, kiểm tra BMI và tổng thang điểm. Mẫu chính giữ hai bản ghi trùng mã có thông tin khác nhau và kiểm tra độ nhạy khi loại cả hai.

## Tiêu chí đạt

- Mọi quyết định làm sạch truy vết được tới mã.
- Từ điển dữ liệu khớp tên cột.

## Lỗi thường gặp

- Xoá ngoại lai không ghi lý do.
- Coi dữ liệu tải được là dữ liệu được phép phân phối lại.
