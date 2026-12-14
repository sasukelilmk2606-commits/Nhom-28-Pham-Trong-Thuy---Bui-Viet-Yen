# 05. Kế hoạch phân tích thống kê (SAP)

> Ví dụ đã điền: [05_STATISTICAL_ANALYSIS_PLAN.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/05_STATISTICAL_ANALYSIS_PLAN.md)

| Mục đích | Định trước phân tích để tránh p-hacking |
|---|---|
| Chuẩn đầu ra | CLO3, CLO4, CLO5 |
| Hạn | M2 (tuần 8), **trước** phân tích chính thức; thay đổi ghi ở M3 |

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

FGID nhị phân, dương tính khi có FD hoặc IBS.

**Biến giải thích và gây nhiễu** (lý do chọn)

Ăn sáng không hằng ngày so với hằng ngày. Mô hình chính hiệu chỉnh tiền sử H. pylori, không ngoại khóa, giờ ngủ sau nửa đêm, chất lượng ngủ kém, GAD-7 ≥ 10 và PHQ-9 ≥ 10. Sàng lọc thăm dò p thô < 0,20; luôn giữ biến chính.

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

Pearson Chi-Square 2×2, chênh lệch tỷ lệ với KTC Newcombe, OR thô, Phi và logistic đa biến.

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

Xem xét độc lập của quan sát, ô kỳ vọng nhỏ nhất 18,18 trong bảng chính, VIF và kiểm tra độ nhạy với điểm ảnh hưởng.

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

Có sẵn 400 bản ghi, dùng 397 với 41 ca FGID. OR khoảng 2,35 là mức hiệu ứng phát hiện được với lực ước tính 80% dưới giả định nêu trong notebook, không phải ngưỡng tuyệt đối.

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

Yates, Fisher, phân nhóm 3×2, kiểm định xu hướng, logistic Firth, đủ 400 bản ghi, loại mã trùng, đổi bộ biến và các kết cục phụ.

**Đa so sánh** (cách kiểm soát)

Một đối sánh chính ở α = 0,05. Holm được dùng cho nhóm kiểm định sàng lọc thăm dò.

## Thay đổi so với kế hoạch

**Thay đổi và lý do** (ngày, nội dung, lý do; không sửa đè kế hoạch cũ)

Ghi nhận các lựa chọn thực hiện trong báo cáo: gộp thường xuyên và thỉnh thoảng, giữ bảng 3 mức để đối chiếu, chạy mẫu đủ để xem ảnh hưởng của ngưỡng ngoại lai. Hồ sơ không có đăng ký trước độc lập.

## Tiêu chí đạt

- Phương pháp khớp thiết kế và kiểu dữ liệu.
- Thay đổi sau M2 được ghi riêng.

## Lỗi thường gặp

- Chọn kiểm định sau khi xem p-value.
- Tính lực kiểm định hậu nghiệm từ chính kết quả.
