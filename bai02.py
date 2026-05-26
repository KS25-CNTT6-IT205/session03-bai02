
# Phân tích lỗi: Khi ngày công = 0, chương trình đúng là in cảnh báo,
# nhưng vẫn tiếp tục tính thưởng và gửi email 0 VND vì không chặn luồng.
# Cách sửa: dùng continue để bỏ qua phần tính thưởng khi ngày công = 0.

for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number} ...")
    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue  

    bonus_amount = working_days * 200000
    print(f"Đã gửi Email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng!")

print("=== Hoàn tất quá trình duyệt thưởng cho 3 nhân viên! ===")
