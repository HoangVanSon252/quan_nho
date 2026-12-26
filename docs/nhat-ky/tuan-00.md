# Nhật ký tuần 0

## Đã làm

- Tạo repo `quan-nho`, viết commit đầu tiên, đẩy nhánh `uat` lên GitHub.
- Gọi HTTP bằng `curl.exe` vào `http.server`, đọc status và header.
- Python: hàm tính tổng tiền có type hint, `dataclass` từ chối giá âm, hai hàm async chạy cùng lúc bằng `asyncio.gather`, context manager.
- Đo thời gian:

| Cách chờ | Số việc | Thời gian | Kiểu chạy |
|---|---|---|---|
| `await asyncio.sleep(1)`, gọi từng hàm | 2 | khoảng 2 giây | tuần tự |
| `await asyncio.sleep(1)` + `gather` | 2 | khoảng 1 giây | cùng lúc |
| `time.sleep(1)` + `gather` | 2 | khoảng 2 giây | tuần tự |
| `time.sleep(1)` | 5 | khoảng 5 giây | tuần tự |

## Hỏng ở đâu

- `curl -i` trong PowerShell báo lỗi.
- Truyền `pho` vào hàm tính tổng thay vì `[pho]`.
- Sửa code rồi mà chạy vẫn ra kết quả cũ.
- Đổi `raise ValueError` thành `print` thì món giá âm không còn bị từ chối.

## Sửa thế nào

- Trong PowerShell, `curl` là lệnh khác, phải gõ `curl.exe`.
- Hàm nhận một danh sách, nên một món cũng phải để trong `[...]`.
- Bấm `Ctrl + S` trước khi chạy.
- `print` chỉ in ra chữ rồi chạy tiếp; `raise` mới dừng lại và không cho tạo món.

## Vì sao `time.sleep` làm mất tác dụng của async

`time.sleep` chặn cả chương trình: đang chờ thì không việc nào khác được chạy, kể cả khi đã dùng `gather`. `await asyncio.sleep` chỉ tạm dừng việc đang chờ và nhường cho việc khác.

Với API phục vụ 100 khách, nếu mỗi request có `time.sleep(1)` thì khách xếp hàng, người cuối chờ khoảng 100 giây. Nếu dùng `await asyncio.sleep(1)` thì các khách chờ cùng nhau, khoảng 1 giây là xong.

## Ý để nhớ cho sau này

- Giá bằng 0 được cho qua (món tặng, mã giảm giá). Nhưng server không được tin giá do người dùng gửi lên: khách chỉ gửi món và số lượng, giá lấy từ database.

## Câu hỏi còn lại

- Số lượng âm thì `OrderItem` xử lý ra sao?
