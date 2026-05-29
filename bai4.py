'''
Khởi tạo product_list chứa 3 sản phẩm ban đầu như đề bài.

Vòng lặp VÔ HẠN:
    Hiển thị giao diện MENU (1-5)
    Nhập choice từ bàn phím
    
    Xác định chức năng bằng match choice:
        case "1":
            Nếu product_list rỗng: In "Danh sách sản phẩm hiện đang trống."
            Ngược lại: Duyệt qua từng sản phẩm trong danh sách:
                Nếu quantity == 0: status = "Hết hàng"
                Kế tiếp nếu quantity <= 5: status = "Sắp hết hàng"
                Ngược lại: status = "Còn hàng"
                In thông tin sản phẩm theo định dạng yêu cầu kèm status.
                
        case "2":
            Nhập ma_sp, chuan_hoa(ma_sp)
            Tìm sản phẩm trong danh sách:
            Nếu KHÔNG TÌM THẤY -> In "Không tìm thấy sản phẩm cần bán"
            Nếu TÌM THẤY:
                Nhập so_luong_mua
                Nếu so_luong_mua không phải số hoặc <= 0 -> In "Số lượng mua không hợp lệ"
                Nếu so_luong_mua > tồn_kho -> In "Số lượng trong kho không đủ để bán"
                Ngược lại hợp lệ:
                    tồn_kho = tồn_kho - so_luong_mua
                    đã_bán = đã_bán + so_luong_mua
                    thanh_toan = so_luong_mua * giá_bán
                    In hóa đơn thanh toán
                    
        case "3":
            Nhập ma_sp, chuan_hoa(ma_sp)
            Tìm sản phẩm trong danh sách:
            Nếu KHÔNG TÌM THẤY -> In "Không tìm thấy sản phẩm cần nhập kho"
            Nếu TÌM THẤY:
                Nhập so_luong_nhap
                Nếu so_luong_nhap không phải số hoặc <= 0 -> In "Số lượng nhập kho không hợp lệ"
                Ngược lại hợp lệ:
                    tồn_kho = tồn_kho + so_luong_nhap
                    In thông báo thành công
                    
        case "4":
            Khởi tạo tong_doanh_thu = 0, max_sold = -1, sp_ban_chay = ""
            Kiểm tra xem có sản phẩm nào có đã_bán > 0 không (để bắt bẫy chưa có doanh thu)
            Nếu tổng tất cả số lượng đã bán == 0 -> In "Chưa có doanh thu phát sinh."
            Ngược lại:
                Duyệt qua danh sách sản phẩm:
                    doanh_thu_sp = giá_bán * đã_bán
                    tong_doanh_thu += doanh_thu_sp
                    In chi tiết doanh thu sản phẩm đó
                    Nếu đã_bán > max_sold:
                        max_sold = đã_bán
                        sp_ban_chay = tên_sản_phẩm
                In tổng doanh thu và sp_ban_chay
                
        case "5":
            In "Thoát chương trình." và break vòng lặp
            
        case _:
            In ""Lựa chọn không hợp lệ", vui lòng nhập lại!"
'''# Danh sách sản phẩm khởi tạo ban đầu theo yêu cầu nghiệp vụ
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, prod in enumerate(product_list, start=1):
                    qty = prod["quantity"]
                    if qty == 0:
                        status = "Hết hàng"
                    elif qty <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    
                    print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                          f"Giá: {prod['price']} | Tồn kho: {qty} | Đã bán: {prod['sold']} | Trạng thái: {status}")
                          
        case "2":
            search_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            
            target_product = None
            for prod in product_list:
                if prod["product_id"] == search_id:
                    target_product = prod
                    break
            
            if target_product is None:
                print("Không tìm thấy sản phẩm cần bán")
            else:
                quantity_input = input("Nhập số lượng khách mua: ").strip()
                
                if not quantity_input.isdigit() or int(quantity_input) <= 0:
                    print("Số lượng mua không hợp lệ")
                else:
                    buy_quantity = int(quantity_input)
                    
                    if buy_quantity > target_product["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                    else:
                        target_product["quantity"] -= buy_quantity
                        target_product["sold"] += buy_quantity
                        total_pay = buy_quantity * target_product["price"]
                        print(f"Bán hàng thành công! Khách hàng cần thanh toán: {total_pay} VND")
                        
        case "3":
            search_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            
            target_product = None
            for prod in product_list:
                if prod["product_id"] == search_id:
                    target_product = prod
                    break
            
            if target_product is None:
                print("Không tìm thấy sản phẩm cần Nhập kho")
            else:
                quantity_input = input("Nhập số lượng nhập thêm: ").strip()
                
                if not quantity_input.isdigit() or int(quantity_input) <= 0:
                    print("Số lượng Nhập kho không hợp lệ")
                else:
                    import_quantity = int(quantity_input)
                    target_product["quantity"] += import_quantity
                    print(f"Nhập kho thành công! Sản phẩm '{target_product['product_name']}' hiện có tồn kho: {target_product['quantity']}")
                    
        case "4":
            total_items_sold = sum(prod["sold"] for prod in product_list)
            
            if total_items_sold == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                total_revenue = 0
                best_seller_name = ""
                max_sold_qty = -1
                
                for index, prod in enumerate(product_list, start=1):
                    prod_revenue = prod["price"] * prod["sold"]
                    total_revenue += prod_revenue
                    
                    print(f"{index}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {prod_revenue}")
                    
                    if prod["sold"] > max_sold_qty:
                        max_sold_qty = prod["sold"]
                        best_seller_name = prod["product_name"]
                
                print("-" * 40)
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller_name}")
                
        case "5":
            print("Thoát chương trình.")
            break
            
        case _:
            print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')