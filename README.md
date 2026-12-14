# Kiểm định Chi-Square để phân tích mối liên quan giữa thói quen ăn sáng và rối loạn tiêu hóa chức năng ở sinh viên

Nhóm 28, học phần ET3168.

## 1. Mục tiêu dự án

So sánh tỷ lệ có rối loạn tiêu hóa chức năng (FGID) ở sinh viên y năm nhất ăn sáng hằng ngày và không hằng ngày. Báo cáo chênh lệch tỷ lệ, OR thô và OR hiệu chỉnh cùng khoảng tin cậy 95%. Phân tích hướng tới suy luận thống kê trong mẫu quan sát.

## 2. Mô tả dữ liệu

Nguồn là [S1 Data của Tran và cộng sự](https://doi.org/10.1371/journal.pone.0289123.s002), khảo sát cắt ngang tại TP.HCM tháng 2/2022, công bố năm 2023 trên PLOS ONE. Có 400 bản ghi nguồn và 397 bản ghi trong mẫu phân tích chính. Tệp cá thể được tải hoặc sinh tại máy chạy. Kho lưu mã, từ điển dữ liệu, manifest và kết quả tổng hợp. Xem [kiểm toán dữ liệu](docs/02_DATA_AUDIT_TEMPLATE.md).

## 3. Quy trình làm việc

1. `01_cleaning` kiểm tra mã, cột, dữ liệu khuyết, BMI và tính nhất quán. Xuất bộ 400 và mẫu chính 397.
2. `02_eda` mô tả mẫu, tỷ lệ FGID và phân bố các biến.
3. `03_inference` chạy Chi-Square, cỡ hiệu ứng, logistic, Firth và các phân tích độ nhạy.
4. Đọc [báo cáo cuối](reports/final_report.md), [bảng tổng hợp](reports/tables/) và [sổ tuyên bố](claims/claim_register.csv).

## 4. Cài đặt và thực thi

Cần Python 3.12 trở lên và Git. Chạy ở thư mục gốc của kho:

```bash
python run.py setup
python run.py data
python run.py analysis
python run.py summary
python run.py check M4
```

`data` tải S1 Data khi tệp chưa có. Xem [hướng dẫn dữ liệu](data/README.md) để tải thủ công khi cần. Báo cáo và sổ tuyên bố dùng các bảng có tên cố định trong `reports/tables/`.

## 5. Giới hạn

Dữ liệu cắt ngang từ một trường, thời điểm đo phơi nhiễm và kết cục không tách được. Phơi nhiễm tự khai theo ba mức. Có 41 ca FGID và bảy hệ số dốc trong mô hình chính, dẫn đến ước lượng kém chính xác. Kết quả không đủ để kết luận quan hệ nhân quả hoặc để triển khai công cụ dự báo.
