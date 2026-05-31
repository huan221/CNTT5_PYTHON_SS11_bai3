product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]


def find_product_by_id(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


def is_valid_positive_number(value):
    try:
        value = int(value)
        return value > 0
    except:
        return False

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    try:
        choice = int(input("Chọn chức năng: "))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

   
    if choice == 1:
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i, p in enumerate(product_list, start=1):
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")

 
    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        if find_product_by_id(product_id):
            print("Mã sản phẩm bị trùng")
            continue

        product_name = input("Nhập tên sản phẩm: ")

        price_input = input("Nhập giá sản phẩm: ")
        if not is_valid_positive_number(price_input):
            print("Giá không hợp lệ")
            continue

        quantity_input = input("Nhập số lượng sản phẩm: ")
        if not is_valid_positive_number(quantity_input):
            print("Số lượng không hợp lệ")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": int(price_input),
            "quantity": int(quantity_input)
        }

        product_list.append(new_product)
        print("Thêm sản phẩm thành công")

    elif choice == 3:
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        product = find_product_by_id(product_id)

        if not product:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            continue

        new_name = input("Nhập tên mới: ")

        price_input = input("Nhập giá mới: ")
        if not is_valid_positive_number(price_input):
            print("Giá không hợp lệ")
            continue

        quantity_input = input("Nhập số lượng mới: ")
        if not is_valid_positive_number(quantity_input):
            print("Số lượng không hợp lệ")
            continue

        product["product_name"] = new_name
        product["price"] = int(price_input)
        product["quantity"] = int(quantity_input)

        print("Cập nhật thành công")

 
    elif choice == 4:
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        product = find_product_by_id(product_id)

        if not product:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.remove(product)
            print("Xóa sản phẩm thành công")

    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")