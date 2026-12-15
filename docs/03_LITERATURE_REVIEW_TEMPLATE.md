# 03. Tổng quan y văn

> Ví dụ đã điền: [03_LITERATURE_REVIEW_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/03_LITERATURE_REVIEW_TEMPLATE.md)

| Mục đích | Tổng hợp bằng chứng với trích dẫn đã kiểm chứng |
|---|---|
| Chuẩn đầu ra | CLO1, CLO7 |
| Hạn | M2 (tuần 8) |

## Tìm kiếm

**Chiến lược tìm kiếm** (từ khoá, toán tử Boolean, cơ sở dữ liệu, ngày tìm)

Tổng quan tường thuật, ưu tiên bài gốc cung cấp dữ liệu và các nghiên cứu liên quan đến giờ ăn ở sinh viên. Lần rà nguồn ngày 15/12/2026 đối chiếu PubMed, PubMed Central và trang nhà xuất bản PLOS ONE bằng tên bài và DOI. Dùng các cụm dưới đây để tìm lại tài liệu cùng chủ đề.

- `("breakfast skipping" OR "breakfast frequency") AND ("functional dyspepsia" OR "irritable bowel syndrome" OR FGID) AND ("university students" OR "medical students")`
- `("meal timing" OR "meal frequency") AND ("functional dyspepsia" OR "functional gastrointestinal disorders")`

Những truy vấn này mô tả phạm vi tìm tài liệu, không phải nhật ký của một tổng quan hệ thống.

**Công cụ AI đã dùng** (công cụ, mục đích; ghi vào prompts/)

Xem [khai báo sử dụng AI](AI_USAGE_DECLARATION.md) và [nhật ký prompt](../prompts/PROMPT_LOG.md).

**Cách kiểm chứng trích dẫn** (đối chiếu thủ công tác giả, năm, DOI, số liệu gốc)

Đối chiếu tên bài, DOI, cỡ mẫu, kết cục, thiết kế và ước lượng với toàn văn hoặc trang nhà xuất bản. Tách biệt dữ liệu mở và bài báo mở.

## Bằng chứng

**Ma trận bằng chứng** (bảng: Tác giả/Năm, Thiết kế, Cỡ mẫu, Phương pháp, Kết quả chính, Hạn chế, DOI)

| Nghiên cứu và DOI | Thiết kế, kết cục | Cỡ mẫu | Phương pháp | Kết quả liên quan | Giới hạn khi đối chiếu |
|---|---|---:|---|---|---|
| [Tran và cs., 2023](https://doi.org/10.1371/journal.pone.0289123) | Cắt ngang, FGID gồm FD hoặc IBS theo Rome IV | 400 sinh viên y năm nhất | Chi-square và hồi quy logistic đa biến | 41/400 có FGID. Có bảng tần suất ăn sáng, chưa báo OR hiệu chỉnh riêng cho ăn sáng. | Cùng nguồn dữ liệu với Nhóm 28, khảo sát tại một trường. |
| [Yamamoto và cs., 2022](https://doi.org/10.5056/jnm21146) | Cắt ngang, FD theo Rome III | 8.923 sinh viên Nhật Bản | Hồi quy logistic đa biến | Bỏ bữa sáng có OR hiệu chỉnh 1,60 (KTC 95% 1,10–2,32) đối với FD. | Phân nhóm theo bỏ bữa. Kết cục chỉ gồm FD. |
| [Roy và cs., 2024](https://doi.org/10.1371/journal.pone.0315687) | Cắt ngang, FGID theo bảng hỏi Rome IV | 1.019 sinh viên Bangladesh | Chi-square Pearson và hồi quy logistic nhị phân | Thường xuyên ăn muộn có OR hiệu chỉnh 1,87 (KTC 95% 1,06–3,30). | Đo việc ăn muộn nói chung, không cùng cách phân nhóm bữa sáng. |
| [Ostadsharif và cs., 2026](https://doi.org/10.1186/s41043-025-01223-4) | Tổng quan hệ thống và phân tích gộp nghiên cứu quan sát về chế độ ăn và FD | 11 nghiên cứu, 21.220 người | Phân tích gộp OR | Tần suất bữa ăn cao hơn có OR gộp 0,52 (KTC 95% 0,32–0,86). Ước lượng này dựa trên hai nghiên cứu. | Xét số bữa ăn nói chung và kết cục FD. |

**Khoảng trống** (điều y văn chưa trả lời)

Nhóm ước lượng riêng chênh lệch tỷ lệ và OR hiệu chỉnh cho ăn sáng hằng ngày so với không hằng ngày trên dữ liệu Tran. Điểm bổ sung giới hạn trong bộ dữ liệu này.

## Tiêu chí đạt

- 100% trích dẫn đã mở nguồn gốc để kiểm tra.
- Có DOI khi tài liệu có DOI.

## Lỗi thường gặp

- Chép trích dẫn do AI sinh ra.
- Trích số liệu từ tóm tắt mà không đọc bài.
