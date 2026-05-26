"""
(1) Phân tích và thiết kế giải pháp
    Input
        Lựa chọn menu: string
        Mã đơn hàng: string
        Trạng thái đơn hàng: string
        Vị trí sửa/xóa: string
    Output
        Danh sách đơn hàng
        Thông báo thêm/sửa/xóa thành công
        Thống kê số lượng đơn theo trạng thái
        Thông báo lỗi khi nhập sai
    Giải pháp
        Dùng list để lưu đơn hàng
        Dùng:
            append() để thêm
            pop() để xóa theo vị trí
            gán qua index để sửa
            strip() và upper() để chuẩn hóa dữ liệu
    Kiểm tra:
        Menu hợp lệ
        Vị trí là số
        Vị trí tồn tại trong danh sách
        Thuật toán
    Hiển thị menu chính
    Người dùng chọn chức năng
    Nếu:
        1 → Hiển thị danh sách
        2 → Mở menu cập nhật
        3 → Thống kê trạng thái
        4 → Thoát
    Trong menu cập nhật:
        Thêm đơn
        Sửa đơn theo vị trí
        Xóa đơn theo vị trí
        Quay lại menu chính
        Lặp lại cho đến khi thoát
"""
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    main_choice = input("Nhập lựa chọn: ").strip()

    if main_choice == "1":

        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")

            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    elif main_choice == "2":

        while True:

            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn: ").strip()

            if sub_choice == "1":

                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                order_status = input("Nhập trạng thái: ").strip().upper()

                new_order = f"{order_code} - {order_status}"

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            elif sub_choice == "2":

                edit_position = input("Nhập vị trí cần sửa: ").strip()

                if not edit_position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                edit_position = int(edit_position)

                if edit_position < 1 or edit_position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    order_status = input("Nhập trạng thái mới: ").strip().upper()

                    updated_order = f"{order_code} - {order_status}"

                    order_list[edit_position - 1] = updated_order

                    print("Cập nhật đơn hàng thành công!")

            elif sub_choice == "3":

                delete_position = input("Nhập vị trí cần xóa: ").strip()

                if not delete_position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                delete_position = int(delete_position)

                if delete_position < 1 or delete_position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    removed_order = order_list.pop(delete_position - 1)

                    print("Đã xóa đơn hàng:", removed_order)

            elif sub_choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    elif main_choice == "3":

        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        for order in order_list:

            parts = order.split(" - ")

            if len(parts) == 2:

                status = parts[1]

                if status == "PENDING":
                    pending_count += 1

                elif status == "DELIVERING":
                    delivering_count += 1

                elif status == "COMPLETED":
                    completed_count += 1

                elif status == "CANCELLED":
                    cancelled_count += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending_count)
        print("DELIVERING:", delivering_count)
        print("COMPLETED:", completed_count)
        print("CANCELLED:", cancelled_count)
        print("Tổng số đơn hàng:", len(order_list))

    elif main_choice == "4":

        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")