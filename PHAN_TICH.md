# Phân tích và thiết kế đặt cọc CellphoneS

## 1. Input / Output

`n` là số khách hiện tại. Người dùng nhập vị trí từ 1, còn `PreorderList` dùng chỉ số từ 0. Mỗi lần chạy, `make_list()` khởi tạo `KH101` đến `KH105`. Mã khách được bỏ khoảng trắng ở hai đầu, viết hoa và kiểm tra theo dạng `KH` kèm đúng ba chữ số từ `0` đến `9`.

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Kết quả khi gặp dữ liệu biên hoặc sai |
|---|---|---|---|
| 1. Xem toàn bộ | Chọn `1` ở menu phụ | In `to_text()` và `Tổng: <n> khách`. | Danh sách rỗng in `None` và `Tổng: 0 khách`. |
| 1. Xem một trang | Chọn `2` ở menu phụ và nhập vị trí bắt đầu từ `1` đến `n`. | In tối đa ba dòng dạng `<vị trí>. <mã>`. | Bắt đầu ở `n - 1` còn hai khách, ở `n` còn một khách. Vị trí sai báo theo giới hạn `n`. Danh sách rỗng có giới hạn `0`. |
| 2. Khách đặt cọc | Mã khách hợp lệ và chưa có trong danh sách. | Thêm cuối và in `Đã nhận cọc của <mã>, vị trí <n + 1>.` | Mã sai dạng hoặc trùng báo lỗi mã. Nếu danh sách rỗng, khách được thêm vào vị trí 1. |
| 3. Chèn khách ưu tiên | Mã khách hợp lệ, chưa có và vị trí từ `1` đến `n + 1`. | Chèn khách và in `Đã chèn <mã> vào vị trí <vị trí>.` | Vị trí 1 đổi `head`, vị trí `n + 1` đổi `tail`. Chèn vào danh sách rỗng cập nhật cả hai. Lỗi mã được báo trước lỗi vị trí. |
| 4. Hủy suất | Vị trí từ `1` đến `n`. | Hủy khách và in `Đã hủy suất của <mã> (vị trí <vị trí>).` | Hủy đầu đổi `head`, hủy cuối đổi `tail`, hủy node duy nhất đưa cả hai về `None`. Danh sách rỗng báo `Lỗi: Danh sách đặt cọc đang trống` trước khi kiểm tra vị trí. |
| 5. Thoát | Chọn `5` ở menu chính. | In `Đã lưu danh sách đặt cọc. Tạm biệt!` rồi kết thúc phiên. | |

| Dữ liệu sai | Thông báo |
|---|---|
| Mã sai dạng | `Lỗi: Mã khách phải có dạng KH và 3 chữ số` |
| Mã đã có | `Lỗi: Khách <mã> đã có trong danh sách` |
| Vị trí không chuyển được thành số nguyên | `Lỗi: Vị trí phải là số nguyên` |
| Vị trí bằng `0`, âm hoặc vượt giới hạn | `Lỗi: Vị trí phải từ 1 đến <giới hạn>`. Giới hạn là `n + 1` khi chèn và `n` khi xem trang hoặc hủy. |
| Lựa chọn menu phụ sai | `Lựa chọn không hợp lệ.` |
| Lựa chọn menu chính sai | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu một lần và in menu chính ở đầu mỗi lượt.
2. Đọc lựa chọn. Chức năng xem đọc thêm lựa chọn menu phụ và chỉ hỏi vị trí nếu người dùng chọn xem trang. Các chức năng đặt cọc, chèn và hủy đọc dữ liệu tương ứng rồi gọi hàm nghiệp vụ.
3. Hàm nghiệp vụ kiểm tra dữ liệu trước khi thay đổi danh sách. Chèn kiểm tra mã rồi mới kiểm tra vị trí. Hủy kiểm tra danh sách rỗng rồi mới kiểm tra vị trí. Với các thao tác theo vị trí, hàm trừ 1 trước khi gọi phương thức của danh sách.
4. In kết quả trả về hoặc bắt `ValueError` và in thông báo có tiền tố `Lỗi: `. Sau mỗi thao tác hoặc lỗi nhập, quay về menu chính.
5. Kết thúc khi người dùng chọn `5`. Nếu đầu vào kết thúc giữa chừng, kết thúc phiên ngay.

## 3. Sơ đồ con trỏ khi chèn, hủy

Mũi tên giữa các node biểu diễn `next`. Sau mỗi thay đổi, `tail.next` là `None` nếu danh sách còn khách. Danh sách rỗng có `head = tail = None`.

### Chèn vị trí 1

```text
Trước   head = A, tail = B      A -> B -> None
Sau     head = X, tail = B      X -> A -> B -> None
```

Đặt `X.next = A` rồi gán `head = X`. Nếu danh sách đang rỗng, `X.next = None` và gán cả `head` lẫn `tail` thành `X`.

### Chèn ở giữa

```text
Trước   head = A, tail = C      A -> B -> C -> None
Sau     head = A, tail = C      A -> X -> B -> C -> None
```

Tìm node `A` ngay trước vị trí chèn. Cho `X.next` trỏ đến `B` rồi đổi `A.next` sang `X`. `head` và `tail` vẫn trỏ đến hai đầu danh sách.

### Chèn vị trí n + 1

```text
Trước   head = A, tail = B      A -> B -> None
Sau     head = A, tail = X      A -> B -> X -> None
```

Sau khi xác định node đứng trước là `tail`, nối `B.next = X`, đặt `tail = X`, với `X.next = None`. Trường hợp `n = 0` tương ứng với chèn vị trí 1 vào danh sách rỗng.

### Hủy vị trí n

```text
Trước   head = A, tail = C      A -> B -> C -> None
Sau     head = A, tail = B      A -> B -> None
```

Tìm `B` đứng trước `C`, gán `B.next = C.next` (tức `None`) rồi gán `tail = B`. Nếu `C` là node duy nhất, gán `head = C.next` và `tail = None`. Khi hủy đầu trong danh sách còn nhiều node, chuyển `head` tới `head.next`.

## 4. Số node đi qua và Big-O

`k` là vị trí bắt đầu từ 1. Với `page`, `p = min(3, n - k + 1)` là số khách trả về. Bảng áp dụng cho vị trí hợp lệ và tính theo cách triển khai trong `dat_coc.py`.

| Phương thức | Số node đi qua | Thời gian |
|---|---|---|
| `get(k - 1)` | Đi qua `k - 1` node trước khi đọc node thứ `k`. | `O(k)`, tệ nhất `O(n)`. |
| `insert_at(k - 1, value)` | Với `k = 1`, thao tác trực tiếp trên `head`. Với `k > 1`, duyệt tới node thứ `k - 1`, tức xét `k - 1` node kể cả node đứng trước. Ở `n + 1`, lượt tìm node trước xét `n` node. | `O(1)` ở đầu, `O(k)` ở vị trí khác, tệ nhất `O(n)`. |
| `remove_at(k - 1)` | Với `k = 1`, đọc trực tiếp `head`. Với `k > 1`, xét `k - 1` node tới node đứng trước rồi đọc node cần hủy qua `next`. | `O(1)` ở đầu, `O(k)` ở vị trí khác, tệ nhất `O(n)`. |
| `page(customers, start_text)` | Duyệt `n` node để đếm và kiểm tra giới hạn. Sau đó đi qua `k - 1` node trước trang và lấy `p` node liên tiếp. | `O(n + k + p)`, rút gọn thành `O(n)`. |

`add_last` nối trực tiếp qua `tail` trong `O(1)`. `get`, `insert_at` và `remove_at` dùng `O(1)` bộ nhớ phụ. `page` tạo danh sách kết quả gồm `p` cặp, giới hạn ba cặp. Các hàm nghiệp vụ chèn và hủy còn duyệt để đếm khách. Riêng chèn ưu tiên duyệt thêm để phát hiện mã trùng.

## 5. So với list Python

Chèn vào vị trí 1 trong danh sách liên kết chỉ cần nối node mới với đầu cũ và cập nhật `head`, mất `O(1)`. Với `list.insert(0, value)`, Python dịch `n` tham chiếu hiện có sang phải một ô, mất `O(n)`.
