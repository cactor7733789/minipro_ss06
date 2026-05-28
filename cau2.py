#Câu 2: Vận dụng - Thống kê hàng lỗi thu hồi

Total_defective_items = 0

while True:
    input_defective_items = int(input("nhập vào số lượng hàng lỗi "))
    if input_defective_items != -1:
        Total_defective_items = Total_defective_items + input_defective_items
    else:
        break

print(f"tổng số hàng lỗi thu hồi trong ngày là : {Total_defective_items}")