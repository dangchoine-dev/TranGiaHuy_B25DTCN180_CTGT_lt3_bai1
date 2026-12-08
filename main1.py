from donhang1 import make_orders, total_cod, add_order, find_order, count_by_district


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def print_menu():
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def main():
    orders = make_orders()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            i = 1
            for order in orders:
                money_str = format_money(order[3])
                print(f"{i}. {order[0]} | {order[1]} | {order[2]} | {money_str}")
                i += 1
            count, total = total_cod(orders)
            print(f"Tổng: {count} đơn, thu hộ {format_money(total)}")

        elif choice == "2":
            code = input("Nhập mã đơn: ")
            receiver = input("Nhập người nhận: ")
            district = input("Nhập quận: ")
            cod_input = input("Nhập tiền thu hộ: ")

            try:
                new_order = add_order(orders, code, receiver, district, cod_input)
                print(f"Đã thêm đơn {new_order[0]}. Hiện có {len(orders)} đơn.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            code = input("Nhập mã đơn: ")
            found_order, comparisons = find_order(orders, code)
            clean_code = code.strip().upper()
            if found_order is not None:
                money_str = format_money(found_order[3])
                print(f"Tìm thấy: {found_order[0]} | {found_order[1]} | {found_order[2]} | {money_str} (đã so sánh {comparisons} mã).")
            else:
                print(f"Không tìm thấy đơn {clean_code} (đã so sánh {comparisons} mã).")

        elif choice == "4":
            district = input("Nhập tên quận: ")
            clean_district = district.strip()
            count = count_by_district(orders, clean_district)
            print(f"Quận {clean_district} có {count} đơn.")

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()