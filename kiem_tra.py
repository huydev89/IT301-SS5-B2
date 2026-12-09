import main
from tiet_kiem import balance_after, months_to_reach, yearly_table

KEYS = ['2', '1', '100000000', '6,5', '2', '12', '3', '120000000', '4', '3', '3', '100000000000', '1', '1000000', '0', '3', '2000000', '2', '601', '1', '5000000', '25', 'abc', '5']


def check_balance():
    if balance_after(100000000, 650, 0) != 100000000 or balance_after(100000000, 650, 1) != 100541666:
        return "sai 0 hoặc 1 tháng"
    if balance_after(100000000, 650, 12) != 106697178 or balance_after(5000000, 0, 24) != 5000000:
        return "sai 12 tháng hoặc lãi 0%"
    return None


def check_months():
    if months_to_reach(100000000, 650, 100000000) != 0 or months_to_reach(100000000, 650, 120000000) != 34:
        return "sai"
    return None


def check_never():
    if months_to_reach(1000000, 0, 2000000) != "Số dư không tăng, không bao giờ đạt mục tiêu":
        return "lỗi lãi 0%"
    if months_to_reach(100000, 1, 200000) != "Số dư không tăng, không bao giờ đạt mục tiêu":
        return "lỗi lãi nhỏ"
    return None


def check_too_long():
    if months_to_reach(1000000, 650, 10000000000) != "Cần hơn 600 tháng để đạt mục tiêu":
        return "sai"
    return None


def check_table():
    if yearly_table(100000000, 650, 3) != [106697178, 113842881, 121467143]:
        return "sai bảng 3 năm"
    if yearly_table(100000000, 650, 0) != [] or len(yearly_table(1000000, 2000, 50)) != 50:
        return "sai 0 hoặc 50 năm"
    return None


def check_cli():
    inputs = KEYS[:]
    out = []

    def fake_input(prompt=""):
        return inputs.pop(0)

    def fake_print(s=""):
        out.append(str(s))

    main.input = fake_input
    main.print = fake_print
    main.main()

    text = "\n".join(out)
    lines = [
        "Chưa nhập tiền gửi và lãi suất (chức năng 1).", "Đã lưu: gửi 100.000.000đ, lãi 6.50%/năm.",
        "Sau 12 tháng: 106.697.178đ", "Cần 34 tháng để đạt 120.000.000đ.", "Năm 3: 121.467.143đ",
        "Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000", "Đã lưu: gửi 1.000.000đ, lãi 0.00%/năm.",
        "Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu", "Lỗi: Số tháng phải là số nguyên từ 1 đến 600",
        "Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!",
    ]
    pos = 0
    for line in lines:
        k = text.find(line, pos)
        if k < 0:
            return f'thiếu "{line}"'
        pos = k + len(line)
    return None


CHECKS = [
    ("số dư sau n tháng (đệ quy)", check_balance),
    ("số tháng để đạt mục tiêu (đệ quy)", check_months),
    ("số dư không tăng thì dừng ngay, không đệ quy vô hạn", check_never),
    ("cần hơn 600 tháng: báo lỗi, không RecursionError", check_too_long),
    ("bảng số dư cuối mỗi năm (đệ quy)", check_table),
    ("chạy thử main.py với các thao tác mẫu", check_cli),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        err = check()
        if err is None:
            print("ĐẠT      |", name)
            passed += 1
        else:
            print("CHƯA ĐẠT |", name, "-", err)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
