for employee_number in range(3):
    print("Nhập đầy đủ thông tin nhân viên số ",employee_number + 1)
    name_id = input("Nhập mã nhân viên : ")
    name_employee = input("Nhập họ và tên nhân viên : ")
    name_department = input("Nhập phòng ban làm việc : ")

    if name_id == "" or name_employee == "" :
        print("[Cảnh báo] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue 
    print("Thông tin nhân viên số ", employee_number + 1, " đã được lưu thành công!")

    print("-- PHIẾU HỒ SƠ --")
    print("Mã nhân viên :", name_id)
    print("Họ và tên :", name_employee)
    print("Phòng ban :", name_department)

# input : name_id, name_employee, name_department
# output : Thông tin nhân viên số [employee_number] đã được lưu thành công!

# giải pháp : dùng for lặp 3 lần rồi dùng if kiểm tra xem có thông tin nào bị trống không 

# thuật toán luồng chương trình : khởi tạo vòng for chạy từ 0 đến 2 
# mỗi lần lặp yêu cầu nhập đầy đủ thông tin
# nếu thông tin trống yêu cầu nhập lại
# nếu thông tin đầy đủ thì in ra thông báo đã lưu thành công
