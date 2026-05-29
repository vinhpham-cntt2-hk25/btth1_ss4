# Chức năng 1: Cho phép thu ngân nhập vào tổng số tiền ban đầu của hóa đơn
tong_tien_ban_dau = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# Chức năng 2: Tính toán số tiền được giảm giá dựa trên điều kiện của cửa hàng
if tong_tien_ban_dau >= 500000:
    # Giảm 10% nếu hóa đơn từ 500,000 VND trở lên
    so_tien_giam = int(tong_tien_ban_dau * 0.1)
else:
    # Không giảm giá (0%) nếu hóa đơn dưới 500,000 VND
    so_tien_giam = 0

# Chức năng 3: Tính toán số tiền thực tế khách phải trả
tong_tien_phai_tra = tong_tien_ban_dau - so_tien_giam

# --- HIỂN THỊ KẾT QUẢ ĐẦU RA THEO ĐÚNG GIAO DIỆN MẪU RIKKEI STORE ---
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {so_tien_giam} VND")
print(f"Tổng tiền khách phải trả: {tong_tien_phai_tra} VND")