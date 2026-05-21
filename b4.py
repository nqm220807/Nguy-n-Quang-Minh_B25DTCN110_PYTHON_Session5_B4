#Dùng vòng lặp for để duyệt từng chi nhánh
#Dùng thêm vòng lặp for cho 2 lớp học
#Dùng while để nhập lại nếu dữ liệu âm
#Dùng if / elif / else để đánh giá trạng thái lớp

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")

    for classroom in range(1, 3):

        while True:
            students = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))

            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break

        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if students >= 20:
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")

        else:
            print( f"Chi nhánh {branch} - Lớp {classroom}: " "Lớp cần được nhắc nhở theo dõi")