# 04. Kế hoạch tái lập

> Ví dụ đã điền: [04_REPRODUCIBILITY_PLAN_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md)

| Mục đích | Bảo đảm người khác chạy lại được từ dữ liệu thô |
|---|---|
| Chuẩn đầu ra | CLO6 |
| Hạn | Kế hoạch M2; cập nhật M3 |

## Quản lý

**Quy ước nhánh và commit** (theo CONTRIBUTING hoặc quy ước riêng)

Bản nộp nằm trên main. Mỗi cập nhật có thông điệp commit mô tả nội dung. Dữ liệu cá thể được tái tạo cục bộ và không đưa vào Git.

**Môi trường** (phiên bản Python, tệp khoá phiên bản)

Python từ 3.12. Dùng `requirements.txt` và môi trường `.venv` do `run.py setup` tạo.

**Từ điển dữ liệu** (vị trí và người cập nhật; xem data/data_dictionary.csv)

Đối chiếu tên tệp, tên cột, mã hóa và đơn vị ở [từ điển](../data/data_dictionary.csv) và [manifest](../data/manifest.yml).

## Thực thi

**Trình tự chạy** (lệnh và notebook theo thứ tự)

`python run.py setup` → `python run.py data` → `python run.py analysis` → `python run.py summary` → `python run.py check M4`.

**Hạt giống ngẫu nhiên** (mặc định 42)

Notebook đặt SEED = 42 ở phần đầu. Các kết quả chính ở đây đến từ phép đếm, kiểm định và tối ưu xác định.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

Quy trình N28 đã chạy lại cục bộ và cho 397 bản ghi, 41 ca FGID, Pearson p = 0,204 và OR hiệu chỉnh 1,09. Kết quả CI trên GitHub cần được kiểm tra sau khi cập nhật.

## Tiêu chí đạt

- Chạy lại được trên môi trường mới; nhóm từ 2 người thì do người không viết mã thực hiện.

## Lỗi thường gặp

- Sửa dữ liệu bằng tay ngoài mã.
- Đường dẫn tuyệt đối trên máy cá nhân.
