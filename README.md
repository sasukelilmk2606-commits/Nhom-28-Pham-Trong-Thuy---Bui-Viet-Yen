# Kiểm định Chi-Square để phân tích mối liên quan giữa thói quen ăn sáng và rối loạn tiêu hóa chức năng ở sinh viên

Nhóm 28, học phần ET3168.

## 1. Mục tiêu dự án

Nhóm so sánh tỷ lệ rối loạn tiêu hóa chức năng (FGID) ở hai nhóm sinh viên y năm nhất theo tần suất ăn sáng. Kết quả gồm chênh lệch tỷ lệ, OR thô và OR hiệu chỉnh, kèm khoảng tin cậy 95%.

## 2. Mô tả dữ liệu

Nguồn là [S1 Data của Tran và cộng sự](https://doi.org/10.1371/journal.pone.0289123.s002), khảo sát cắt ngang tại TP.HCM tháng 2/2022, công bố năm 2023 trên PLOS ONE. Bộ nguồn có 400 bản ghi. Phân tích chính dùng 397 bản ghi. Dữ liệu từng sinh viên chỉ được lưu trên máy chạy phân tích. Xem [nhật ký kiểm tra dữ liệu](docs/02_DATA_AUDIT_TEMPLATE.md).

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

Khảo sát tại một trường đo thói quen ăn sáng và FGID cùng thời điểm nên chưa xác định được yếu tố nào xảy ra trước. Sinh viên tự khai tần suất ăn sáng theo ba mức. Mô hình chính ước lượng bảy hệ số từ 41 trường hợp FGID, vì vậy cần đọc các OR cùng khoảng tin cậy. Mục đích của mô hình là đánh giá mối liên quan trong dữ liệu khảo sát.
