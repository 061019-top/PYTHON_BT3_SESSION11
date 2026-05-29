product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice not in ['1', '2', '3', '4', '5']:
        print("=> Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == '1':
        if len(product_list) == 0:
            print("=> Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, 1):
                p_id = product["product_id"]
                p_name = product["product_name"]
                p_price = product["price"]
                p_qty = product["quantity"]
                print(f"{index}. Mã SP: {p_id} | Tên: {p_name} | Giá: {p_price} | Số lượng: {p_qty}")

    elif choice == '2':
        print("\n--- THÊM SẢN PHẨM MỚI ---")
        new_id = input("Nhập mã sản phẩm: ").strip().upper()
        
        is_duplicate = False
        for product in product_list:
            if product["product_id"] == new_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("=> LỖI: Mã sản phẩm bị trùng. Hủy thao tác thêm mới!")
        else:
            new_name = input("Nhập tên sản phẩm: ").strip()
            
            while True:
                price_input = input("Nhập giá sản phẩm: ").strip()
                if price_input.isdigit() and int(price_input) > 0:
                    new_price = int(price_input)
                    break
                else:
                    print("=> LỖI: Giá sản phẩm không hợp lệ (Phải là số nguyên dương).")
                    
            while True:
                qty_input = input("Nhập số lượng sản phẩm: ").strip()
                if qty_input.isdigit() and int(qty_input) > 0:
                    new_qty = int(qty_input)
                    break
                else:
                    print("=> LỖI: Số lượng không hợp lệ (Phải là số nguyên dương).")
            
            new_product = {
                "product_id": new_id,
                "product_name": new_name,
                "price": new_price,
                "quantity": new_qty
            }
            product_list.append(new_product)
            print("=> Thêm sản phẩm thành công!")

    elif choice == '3':
        print("\n--- CẬP NHẬT SẢN PHẨM ---")
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
        is_found = False
        for product in product_list:
            if product["product_id"] == update_id:
                is_found = True
                
                print(f"Đang cập nhật cho sản phẩm: {product['product_name']}")
                new_name = input("Nhập tên sản phẩm mới: ").strip()
                
                while True:
                    price_input = input("Nhập giá sản phẩm mới: ").strip()
                    if price_input.isdigit() and int(price_input) > 0:
                        new_price = int(price_input)
                        break
                    print("=> LỖI: Giá không hợp lệ.")
                        
                while True:
                    qty_input = input("Nhập số lượng tồn kho mới: ").strip()
                    if qty_input.isdigit() and int(qty_input) > 0:
                        new_qty = int(qty_input)
                        break
                    print("=> LỖI: Số lượng không hợp lệ.")
                
                product["product_name"] = new_name
                product["price"] = new_price
                product["quantity"] = new_qty
                
                print("=> Cập nhật sản phẩm thành công!")
                break
                
        if not is_found:
            print("=> Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == '4':
        print("\n--- XÓA SẢN PHẨM ---")
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
        is_found = False
        for index in range(len(product_list)):
            if product_list[index]["product_id"] == delete_id:
                is_found = True
                del product_list[index]
                print(f"=> Đã xóa thành công sản phẩm có mã {delete_id}!")
                break
                
        if not is_found:
            print("=> Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == '5':
        print("=> Thoát chương trình. Hẹn gặp lại!")
        break