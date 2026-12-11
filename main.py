from mau_in import MSG_BAD_LENGTH, check_template, clean, make_templates, valid_length

MAIN_MENU = """===== SAPO - MẪU IN HÓA ĐƠN =====
1. Xem các mẫu in
2. Thêm mẫu in
3. Kiểm tra một mẫu
4. Thoát"""
BAD_SUB = "Lựa chọn không hợp lệ."
BAD_MAIN = "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."


def view(templates):
    for number, template in enumerate(templates, start=1):
        print(f"{number}. {template}")


def add(templates):
    template = clean(input("Mẫu in: "))
    if not valid_length(template):
        print(MSG_BAD_LENGTH)
        return
    error = check_template(template)
    if error is not None:
        print(error)
        return
    templates.append(template)
    print(f"Đã thêm mẫu in số {len(templates)}.")


def check(templates):
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print(BAD_SUB)
        return
    template = clean(input("Mẫu in: "))
    if not valid_length(template):
        print(MSG_BAD_LENGTH)
        return
    error = check_template(template)
    if error is None:
        print("Hợp lệ")
    elif mode == "1":
        print("Không hợp lệ")
    else:
        print(error)


def main():
    templates = make_templates()
    handlers = {"1": view, "2": add, "3": check}
    first = True
    while True:
        if not first:
            print()
        first = False
        print(MAIN_MENU)
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "4":
                print("Tạm biệt!")
                return
            if choice in handlers:
                handlers[choice](templates)
            else:
                print(BAD_MAIN)
        except EOFError:
            return


if __name__ == "__main__":
    main()
