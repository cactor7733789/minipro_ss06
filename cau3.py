ton_kho = 100
while True:
    xuat_kho = int(input("nhập vào số lượng muốn xuất: "))
    if xuat_kho < 0:
        print("số lượng tồn kho không được là số âm!")
    elif xuat_kho > ton_kho:
        print("số lượng tồn kho không đủ , vui lòng nhập lại!")
    elif xuat_kho >= 0 and xuat_kho <= 100:
        ton_kho = ton_kho - xuat_kho
        print("----xuất kho thành công----")
        print(f"tồn kho còn lại: {ton_kho}")
        break