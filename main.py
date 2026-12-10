"""Interactive command-line interface for CellphoneS pre-orders."""

import re

from dat_coc import PreorderList, make_list, to_text


CUSTOMER_ID_PATTERN = re.compile(r"KH\d{3}\Z")


def _read_customer_id(preorder_list):
    customer_id = input("Mã khách: ").strip().upper()
    if CUSTOMER_ID_PATTERN.fullmatch(customer_id) is None:
        print("Mã khách không hợp lệ. Vui lòng nhập theo dạng KH001.")
        return None
    if preorder_list.contains(customer_id):
        print(f"Mã khách {customer_id} đã tồn tại.")
        return None
    return customer_id


def _read_position(prompt, minimum, maximum):
    raw_position = input(prompt).strip()
    try:
        position = int(raw_position)
    except ValueError:
        print(f"Vị trí không hợp lệ. Vui lòng nhập số nguyên từ {minimum} đến {maximum}.")
        return None
    if position < minimum or position > maximum:
        print(f"Vị trí không hợp lệ. Vui lòng nhập từ {minimum} đến {maximum}.")
        return None
    return position


def _view_list(preorder_list):
    print("1. Toàn bộ  2. Một trang 3 khách")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print(to_text(preorder_list))
        print(f"Tổng: {len(preorder_list)} khách")
    elif choice == "2":
        if len(preorder_list) == 0:
            print("Danh sách hiện không có khách.")
            return
        position = _read_position("Từ vị trí: ", 1, len(preorder_list))
        if position is not None:
            print(preorder_list.page(position))
    else:
        print("Lựa chọn không hợp lệ.")


def _add_customer(preorder_list):
    customer_id = _read_customer_id(preorder_list)
    if customer_id is None:
        return
    position = preorder_list.append(customer_id)
    print(f"Đã nhận cọc của {customer_id}, vị trí {position}.")


def _insert_priority_customer(preorder_list):
    customer_id = _read_customer_id(preorder_list)
    if customer_id is None:
        return
    position = _read_position("Vị trí chèn: ", 1, len(preorder_list) + 1)
    if position is None:
        return
    preorder_list.insert_at(position, customer_id)
    print(f"Đã chèn khách ưu tiên {customer_id} tại vị trí {position}.")


def _cancel_customer(preorder_list):
    if len(preorder_list) == 0:
        print("Danh sách đang trống, không có khách để hủy.")
        return
    position = _read_position("Vị trí cần hủy: ", 1, len(preorder_list))
    if position is None:
        return
    removed = preorder_list.remove_at(position)
    print(f"Đã hủy suất của {removed.data} tại vị trí {position}.")


def main():
    preorder_list = make_list()
    while True:
        print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
        print("1. Xem danh sách")
        print("2. Khách đặt cọc")
        print("3. Chèn khách ưu tiên")
        print("4. Hủy suất theo vị trí")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _view_list(preorder_list)
        elif choice == "2":
            _add_customer(preorder_list)
        elif choice == "3":
            _insert_priority_customer(preorder_list)
        elif choice == "4":
            _cancel_customer(preorder_list)
        elif choice == "5":
            print("Đã thoát chương trình.")
            return
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
