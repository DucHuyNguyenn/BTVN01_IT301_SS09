# Phân tích và thiết kế — CellphoneS Pre-order CLI

## 1. Cấu trúc dữ liệu

Danh sách là danh sách liên kết đơn. Mỗi `Node` giữ mã khách trong `data` và tham chiếu `next`. `PreorderList` giữ `head`, `tail` và số lượng node `_size`; các thao tác không lưu node trong Python list. Vị trí nghiệp vụ được đánh số từ 1.

## 2. Input, xử lý và output

| Chức năng | Input | Xử lý và output |
|---|---|---|
| Xem toàn bộ | Chọn `1`, sau đó chọn `1` | In chuỗi `KH101 -> ... -> None` và `Tổng: <n> khách`. |
| Xem một trang | Chọn `1`, sau đó chọn `2` và nhập vị trí bắt đầu | In tối đa 3 dòng có số thứ tự tuyệt đối, ví dụ `4. KH104`. Trang cuối có thể ít hơn 3 khách. |
| Khách đặt cọc | Chọn `2`, nhập mã khách | Mã hợp lệ và chưa tồn tại được thêm cuối; in vị trí mới. |
| Chèn khách ưu tiên | Chọn `3`, nhập mã khách rồi vị trí | Kiểm tra mã trước; chèn tại vị trí `1..n+1`, cập nhật `head`/`tail` khi cần. |
| Hủy suất | Chọn `4`, nhập vị trí | Hủy node tại `1..n`; cập nhật `head`/`tail` khi cần và in mã đã hủy. |
| Thoát | Chọn `5` | In `Đã thoát chương trình.` và kết thúc. |

### Dữ liệu sai và trường hợp biên

- Mã khách được bỏ khoảng trắng ngoài và chuẩn hóa chữ hoa; định dạng chấp nhận là `KH` theo sau bởi đúng 3 chữ số. Mã sai in `Mã khách không hợp lệ. Vui lòng nhập theo dạng KH001.`.
- Mã trùng được phát hiện trước khi hỏi vị trí chèn; in `Mã khách <mã> đã tồn tại.`.
- Lựa chọn menu chính hoặc menu xem không thuộc lựa chọn hợp lệ in `Lựa chọn không hợp lệ.` rồi quay lại menu chính.
- Vị trí không phải số nguyên hoặc ngoài giới hạn in thông báo vị trí không hợp lệ cùng giới hạn hiện tại rồi quay lại menu chính. Giới hạn chèn là `1..n+1`; hủy và xem trang là `1..n`.
- Hủy khi danh sách rỗng in `Danh sách đang trống, không có khách để hủy.`. Xem trang khi danh sách rỗng in `Danh sách hiện không có khách.`.
- Thêm đầu danh sách rỗng làm node mới vừa là `head` vừa là `tail`. Hủy node cuối cùng đặt cả hai về `None`.
- Trang bắt đầu tại `n-1` chứa hai khách; trang bắt đầu tại `n` chứa một khách.

## 3. Luồng chương trình

```text
Khởi tạo make_list() với KH101..KH105
Lặp:
    In menu chính, nhận lựa chọn
    1: nhận lựa chọn xem
       1: in toàn bộ và tổng
       2: nhận vị trí hợp lệ, in tối đa 3 khách
       khác: báo lựa chọn không hợp lệ
    2: nhận và kiểm tra mã; nếu hợp lệ, append và báo vị trí
    3: nhận và kiểm tra mã; nếu hợp lệ, nhận vị trí 1..n+1,
       insert_at và báo kết quả
    4: nếu rỗng thì báo lỗi; nếu không, nhận vị trí 1..n,
       remove_at và báo khách đã hủy
    5: in thông báo thoát và dừng
    khác: báo lựa chọn không hợp lệ
```

## 4. Sơ đồ con trỏ

`X` là node mới; mũi tên là `next`.

### Chèn vị trí 1 (danh sách không rỗng)

Trước:

```text
head -> A -> B -> ... -> tail -> None
```

Thao tác: `X.next = head`, rồi `head = X`.

Sau:

```text
head -> X -> A -> B -> ... -> tail -> None
```

`tail` không đổi.

### Chèn giữa, vị trí k

Trước:

```text
... -> P(k-1) -> N(k) -> ...
```

Thao tác: `X.next = P.next`, rồi `P.next = X`.

Sau:

```text
... -> P(k-1) -> X(k) -> N(k+1) -> ...
```

`head` và `tail` không đổi.

### Chèn cuối, vị trí n+1

Trước:

```text
head -> ... -> tail -> None
```

Thao tác: `tail.next = X`, rồi `tail = X`.

Sau:

```text
head -> ... -> tail_cũ -> X(tail) -> None
```

Nếu danh sách rỗng, `head = tail = X`.

### Hủy vị trí n (n > 1)

Trước:

```text
head -> ... -> P(n-1) -> R(n=tail) -> None
```

Thao tác: `P.next = R.next` (tức `None`), rồi `tail = P`.

Sau:

```text
head -> ... -> P(tail) -> None
```

Nếu hủy node duy nhất, `head = tail = None`.

## 5. Độ phức tạp

Vì lưu `tail`, append và chèn cuối chỉ cần số node không đổi lượt đi (O(1)); chèn/hủy vị trí tổng quát cần đi qua tối đa `k-1` node để tới node trước vị trí k. `get(k)` cần tối đa `k-1` lượt đi. Hủy tại k cần tìm node k-1 (trừ trường hợp đầu), tối đa `k-2` bước từ `head`.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `get(k)` | O(k), tối đa k-1 lượt đi | O(1) |
| `insert_at(k)` | O(1) ở đầu/cuối; O(k) ở giữa | O(1) |
| `remove_at(k)` | O(1) ở đầu; O(k) ở vị trí khác, kể cả cuối do phải tìm node trước | O(1) |
| `page(start)` | O(start + min(3, n-start+1)) từ `head` với thao tác lấy node đầu trang | O(1) ngoài chuỗi output |

Chèn vị trí 1 trong danh sách liên kết đơn là O(1), chỉ đổi `head`. Với Python list, chèn đầu là O(n) do phải dời các phần tử hiện có.
