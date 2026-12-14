# 06. Đánh giá kết quả và mô hình

> Ví dụ đã điền: [06_MODEL_EVALUATION_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/06_MODEL_EVALUATION_TEMPLATE.md)

| Mục đích | Đánh giá hiệu năng, bất định và rủi ro lâm sàng. Phạm vi: đồng thuận phép đo, xét nghiệm chẩn đoán, hồi quy tuyến tính, logistic, sống còn; **không gồm học máy** |
|---|---|
| Chuẩn đầu ra | CLO4, CLO5 |
| Hạn | Nháp M3 (tuần 12); hoàn thiện M4 |

## Hiệu năng

**Chỉ số phù hợp** (ví dụ độ chệch và giới hạn đồng thuận; Se, Sp, PPV, NPV, AUC; RMSE, R²; tỷ số nguy cơ)

So sánh OR và KTC của logistic thường với Firth trên cùng dữ liệu và bộ biến. LR toàn mô hình χ²(7) = 28,94, p < 0,001, McFadden R² = 0,110, AIC = 250,84.

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

OR ăn sáng logistic 1,09 (0,52–2,25), Firth 1,09 (0,54–2,21). KTC 95% còn rộng. Có 41 ca và bảy hệ số dốc.

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

VIF 1,02–1,42, Hosmer–Lemeshow p = 0,162, Cook lớn nhất 0,044; bỏ năm điểm có Cook cao nhất cho OR 0,97 (0,45–2,10).

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất; nếu không có, ghi Không áp dụng và lý do)

Không áp dụng — dự án dùng mô hình để ước lượng liên quan. Hosmer–Lemeshow là kiểm tra độ phù hợp trong mẫu. Không triển khai dự báo trên mẫu ngoài.

**Hệ quả của sai lầm** (âm tính giả, dương tính giả hoặc sai số đo trong bối cảnh lâm sàng)

Dương tính giả có thể dẫn tới diễn giải quá mức về ăn sáng. Âm tính giả có thể bỏ sót liên quan thật. Trình bày cỡ hiệu ứng và KTC để thấy cả độ lớn và bất định.

**Giới hạn** (phạm vi không được suy rộng)

Mẫu cắt ngang một trường, tự khai, số ca ít và lựa chọn biến có thành phần dựa trên p. Kết quả bổ sung mang tính thăm dò.

## Tiêu chí đạt

- Mọi chỉ số chính có khoảng tin cậy hoặc nêu lý do không có.

## Lỗi thường gặp

- Chỉ báo p-value.
- Đánh giá mô hình trên chính dữ liệu khớp mà không nói rõ.
