from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    print("\n===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    s = input(prompt).strip()
    if not s.isdigit() or int(s) < low or int(s) > high:
        return message
    return int(s)


def main():
    p = None
    r = None
    while True:
        show_menu()
        c = input("Chọn chức năng (1-5): ").strip()
        if c == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break
        if c not in ("1", "2", "3", "4"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        if c != "1" and p is None:
            print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            continue
        if c == "1":
            pm = parse_money(input("Tiền gửi (đồng): "))
            if type(pm) == str:
                print(f"Lỗi: {pm}")
                continue
            rm = parse_rate(input("Lãi suất (%/năm): "))
            if type(rm) == str:
                print(f"Lỗi: {rm}")
                continue
            p = pm
            r = rm
            print(f"Đã lưu: gửi {money(p)}, lãi {r / 100:.2f}%/năm.")
        elif c == "2":
            m = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
            if type(m) == str:
                print(f"Lỗi: {m}")
            else:
                print(f"Sau {m} tháng: {money(balance_after(p, r, m))}")
        elif c == "3":
            t = parse_money(input("Số tiền mục tiêu (đồng): "))
            if type(t) == str:
                print(f"Lỗi: {t}")
                continue
            kq = months_to_reach(p, r, t)
            if type(kq) == str:
                print(f"Lỗi: {kq}")
            else:
                print(f"Cần {kq} tháng để đạt {money(t)}.")
        elif c == "4":
            y = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
            if type(y) == str:
                print(f"Lỗi: {y}")
            else:
                ds = yearly_table(p, r, y)
                for i in range(len(ds)):
                    print(f"Năm {i + 1}: {money(ds[i])}")


if __name__ == "__main__":
    main()
