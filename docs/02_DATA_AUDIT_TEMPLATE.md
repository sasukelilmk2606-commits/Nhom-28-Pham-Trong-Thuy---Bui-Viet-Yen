# 02. Kiểm toán dữ liệu

> Ví dụ đã điền: [02_DATA_AUDIT_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/02_DATA_AUDIT_TEMPLATE.md)

| Mục đích | Đánh giá nguồn gốc, quyền sử dụng và chất lượng trước khi phân tích |
|---|---|
| Chuẩn đầu ra | CLO2 |
| Hạn | M2 (tuần 8) |

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

S1 Data là tệp XLSX, dung lượng 152.998 byte, gồm 400 bản ghi và 91 cột. Hai tệp CSV được sinh cục bộ. Tệp đầy đủ có 400 bản ghi và tệp phân tích chính có 397 bản ghi, mỗi tệp có 25 cột. Xem [manifest](../data/manifest.yml) và [từ điển dữ liệu](../data/data_dictionary.csv).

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

Thống kê trên tệp nguồn, trước khi làm sạch. Có 68 cột không thiếu. Bảng liệt kê toàn bộ 23 cột còn lại, gộp các cột có cùng số ô thiếu.

| Biến hoặc nhóm biến có cùng số ô thiếu | Số ô thiếu mỗi biến / 400 | Tỷ lệ mỗi biến |
|---|---:|---:|
| `PHQ1` | 1 | 0,25% |
| `Unnamed: 76`, `Unnamed: 87` | 275 | 68,75% |
| `Painrelate_bowel_months`, `Painrelate_bowel_timeperwks` | 324 | 81,00% |
| `Postprandial_Fullness_Months`, `Postprandial_Fullness_timeperwks` | 333 | 83,25% |
| `Early_satiation_months`, `Early_satiation_timeperwks` | 340 | 85,00% |
| `Unnamed: 31` | 351 | 87,75% |
| `Regurgiation_months`, `Regurgitation_timeperweek` | 364 | 91,00% |
| `Epigastricpain_months`, `Epigastricpain_timeperweek` | 370 | 92,50% |
| `Unnamed: 8`, `Unnamed: 15` | 371 | 92,75% |
| `Epigastricburn_months`, `Epigastricburn_timeperweek` | 384 | 96,00% |
| `Unnamed: 19` | 386 | 96,50% |
| `Unnamed: 46`, `Unnamed: 67` | 390 | 97,50% |
| `Heartburn_months`, `Heartburn_timeperweek` | 391 | 97,75% |

Các ô về thời lượng và tần suất thường đi sau câu hỏi triệu chứng nên có thể không áp dụng. Tám cột không tên bị bỏ vì không rõ ý nghĩa. Với một ô PHQ1 trống, nguyên nhân thiếu chưa xác định được từ dữ liệu công bố, nên không kết luận MCAR, MAR hay MNAR. Tổng đã ghi và tám mục còn lại đều bằng 0, nên nhóm điền 0. Sau xử lý, 25 cột trong mỗi tệp phân tích đều không thiếu.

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
