# 1. Sau khi chạy dòng lệnh delivery_orders.insert(0, "GE000"), danh sách thay đổi thế nào?
# danh sách chèn "GE000" vào đầu và đẩy các phần tử khác sang phải: ["GE000", "GE001", "GE002", "GE003-CANCEL", "GE004"]

# 2. Vì sao dòng lệnh delivery_orders[1] = "GE002-UPDATE" lại sửa sai đơn hàng?
# vì sau khi chèn "GE000" vào đầu, phần tử "GE001" bị đẩy xuống index 1.

# 3. Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?
# nằm ở index 2.

# 4. Vì sao dòng lệnh delivery_orders.remove(3) gây lỗi?
# vì phương thức remove() tìm kiếm để xóa theo giá trị chứ không phải index.

# 5. Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
# xóa theo giá trị.

# 6. Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
# cần viết: delivery_orders.remove("GE003-CANCEL")

# 7. Phương thức pop() có tác dụng gì?
# để xóa phần tử cuối cùng ra khỏi danh sách và trả về giá trị của phần tử đó.

# 8. Vì sao chương trình báo lỗi khi in biến transferred_order?
# vì lệnh cũ gọi trực tiếp delivery_orders.pop() mà không gán kết quả

# 9. Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?
# cần viết: transferred_order = delivery_orders.pop()

# Sửa lỗi
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
current_order = "Chưa có đơn nào đang giao"

while True:
    print("+===========================================+")
    print("            HỆ THỐNG QUẢN LÝ GRAB EXPRESS            ")
    print("+===========================================+")
    print("1. Thêm đơn hàng mới và chèn đơn hỏa tốc")
    print("2. Sửa mã đơn hàng bị nhập sai")
    print("3. Xóa đơn hàng bị khách hủy")
    print("4. Bắt đầu đi giao đơn hàng đầu tiên")
    print("5. Thoát chương trình")
    print("+============================================+")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            express_orders.append("GE104")
            express_orders.insert(0, "GE100-FAST")
            print("Đã thêm đơn hàng mới và cập nhật đơn hỏa tốc!")
            print("Danh sách hiện tại:", express_orders)

        case "2":
            express_orders[2] = "GE102-UPDATED"
            print("Đã sửa mã đơn hàng nhập sai thành công!")
            print("Danh sách hiện tại:", express_orders)

        case "3":
            express_orders.remove("GE103-CANCEL")
            print("Đã xóa đơn hàng hủy khỏi hệ thống!")
            print("Danh sách hiện tại:", express_orders)

        case "4":
            current_order = express_orders.pop(0)
            print("Danh sách đơn hàng còn lại:", express_orders)
            print("Đơn hàng đang giao:", current_order)
            
        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")