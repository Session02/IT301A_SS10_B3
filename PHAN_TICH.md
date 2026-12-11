# Phân tích: Sapo Print Template (kiểm tra ngoặc bằng ngăn xếp)

> Đề không kèm file mẫu nên tên hàm, kiểu trả về và các thông báo đề không ghi chữ (ngoặc đóng thừa, nháy kép chưa đóng, thêm mẫu, độ dài) do mình tự đặt. Có thể khác bản của thầy.

## 1. Vào / ra

`check_template(mẫu)` trả `None` nếu hợp lệ, ngược lại trả thông báo của **lỗi đầu tiên**. Vị trí đếm từ 1.

| Chức năng | Vào | Ra (thường) | Bẫy |
|---|---|---|---|
| 1. Xem | không | `1. <mẫu>` ... mỗi mẫu một dòng | |
| 2. Thêm | một mẫu | `Đã thêm mẫu in số <n>.` nếu hợp lệ | trống / hơn 200 ký tự: `Lỗi: Mẫu in phải từ 1 đến 200 ký tự`; sai ngoặc: in thông báo lỗi, không thêm |
| 3. Kiểm tra | 1 hoặc 2, rồi mẫu | `Hợp lệ`; sai thì `Không hợp lệ` (cách 1) hoặc chi tiết lỗi (cách 2) | menu phụ sai: `Lựa chọn không hợp lệ.`; mẫu trống/quá dài như chức năng 2 |
| 4. Thoát | | `Tạm biệt!` | menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Bốn dạng lỗi:
1. `Vị trí p: dấu 'c' không có dấu mở tương ứng`: gặp ngoặc đóng khi ngăn xếp rỗng.
2. `Vị trí p: dấu 'c' không khớp với 'o' ở vị trí q`: ngoặc đóng khác loại với ngoặc mở trên đỉnh.
3. `Vị trí p: dấu nháy kép chưa được đóng`: hết mẫu mà còn trong nháy kép.
4. `Vị trí p: dấu 'c' chưa được đóng`: hết mẫu, ngăn xếp còn ngoặc; báo ngoặc ở đỉnh (mở gần cuối nhất).

Nếu cuối mẫu vừa có nháy kép chưa đóng vừa có ngoặc chưa đóng thì báo nháy kép (mọi thứ sau nháy đó đều là chữ nguyên văn nên không xét ngoặc được nữa).

Bẫy: `([)]` báo vị trí 3; `"{" "}"` hợp lệ; `a)(` báo vị trí 2 (dừng ở lỗi đầu tiên, không đợi tới `(` chưa đóng); `{[(` báo vị trí 3.

## 2. Luồng `check_template`

```
stack = rỗng; quote_start = None
với mỗi ký tự c ở vị trí p:
    nếu đang trong nháy kép: nếu c là '"' thì quote_start = None; bỏ qua c
    nếu c là '"':  quote_start = p
    nếu c mở:      push (c, p)
    nếu c đóng:    nếu stack rỗng -> lỗi 1
                   nếu đỉnh không cùng loại -> lỗi 2
                   ngược lại pop
hết mẫu: quote_start còn -> lỗi 3; stack còn -> lỗi 4 (đỉnh); ngược lại hợp lệ
```

## 3. Chạy tay (ngăn xếp ghi `(ký tự, vị trí)`, đỉnh ở bên phải)

`Giảm (10%]`:

| Ký tự (vị trí) | Ngăn xếp sau bước |
|---|---|
| `(` (6) | [ (,6 ] |
| `1`, `0`, `%` | không đổi |
| `]` (10) | đỉnh là `(` không khớp `]` → **dừng**: "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6" |

`([)]`:

| Ký tự (vị trí) | Ngăn xếp sau bước |
|---|---|
| `(` (1) | [ (,1 ] |
| `[` (2) | [ (,1 ; [,2 ] |
| `)` (3) | đỉnh là `[` không khớp `)` → **dừng**: "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2" |

## 4. Vì sao chỉ đếm số ngoặc là không đủ

Đếm chỉ biết số mở bằng số đóng, không biết **thứ tự** và **loại**. `([)]` có đúng 2 mở, 2 đóng, mỗi loại cân bằng, nhưng cặp bị chéo nhau. `)(` cũng cân bằng mà sai. Ngăn xếp nhớ ngoặc mở **gần nhất chưa đóng**, đúng thứ tự "mở sau đóng trước", và nhớ cả vị trí nên báo được chỗ lỗi.

## 5. Độ phức tạp

- Thời gian: **O(n)** theo độ dài mẫu: mỗi ký tự xét một lần, push/pop/peek đều O(1).
- Bộ nhớ ngăn xếp nhiều nhất khi mẫu có **toàn ngoặc mở** (ví dụ `{[(` ... không đóng cái nào): ngăn xếp chứa n phần tử, **O(n)**. Mẫu cân bằng kiểu `()()()` chỉ cần 1 phần tử. Do đề giới hạn 200 ký tự nên tối đa 200 phần tử.

## 6. Kiểm tra

`python3 kiem_tra.py`: 23 mục (ngăn xếp; mẫu hợp lệ; bốn dạng lỗi và các bẫy; mẫu 200 000 ký tự để chắc không đệ quy; chạy `main.py` với màn hình mẫu, dữ liệu sai, menu sai, hết input). Tất cả đạt.
