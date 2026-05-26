delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)


# Danh sách đơn hàng ban đầu
#delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
#delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
#delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
#delivery_orders[1] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
#delivery_orders.remove(3)

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
#delivery_orders.pop()

#print("Danh sách đơn hàng còn lại:", delivery_orders)
#print("Đơn hàng được bàn giao:", transferred_order)

# cái insert(0, value) chèn phần tử vào đầu danh sách, nên khi khi order ở vị trí 1 thì nó không phải GE002
#remove() xóa theo giá trị, xóa theo vị trí thì trong danh sách không tồn tại phần tử 3
# biến pop() chưa được tạo