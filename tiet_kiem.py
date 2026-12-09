MAX_MONTHS = 600


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    text = text.strip()
    if not text.isdigit() or not 1000000 <= int(text) <= 10000000000:
        return "Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000"
    return int(text)


def parse_rate(text):
    msg = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"
    whole, _, frac = text.strip().replace(",", ".").partition(".")
    if not whole.isdigit() or len(frac) > 2 or (frac and not frac.isdigit()):
        return msg
    val = int(whole) * 100 + int((frac + "00")[:2])
    if val > 2000:
        return msg
    return val


def balance_after(principal, rate_bp, months):
    if months <= 0:
        return principal
    return balance_after(principal + principal * rate_bp // 120000, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    if principal >= target:
        return months
    if months >= MAX_MONTHS:
        return "Cần hơn 600 tháng để đạt mục tiêu"
    lai = principal * rate_bp // 120000
    if lai == 0:
        return "Số dư không tăng, không bao giờ đạt mục tiêu"
    return months_to_reach(principal + lai, rate_bp, target, months + 1)


def yearly_table(principal, rate_bp, years):
    if years <= 0:
        return []
    b = balance_after(principal, rate_bp, 12)
    return [b] + yearly_table(b, rate_bp, years - 1)
