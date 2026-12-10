# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu chính | Chuỗi `"1"` đến `"5"` (`str`) | Chạy chức năng tương ứng | Nhập ngoài 1–5 hoặc chữ (`"x"`, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem danh sách (menu phụ) | Chọn cách xem `"1"` hoặc `"2"` (`str`); nếu chọn `"2"` nhập thêm vị trí bắt đầu (`str` đổi sang `int`) | `1`: chuỗi `to_text()` và `Tổng: <n> khách`<br>`2`: tối đa 3 dòng `<vị trí>. <mã>` (trang cuối có thể ít hơn 3 khách) | Chọn sai menu phụ (`"x"`): `Lựa chọn không hợp lệ.`<br>Danh sách trống: `Lỗi: Danh sách đặt cọc đang trống`<br>Vị trí sai kiểu: `Lỗi: Vị trí phải là số nguyên`<br>Vị trí ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 2. Khách đặt cọc | Mã khách như `"kh106"`, `"KH106"` (`str`) | `Đã nhận cọc của <mã>, vị trí <v>.` | Sai dạng (`"K12"`, `"KH12"`, `"KH1234"`, `"KHabc"`, rỗng): `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>Mã đã có: `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | Mã khách (`str`) và vị trí từ `1` đến `n + 1` (`str` đổi sang `int`) | `Đã chèn <mã> vào vị trí <v>.` | Kiểm tra mã trước vị trí: lỗi mã in giống mục 2; vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; vị trí ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất theo vị trí | Vị trí từ `1` đến `n` (`str` đổi sang `int`) | `Đã hủy suất của <mã> (vị trí <v>).` | Danh sách trống: `Lỗi: Danh sách đặt cọc đang trống`<br>Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Vị trí ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | Không nhập thêm | `Đã lưu danh sách đặt cọc. Tạm biệt!` rồi thoát | Không có |

## 2. Luồng chương trình

1. Khởi tạo danh sách đặt cọc mẫu `customers = make_list()` (`KH101` đến `KH105`).
2. Vào vòng lặp `while True`:
   - Gọi `show_menu()` in menu 5 chức năng.
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: in menu phụ `1. Toàn bộ  2. Một trang 3 khách` và đọc `view_choice`:
     - `"1"`: in `customers.to_text()` và `Tổng: <customers.count()> khách`.
     - `"2"`: nhập `Từ vị trí`, gọi `page(customers, start_input)` trong `try ... except ValueError`: hợp lệ thì in từng dòng `<pos>. <code>`, lỗi thì in `Lỗi: <thông báo>`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - Nếu `choice == "2"`: nhập `Mã khách`, gọi `deposit(customers, code_input)` trong `try ... except ValueError`: hợp lệ in `Đã nhận cọc của <code>, vị trí <pos>.`, lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: nhập `Mã khách` và `Vị trí`, gọi `prioritize(customers, code_input, pos_input)` trong `try ... except ValueError` (hàm tự kiểm tra mã trước rồi mới kiểm tra vị trí `1..n+1`): hợp lệ in `Đã chèn <code> vào vị trí <pos>.`, lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: nhập `Vị trí cần hủy`, gọi `cancel_at(customers, pos_input)` trong `try ... except ValueError`: hợp lệ in `Đã hủy suất của <code> (vị trí <pos>).`, lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: in `Đã lưu danh sách đặt cọc. Tạm biệt!` rồi `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ con trỏ khi chèn, hủy

- **Chèn vào vị trí 1 (chỉ số 0):** ví dụ chèn `A` vào đầu danh sách `B -> D -> None`:
  - Node mới `A` đặt `A.next = head` (`B`).
  - Đổi `head = A` (`tail` giữ nguyên ở `D`; riêng trường hợp danh sách rỗng ban đầu thì gán cả `head = A` và `tail = A`).

```text
Trước:  head = B -> D -> None  (tail = D)
Sau:    head = A -> B -> D -> None  (tail = D)
```

- **Chèn vào giữa (vị trí `k`, chỉ số `k - 1`):** ví dụ chèn `C` vào vị trí 3 (sau `B`, trước `D`):
  - Duyệt tới `prev = B` (chỉ số `k - 2`).
  - Đặt `C.next = prev.next` (`D`), rồi đổi `prev.next = C`. `head` và `tail` không đổi.

```text
Trước:  head = A -> B -> D -> None  (tail = D)
                    ^prev
Sau:    head = A -> B -> C -> D -> None  (tail = D)
```

- **Chèn vào cuối (vị trí `n + 1`, chỉ số `n`):** ví dụ chèn `E` vào sau `D`:
  - Duyệt tới `prev = D` (chính là `tail`).
  - Đặt `E.next = None`, đổi `D.next = E`, và **cập nhật `tail = E`** (nếu không cập nhật `tail`, lần `add_last` tiếp theo sẽ nối sau `D` và làm mất `E`). `head` giữ nguyên.

```text
Trước:  head = A -> B -> C -> D -> None  (tail = D)
Sau:    head = A -> B -> C -> D -> E -> None  (tail = E)
```

- **Hủy ở cuối (vị trí `n`, chỉ số `n - 1`):** ví dụ hủy `D` khỏi `A -> B -> C -> D -> None`:
  - Duyệt tới `prev = C` (node đứng ngay trước `tail`), `target = D`.
  - Đổi `C.next = None`, và **lùi `tail = C`** (`head` giữ nguyên; nếu danh sách chỉ có 1 node và hủy vị trí 1 thì cả `head` và `tail` cùng về `None`).

```text
Trước:  head = A -> B -> C -> D -> None  (tail = D)
                         ^prev ^target
Sau:    head = A -> B -> C -> None  (tail = C)
```

## 4. Số node đi qua và Big-O

Với danh sách có `n` khách và vị trí `k` đếm từ `1` (chỉ số `k - 1`):

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `get(k - 1)` | Đi qua `k` node (từ `head` qua `k - 1` bước tới đúng node thứ `k`) | `O(n)` |
| `insert_at(k - 1, x)` | Với `k = 1`: 0 bước (`O(1)`). Với `k > 1`: đi qua `k - 1` node để tới node đứng trước vị trí chèn | `O(n)` (`O(1)` ở đầu) |
| `remove_at(k - 1)` | Với `k = 1`: 0 bước (`O(1)`). Với `k > 1`: đi qua `k - 1` node để tới node đứng trước node cần xóa | `O(n)` (`O(1)` ở đầu) |
| `page(k)` | Duyệt `count()` (`n` node) + đi `k - 1` bước tới vị trí `k` và đọc tối đa 3 node tiếp theo | `O(n)` |

## 5. So với list Python

Khi chèn một khách vào **vị trí 1** (đầu danh sách):

- **Danh sách liên kết đơn:** chỉ cần tạo 1 node mới, trỏ `node.next = head` rồi cập nhật `head = node`. Không phải dịch chuyển phần tử nào, luôn tốn đúng vài thao tác cố định -> **`O(1)`**.
- **`list` Python (`list.insert(0, x)`):** các phần tử nằm liên tiếp trong bộ nhớ nên phải dồn toàn bộ `n` phần tử hiện có sang phải một ô để trống vị trí `0` -> tốn **`O(n)`**.

Ngược lại, nếu chỉ truy cập đọc theo chỉ số `i`, `list[i]` làm trực tiếp trong `O(1)`, còn danh sách liên kết đơn phải đi từ `head` tới `i` nên tốn `O(n)`.
