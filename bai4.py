# input : số lượng nhân sự
# output ra được thông báo thành công nếu số lượng nhân sự dương và thoát chương trình

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
while True:
    new_employees = int(input("vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if(new_employees <= 0):
        print("[LỖI] số lượng không hợp lệ! vui lòng nhập 1 con số lớn hơn 0.")
    else:
        print(f"[THÀNH CÔNG] đã ghi nhận yêu cầu cấp phát tài sản cho {new_employees} nhân sự mới!")
        break
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")