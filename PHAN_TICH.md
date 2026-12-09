PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- Chức năng 1: nhập tiền (1tr-10tỷ), lãi (0-20%); sai -> báo Lỗi.
- Chức năng 2: nhập số tháng (1-600); in số dư. Chưa nhập 1 -> nhắc nhập; sai -> báo Lỗi.
- Chức năng 3: nhập mục tiêu; in số tháng cần đạt (đã đạt -> 0). Lãi = 0 -> báo không tăng; > 600 tháng -> báo cần hơn 600.
- Chức năng 4: nhập số năm (1-50); in số dư từng năm. Sai -> báo Lỗi.
- Menu: nhập 1-5; sai -> báo nhập lại.

2. Luồng chương trình
p = None; r = None
Lặp: in menu, đọc lựa chọn -> 5 thoát, ngoài 1-5 nhập lại, 2-4 chưa có p thì nhắc chức năng 1, hợp lệ thì chạy chức năng (nếu trả về chuỗi lỗi thì in Lỗi).

3. Ba hàm đệ quy
- balance_after: months <= 0 trả principal; gọi tiếp với months - 1; dừng khi months = 0.
- months_to_reach: principal >= target trả months, lai == 0 hoặc months >= 600 báo lỗi; gọi tiếp với months + 1; dừng khi đạt target, lai = 0 hoặc 600 tháng.
- yearly_table: years <= 0 trả []; tính b = balance_after(principal, rate_bp, 12) rồi [b] + yearly_table(b, rate_bp, years - 1); dừng khi years = 0.

4. Độ sâu đệ quy và giới hạn 600 tháng
months_to_reach tối đa 601 tầng gọi, nhỏ hơn giới hạn ~1.000 tầng của Python nên tránh được RecursionError.
