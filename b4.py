# Mỗi lớp được đánh giá theo quy tắc:

# Nếu có từ 20 học viên đi học trở lên → lớp học ổn định
# Nếu có dưới 20 học viên đi học → lớp cần được nhắc nhở theo dõi
# Nếu có 0 học viên đi học → lớp vắng toàn bộ, bỏ qua đánh giá trạng thái

# Người dùng nhập dữ liệu điểm danh theo từng chi nhánh.

# Mỗi chi nhánh có 2 lớp học.

# Với mỗi lớp, hệ thống cần:

# Nhập số học viên đi học
# Kiểm tra dữ liệu hợp lệ
# In trạng thái lớp học ngay sau khi nhập


# input Nhập vào NHẬP SỐ HỌC VIÊN , số chi nhánh 
# OUTPUT IN TRẠNG THÁI THÔNG BÁO SAU KHI NHẬP 
# sử dụng vong lặp lồng nhau và if điều kiện để chặn dữ liệu đầu vào nếu sai 
# luồng hoạt động : 
# Nhận vào giá trị số lớp -> check đkien lop đó có thoa man không , nếu không bắt nhập lại -> khi nhập đúng dùng if else thiết lập đkien nếu sv = 0 -> continue  , đúng sẽ in thông báo theo 2 th < 20 và > 20 

# code :

branch_count = int(input("Nhập số chi nhánh :"))

for branch in range(1,branch_count + 1):
    print(f"Chi nhánh {branch}:")
    for room in range(1,3):
        students = int(input(f"Nhập số lượng học viên của lớp {room}: "))
        while students < 0:
            print("Số học viên không hợp lệ vui lòng nhập lại !")
            students = int(input(f"Nhập số lượng học viên của lớp {room}: "))
        if students == 0:
            print("Lớp vắng toàn bộ . Bỏ qua kiểm tra trạng thái.")
            continue
        elif students < 20:
            Notification = "Lớp cần được nhắc nhở theo dõi"
        else: 
            Notification = " Lớp học ổn định"
        print(f"Chi nhánh {branch} - lớp {room} : {Notification}")
    
