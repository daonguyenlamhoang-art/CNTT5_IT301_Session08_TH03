from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    customers = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")
            view_choice = input("Chọn cách xem: ").strip()
            if view_choice == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif view_choice == "2":
                start_input = input("Từ vị trí: ")
                try:
                    items = page(customers, start_input)
                    for pos, code in items:
                        print(f"{pos}. {code}")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            code_input = input("Mã khách: ")
            try:
                code, pos = deposit(customers, code_input)
                print(f"Đã nhận cọc của {code}, vị trí {pos}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            code_input = input("Mã khách: ")
            pos_input = input("Vị trí: ")
            try:
                code, pos = prioritize(customers, code_input, pos_input)
                print(f"Đã chèn {code} vào vị trí {pos}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            pos_input = input("Vị trí cần hủy: ")
            try:
                code, pos = cancel_at(customers, pos_input)
                print(f"Đã hủy suất của {code} (vị trí {pos}).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
