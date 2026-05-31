# (1) Phân tích và thiết kế giải pháp

# Phân tích Input/Output:
# - Chức năng 1: Input: không | Output: danh sách sản phẩm kèm trạng thái tồn kho
# - Chức năng 2: Input: mã SP, số lượng mua | Output: thông báo và tổng tiền sau giảm giá
# - Chức năng 3: Input: mã SP, số lượng đổi trả | Output: thông báo và số tiền hoàn lại
# - Chức năng 4: Input: mã SP, % giảm giá | Output: thông báo cập nhật thành công
# - Chức năng 5: Input: mã SP, số lượng nhập | Output: thông báo nhập kho thành công
# - Chức năng 6: Input: không | Output: thoát chương trình

# Đề xuất giải pháp:
# - Dùng vòng lặp while True để hiển thị menu liên tục
# - Dùng input().strip().upper() để chuẩn hóa mã sản phẩm
# - Dùng .isdigit() để kiểm tra số lượng nhập vào
# - Dùng vòng lặp for để tìm kiếm và xử lý sản phẩm
# - Giới hạn giảm giá tối đa 70% theo yêu cầu nghiệp vụ

# Thiết kế thuật toán (Pseudocode):
"""
BẮT ĐẦU
    Khởi tạo product_list với 3 sản phẩm mẫu
    
    LẶP:
        HIỂN THỊ menu
        Nhập lựa_chọn
        
        NẾU lựa_chọn == "1":
            NẾU product_list rỗng:
                In "Danh sách sản phẩm hiện đang trống"
            NGƯỢC LẠI:
                In "Danh sách sản phẩm hiện tại:"
                Duyệt từng sản phẩm:
                    Xác định trạng thái dựa trên quantity
                    In thông tin sản phẩm
                    
        NẾU lựa_chọn == "2":
            Nhập mã SP -> strip() -> upper()
            Tìm sản phẩm theo mã
            NẾU không tìm thấy:
                In "Không tìm thấy sản phẩm cần bán"
            ELSE:
                Nhập số lượng mua -> kiểm tra số nguyên dương
                NẾU số lượng mua <= 0: In "Số lượng mua không hợp lệ"
                ELSE NẾU số lượng mua > quantity:
                    In "Số lượng trong kho không đủ để bán"
                ELSE:
                    Tính giá_sau_giảm = price * (100 - discount) / 100
                    Tính tổng_tiền = giá_sau_giảm * số_lượng_mua
                    Trừ quantity, cộng sold
                    In "Khách cần thanh toán: {tổng_tiền}"
                    
        NẾU lựa_chọn == "3":
            Nhập mã SP -> strip() -> upper()
            Tìm sản phẩm theo mã
            NẾU không tìm thấy:
                In "Không tìm thấy sản phẩm cần đổi trả"
            ELSE:
                Nhập số lượng đổi trả -> kiểm tra số nguyên dương
                NẾU số_lượng_đổi_trả <= 0:
                    In "Số lượng đổi trả không hợp lệ"
                ELSE NẾU số_lượng_đổi_trả > sold:
                    In "Số lượng đổi/trả không được vượt quá số lượng đã bán"
                ELSE:
                    Tính giá_sau_giảm = price * (100 - discount) / 100
                    Tính tiền_hoàn = giá_sau_giảm * số_lượng_đổi_trả
                    Trừ sold, cộng quantity, cộng returned
                    In "Số tiền hoàn lại: {tiền_hoàn}"
                    
        NẾU lựa_chọn == "4":
            Nhập mã SP -> strip() -> upper()
            Tìm sản phẩm theo mã
            NẾU không tìm thấy:
                In "Không tìm thấy sản phẩm cần áp dụng giảm giá"
            ELSE:
                Nhập phần trăm giảm giá
                NẾU không phải số hoặc < 0 hoặc > 70:
                    In "Phần trăm giảm giá không hợp lệ"
                ELSE:
                    Cập nhật discount cho sản phẩm
                    In "Cập nhật giảm giá thành công"
                    
        NẾU lựa_chọn == "5":
            Nhập mã SP -> strip() -> upper()
            Tìm sản phẩm theo mã
            NẾU không tìm thấy:
                In "Không tìm thấy sản phẩm cần nhập kho"
            ELSE:
                Nhập số lượng nhập -> kiểm tra số nguyên dương
                NẾU số_lượng_nhập <= 0:
                    In "Số lượng nhập kho không hợp lệ"
                ELSE:
                    Cộng quantity
                    In "Nhập kho thành công"
                    
        NẾU lựa_chọn == "6":
            In "Thoát chương trình"
            THOÁT
            
        NẾU lựa_chọn không phải 1-6:
            In "Lựa chọn không hợp lệ"
KẾT THÚC
"""

# (2) Triển khai code

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                sp = product_list[i]
                trang_thai = ""
                if sp["quantity"] == 0:
                    trang_thai = "Hết hàng"
                elif sp["quantity"] <= 5:
                    trang_thai = "Sắp hết hàng"
                else:
                    trang_thai = "Còn hàng"
                print(f"{i+1}. Mã SP: {sp['product_id']} | Tên: {sp['product_name']} | Giá: {sp['price']} | Tồn kho: {sp['quantity']} | Đã bán: {sp['sold']} | Đổi trả: {sp['returned']} | Giảm giá: {sp['discount']}% | Trạng thái: {trang_thai}")
    
    elif choice == "2":
        print("\n--- BÁN SẢN PHẨM CHO KHÁCH ---")
        ma_sp = input("Nhập mã sản phẩm khách muốn mua: ")
        ma_sp = ma_sp.strip().upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == ma_sp:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy sản phẩm cần bán")
            continue
        
        so_luong_str = input("Nhập số lượng khách mua: ")
        if not so_luong_str.isdigit():
            print("Số lượng mua không hợp lệ")
            continue
        
        so_luong_mua = int(so_luong_str)
        if so_luong_mua <= 0:
            print("Số lượng mua không hợp lệ")
        elif so_luong_mua > product_list[vi_tri]["quantity"]:
            print("Số lượng trong kho không đủ để bán")
        else:
            sp = product_list[vi_tri]
            gia_sau_giam = sp["price"] * (100 - sp["discount"]) / 100
            tong_tien = gia_sau_giam * so_luong_mua
            sp["quantity"] -= so_luong_mua
            sp["sold"] += so_luong_mua
            print(f"Khách cần thanh toán: {int(tong_tien)}")
    
    elif choice == "3":
        print("\n--- XỬ LÝ ĐỔI TRẢ SẢN PHẨM ---")
        ma_sp = input("Nhập mã sản phẩm khách muốn đổi/trả: ")
        ma_sp = ma_sp.strip().upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == ma_sp:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy sản phẩm cần đổi trả")
            continue
        
        so_luong_str = input("Nhập số lượng đổi/trả: ")
        if not so_luong_str.isdigit():
            print("Số lượng đổi trả không hợp lệ")
            continue
        
        so_luong_doi_tra = int(so_luong_str)
        if so_luong_doi_tra <= 0:
            print("Số lượng đổi trả không hợp lệ")
        elif so_luong_doi_tra > product_list[vi_tri]["sold"]:
            print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
        else:
            sp = product_list[vi_tri]
            gia_sau_giam = sp["price"] * (100 - sp["discount"]) / 100
            tien_hoan = gia_sau_giam * so_luong_doi_tra
            sp["sold"] -= so_luong_doi_tra
            sp["quantity"] += so_luong_doi_tra
            sp["returned"] += so_luong_doi_tra
            print(f"Số tiền hoàn lại: {int(tien_hoan)}")
    
    elif choice == "4":
        print("\n--- ÁP DỤNG GIẢM GIÁ CHO SẢN PHẨM ---")
        ma_sp = input("Nhập mã sản phẩm cần áp dụng giảm giá: ")
        ma_sp = ma_sp.strip().upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == ma_sp:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy sản phẩm cần áp dụng giảm giá")
            continue
        
        phan_tram_str = input("Nhập phần trăm giảm giá: ")
        if not phan_tram_str.isdigit():
            print("Phần trăm giảm giá không hợp lệ")
            continue
        
        phan_tram = int(phan_tram_str)
        if phan_tram < 0 or phan_tram > 70:
            print("Phần trăm giảm giá không hợp lệ")
        else:
            product_list[vi_tri]["discount"] = phan_tram
            print("Cập nhật giảm giá thành công")
    
    elif choice == "5":
        print("\n--- NHẬP THÊM HÀNG VÀO KHO ---")
        ma_sp = input("Nhập mã sản phẩm cần nhập thêm: ")
        ma_sp = ma_sp.strip().upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == ma_sp:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue
        
        so_luong_str = input("Nhập số lượng nhập thêm: ")
        if not so_luong_str.isdigit():
            print("Số lượng nhập kho không hợp lệ")
            continue
        
        so_luong_nhap = int(so_luong_str)
        if so_luong_nhap <= 0:
            print("Số lượng nhập kho không hợp lệ")
        else:
            product_list[vi_tri]["quantity"] += so_luong_nhap
            print("Nhập kho thành công")
    
    elif choice == "6":
        print("Thoát chương trình")
        break
    
    else:
        print("Lựa chọn không hợp lệ")