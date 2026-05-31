cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("---SHOPEE CART MANAGEMENT SYSTEM---")
    print("1.Xem chi tiết giỏ hàng & tính tổng tiền")
    print("2.Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3.Cập nhật số lượng của một sản phẩm")
    print("4.Xoá sản phẩm khỏi giỏ hàng")
    print("5.Thoát chương trình")
    choise=input("mời bạn nhập chức năng(1-5): ")
    if not choise.isdigit():
        print("lựa chọn không hợp lệ!!!")
        continue
    choise=int(choise)
    if choise<1 or choise>5:
        print("lựa chọn không hợp lệ!!!")
        continue

    if choise==1:
        print("---CHI TIẾT GIẢ HÀNG---")
        total_quanlity=0
        total_money=0
        stt=1
        for item in cart_items:
            id_product=item[0]
            name_product=item[1]
            unit_price=item[2]
            quantity=item[3]

            total_amount=unit_price * quantity

            total_quanlity+=unit_price
            total_money+=total_amount

            print(f"{stt} | {id_product} | {name_product} | {unit_price} | {quantity} | {total_amount}")

        print(f"Tổng số lượng sản phẩm trong giỏ: {total_quanlity}")
        print(f"Tổng tiền thanh toán: {total_money}")
    if choise==2:
        new_id=input("mời nhập mã sản phẩm: ").strip()
        is_exist = 1
        for item in cart_items:
            if new_id ==item[0]:
                print("sản phẩm đã tồn tại")
                add_quantity = int(input("Mời nhập số lượng muốn cộng thêm: "))
                item[2]+=add_quantity
                is_exist = 0
                break
            if is_exist == 1:
                print("Sản phẩm chưa có. Tiến hành thêm mới!")
                new_name=input("mời nhập tên sản phẩm: ")
                new_quantity=int(input("mời nhập số lượng sản phẩm: "))
                while True:
                    if new_quantity<=0:
                        print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                        continue
                    else:
                        break
                new_unit_price =int(input("mời nhập đơn giá sản phẩm: "))
                while True:
                    if new_unit_price<=0:
                        print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                        continue
                    else:
                        break
                cart_items.append([new_id,new_name,new_quantity,new_unit_price])
                print("Thêm sản phẩm thành công")
    if choise==3:
        update_id=input("mời nhập mã sản phẩm: ").upper().strip()
        is_exist = 1
        for item in cart_items:
            if update_id==item[0]:
                new_update_name=int(input("mời nhập số lượng sản phẩm: "))
                item[2]=new_update_name
                is_exist=0
                break
        if is_exist == 1:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
    if choise==4:
        delete_id=input("mời nhập mã sản phẩm: ").upper().strip()
        is_exist=1
        for item in cart_items:
            if delete_id==item[0]:
                cart_items.remove(delete_id)
                is_exist=0
                break
        if is_exist == 1:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
    if choise==5:
        break
            

