SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao danh sách đơn mẫu."""
    orders = []
    for item in SAMPLE_ORDERS:
        orders.append(item.copy())
    return orders


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    total = 0
    for order in orders:
        total += order[3]
    return len(orders), total


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    clean_code = code.strip().upper()
    comparisons = 0
    for order in orders:
        comparisons += 1
        if order[0] == clean_code:
            return order, comparisons
    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    clean_code = code.strip().upper()
    clean_name = name.strip()
    clean_district = district.strip()
    clean_cod_text = str(cod_text).strip()

    if clean_code == "":
        raise ValueError("Mã đơn không được để trống")

    for order in orders:
        if order[0] == clean_code:
            raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    if clean_name == "":
        raise ValueError("Người nhận không được để trống")

    if clean_district == "":
        raise ValueError("Quận không được để trống")

    if not clean_cod_text.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    cod = int(clean_cod_text)
    new_order = [clean_code, clean_name, clean_district, cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    clean_district = district.strip().lower()
    count = 0
    for order in orders:
        if order[2].lower() == clean_district:
            count += 1
    return count