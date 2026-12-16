# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Hồ Thanh Tài
- **Lớp:** CNTT6
- **Link repository:** https://github.com/accthanhtai-ui/HCM_K25_CNTT6_CTDL_GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** [(https://chatgpt.com/share/6b21fd45-e928-83ec-8e72-006466567713)]

## 4.6. Khách rời hàng chờ

> Chấm trực tiếp trên file glowhair/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file glowhair/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("KH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có KH-111, khách đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng KH-111, KH-222, KH-333; khách cuối rời hàng, sau đó thêm KH-444
   roi_hang trả True; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm KH-444: to_list() = ['KH-111', 'KH-222', 'KH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng KH-111, KH-222; gọi roi_hang("KH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không |
| TH2. Hàng chỉ có 1 khách, khách đó rời hàng | Đúng | Không |
| TH3. Khách cuối rời hàng, sau đó thêm 1 khách mới | Đúng | Không |
| TH4. Mã khách không có trong hàng | Đúng | Không |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt qua toàn bộ các node trong hàng để tìm khách. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi liên kết giữa các node và cập nhật head hoặc tail nếu cần. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, vì vẫn phải duyệt qua các node để tìm khách cần xóa nên độ phức tạp vẫn là O(n). Danh sách liên kết đôi chỉ giúp việc gỡ node thuận tiện hơn khi đã biết node cần xóa.