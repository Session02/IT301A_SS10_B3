"""Kiểm tra bài Sapo (tự viết). Chạy: python3 kiem_tra.py"""
import subprocess
import sys

from mau_in import LinkedStack, check_template, make_templates

n_ok = 0


def check(name, cond):
    global n_ok
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        sys.exit(1)
    n_ok += 1


# 1. ngăn xếp
s = LinkedStack()
s.push(1); s.push(2)
check("1 LIFO + size", s.peek() == 2 and s.pop() == 2 and s.pop() == 1 and s.is_empty() and s.size() == 0)
try:
    s.pop()
    check("1 pop rỗng", False)
except IndexError as e:
    check("1 pop rỗng", str(e) == "ngăn xếp rỗng")

# 2. mẫu hợp lệ
check("2 các mẫu có sẵn hợp lệ", all(check_template(t) is None for t in make_templates()))
for t in ["", "abc", "{[()]}", '"{" "}"', "{a}[b](c)", '"(không" {x}']:
    check(f"2 hợp lệ {t!r}", check_template(t) is None)

# 3. bốn dạng lỗi và các bẫy
cases = {
    "Tổng: {tong_tien": "Vị trí 7: dấu '{' chưa được đóng",
    "Giảm (10%]": "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6",
    "Phí ship)": "Vị trí 9: dấu ')' không có dấu mở tương ứng",
    "([)]": "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2",
    "a)(": "Vị trí 2: dấu ')' không có dấu mở tương ứng",
    "{[(": "Vị trí 3: dấu '(' chưa được đóng",
    'ab "{ x': "Vị trí 4: dấu nháy kép chưa được đóng",
    '"a" "b': "Vị trí 5: dấu nháy kép chưa được đóng",
}
for t, expected in cases.items():
    check(f"3 {t!r}", check_template(t) == expected)

# 4. độ dài lớn, không đệ quy
check("4 200000 ngoặc mở: báo ngoặc cuối", check_template("(" * 200000) == "Vị trí 200000: dấu '(' chưa được đóng")
check("4 200000 cặp đúng", check_template("()" * 100000) is None)
src = open("mau_in.py", encoding="utf-8").read()
check("4 check_template không dùng list làm ngăn xếp", "stack = LinkedStack()" in src)


# 5. main.py
def run(text):
    return subprocess.run([sys.executable, "main.py"], input=text, capture_output=True, text=True).stdout


out = run("1\n3\n2\nTổng: {tong_tien\n3\n2\nGiảm (10%]\n3\n1\nPhí ship)\n4\n")
check("5 màn hình mẫu", "1. Khách: {ten_khach} - Đơn [ma_don]\n2. Tổng tiền: (tong_tien) đồng\n3. Ghi chú: \"(không xuất hóa đơn đỏ\" {ghi_chu}" in out
      and "Vị trí 7: dấu '{' chưa được đóng" in out
      and "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6" in out
      and "Mẫu in: Không hợp lệ\n" in out)
out = run("2\n   \n2\n" + "a" * 201 + "\n2\n{a\n2\nĐơn {ma}\n1\n3\n7\n3\n1\n\n9\n4\n")
check("5 thêm sai/đúng, menu sai", out.count("Lỗi: Mẫu in phải từ 1 đến 200 ký tự") == 3
      and "Vị trí 1: dấu '{' chưa được đóng" in out and "Đã thêm mẫu in số 4." in out
      and "4. Đơn {ma}" in out and "Lựa chọn không hợp lệ.\n" in out
      and "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4." in out and out.rstrip().endswith("Tạm biệt!"))
check("5 hết input không lỗi", subprocess.run([sys.executable, "main.py"], input="", capture_output=True, text=True).returncode == 0)
print(f"\nTất cả {n_ok} mục đạt.")
