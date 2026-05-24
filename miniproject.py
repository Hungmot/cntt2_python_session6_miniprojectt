laptop = 0
phone = 0
tablet = 0

while True:
    print("\n--- MENU ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        print(f"Laptop ({laptop}): {'*' * laptop}")
        print(f"Phone ({phone}): {'*' * phone}")
        print(f"Tablet ({tablet}): {'*' * tablet}")

    elif choice == "2":
        item = input("Nhập hàng nào (1-Laptop, 2-Phone, 3-Tablet): ")
        while True:
            qty = int(input("Nhập số lượng cần thêm: "))
            if qty < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break
        if item == "1":
            laptop += qty
        elif item == "2":
            phone += qty
        elif item == "3":
            tablet += qty
        else:
            print("Lựa chọn không hợp lệ!")

    elif choice == "3":
        item = input("Xuất hàng nào (1-Laptop, 2-Phone, 3-Tablet): ")
        while True:
            qty = int(input("Nhập số lượng cần xuất: "))
            if qty < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break
        if item == "1":
            if qty > laptop:
                print("Không đủ hàng")
            else:
                laptop -= qty
        elif item == "2":
            if qty > phone:
                print("Không đủ hàng")
            else:
                phone -= qty
        elif item == "3":
            if qty > tablet:
                print("Không đủ hàng")
            else:
                tablet -= qty
        else:
            print("Lựa chọn không hợp lệ!")

    elif choice == "4":
        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
