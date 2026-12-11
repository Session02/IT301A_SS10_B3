"""Sapo: kiểm tra ngoặc trong mẫu in hóa đơn bằng ngăn xếp LinkedStack."""

MAX_LEN = 200
PAIRS = {")": "(", "]": "[", "}": "{"}   # ngoặc đóng -> ngoặc mở tương ứng
OPENERS = "([{"
MSG_BAD_LENGTH = "Lỗi: Mẫu in phải từ 1 đến 200 ký tự"


class Node:
    # Một nút của ngăn xếp: giá trị và nút nằm dưới nó
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def clean(text):
    # Có sẵn: bỏ khoảng trắng hai đầu
    return text.strip()


class LinkedStack:
    # Ngăn xếp bằng chuỗi nút, đỉnh ở head; push/pop/peek đều O(1)
    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(template):
    """Kiểm tra ngoặc () [] {} của mẫu (đã clean); vị trí đếm từ 1.

    Trả None nếu hợp lệ, ngược lại trả thông báo của LỖI ĐẦU TIÊN, một trong bốn dạng:
      - "Vị trí p: dấu 'c' không có dấu mở tương ứng"         (ngoặc đóng khi ngăn xếp rỗng)
      - "Vị trí p: dấu 'c' không khớp với 'o' ở vị trí q"      (ngoặc đóng không khớp ngoặc mở trên đỉnh)
      - "Vị trí p: dấu nháy kép chưa được đóng"                (hết mẫu mà còn trong nháy kép)
      - "Vị trí p: dấu 'c' chưa được đóng"                     (hết mẫu, ngoặc mở gần cuối nhất)
    Nội dung trong nháy kép "..." là chữ in nguyên văn nên ngoặc ở đó không tính.
    """
    stack = LinkedStack()        # lưu (ký tự mở, vị trí)
    quote_start = None           # vị trí nháy kép đang mở, None nếu đang ngoài nháy
    for position, char in enumerate(template, start=1):
        if quote_start is not None:
            if char == '"':
                quote_start = None
            continue
        if char == '"':
            quote_start = position
        elif char in OPENERS:
            stack.push((char, position))
        elif char in PAIRS:
            if stack.is_empty():
                return f"Vị trí {position}: dấu '{char}' không có dấu mở tương ứng"
            open_char, open_position = stack.peek()
            if open_char != PAIRS[char]:
                return (f"Vị trí {position}: dấu '{char}' không khớp với "
                        f"'{open_char}' ở vị trí {open_position}")
            stack.pop()
    if quote_start is not None:
        return f"Vị trí {quote_start}: dấu nháy kép chưa được đóng"
    if not stack.is_empty():
        open_char, open_position = stack.peek()
        return f"Vị trí {open_position}: dấu '{open_char}' chưa được đóng"
    return None


def make_templates():
    # Các mẫu đang dùng (3 mẫu hợp lệ)
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}',
    ]


def valid_length(template):
    # Mẫu (đã clean) phải từ 1 đến 200 ký tự
    return 1 <= len(template) <= MAX_LEN
