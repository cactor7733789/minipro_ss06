# câu 1:
stock = int(input("nhập số lượng tồn kho: "))

if stock >= 50:
    print("tình trạng: hàng đầy kho!!!")
elif stock >= 10 and stock < 50:
    print("tình trạng: Mức an toàn!!!")
elif stock < 10:
    print("tình trạng: sắp hết hàng , cần báo cáo nhập thêm!!!")