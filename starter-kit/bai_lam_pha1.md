# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Hồ Thanh Tài
- **Lớp:** CNTT6
- **Link repository:**https://github.com/accthanhtai-ui/HCM_K25_CNTT6_CTDL_GT_H01
- **Hệ điều hành (Windows/macOS):** windows
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach | | |
| loc_trung | | |
| goi_het | | |

## 4.2. Hàng khách chờ cắt tóc

> Chấm trực tiếp trên file glowhair/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch hẹn có nút Hoàn tác

> Chấm trực tiếp trên file glowhair/lich_hen.py.

- [X] huy_hen
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file glowhair/lich_hen.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_hen, huy_hen xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file glowhair/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(if len(ma) <= 1:)

```

### b) Tên lỗi Python báo

```text
(IndexError: string index out of range)

```

### b) Nguyên nhân

hàm chưa xử lí trường hợp chuỗi rỗng , khi chuỗi rỗng chương trình vẫn truy cập ma[0] và ma[-1] dẫn đến lỗi IndexError
