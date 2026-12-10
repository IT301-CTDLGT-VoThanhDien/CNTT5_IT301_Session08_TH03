"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                print("1. Toàn bộ  2. Một trang 3 khách")
                view_choice = input("Chọn cách xem: ").strip()
                if view_choice == "1":
                    print(customers.to_text())
                    print(f"Tổng: {customers.count()} khách")
                elif view_choice == "2":
                    for position, code in page(customers, input("Từ vị trí: ")):
                        print(f"{position}. {code}")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "2":
                code, position = deposit(customers, input("Mã khách: "))
                print(f"Đã nhận cọc của {code}, vị trí {position}.")
            elif choice == "3":
                code_text = input("Mã khách: ")
                position_text = input("Vị trí chèn: ")
                code, position = prioritize(customers, code_text, position_text)
                print(f"Đã chèn {code} vào vị trí {position}.")
            elif choice == "4":
                code, position = cancel_at(customers, input("Vị trí hủy: "))
                print(f"Đã hủy suất của {code} (vị trí {position}).")
            elif choice == "5":
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
