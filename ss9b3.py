# Phân tích và thiết kế giải pháp
# 1. Phân tích Input / Output
# Input
# Người dùng nhập:
# Lựa chọn menu (int)
# 1 → Hiển thị danh sách
# 2 → Thêm đơn hàng
# 3 → Xóa đơn hàng
# 4 → Thoát
# Mã đơn hàng (string)
# Ví dụ: " ge004 "
# Output
# Hiển thị danh sách đơn hàng
# Thông báo thêm/xóa thành công
# Thông báo lỗi nếu dữ liệu không hợp lệ
# Thông báo thoát chương trình
# Ví dụ:
# Danh sách đơn hàng hiện tại:
# 1. GE001
# 2. GE002
# 3. GE003
# 2. Đề xuất giải pháp
# Danh sách lưu dữ liệu
# Sử dụng list để lưu mã đơn hàng:
# order_list = ["GE001", "GE002", "GE003"]
# Các hàm và phương thức cần dùng
# Chuẩn hóa dữ liệu
# Hàm	Công dụng
# strip()	Xóa khoảng trắng đầu/cuối
# upper()	Chuyển thành chữ hoa
# Ví dụ:
# delete_order = input().strip().upper()
# Thêm đơn hàng
# Sử dụng:
# append()
# Ví dụ:
# order_list.append(delete_order)
# Xóa đơn hàng
# Kiểm tra tồn tại:
# if delete_order in order_list:
# Xóa:
# remove()
# Kiểm tra menu hợp lệ
# 3. Thiết kế thuật toán (Pseudocode)
# Khởi tạo danh sách đơn hàng
# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu nhập không phải số:
#         Thông báo lỗi
#         Quay lại menu
#     Nếu chọn 1:
#         Nếu danh sách rỗng:
#             In thông báo rỗng
#         Ngược lại:
#             Hiển thị toàn bộ đơn hàng
#     Nếu chọn 2:
#         Nhập mã đơn hàng
#         Chuẩn hóa dữ liệu
#         Thêm vào danh sách
#         Thông báo thành công
#     Nếu chọn 3:
#         Nhập mã cần xóa
#         Chuẩn hóa dữ liệu
#         Nếu tồn tại:
#             Xóa khỏi danh sách
#             Thông báo thành công
#         Ngược lại:
#             Báo không tìm thấy
#     Nếu chọn 4:
#         Thoát chương trình
#         Dừng vòng lặp
#     Ngược lại:
#         Báo lựa chọn không hợp lệ

order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = input('''===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
        1. Hiển thị danh sách đơn hàng
        2. Thêm đơn hàng mới
        3. Xóa đơn hàng theo mã
        4. Thoát chương trình
        ==============================
        > Nhập lựa chọn (1 - 4): ''').strip()
    match choice:
        case '1':
            if len(order_list) == 0: 
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list):
                    print(f'{i+1}. {order}')

        case '2': 
            new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            if new_order == "":
                print("Mã đơn hàng không được để trống!")
            else:
                order_list.append(new_order)

            print(order_list)

        case '3': 
            delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()

            if delete_order == "":
                print("Không để trống")
            elif delete_order in order_list:
                order_list.remove(delete_order)
                print(f"Đã xóa thành công đơn hàng.")
                print(f"Danh sách đơn hàng cập nhật: {order_list}")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case '4':
            print("Thoát chương trình.")
            break

        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
            continue