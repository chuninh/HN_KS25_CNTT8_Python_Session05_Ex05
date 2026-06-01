# Input: người dùng chọn chức năng từ menu:
#   1. Nhập dữ liệu và xem báo cáo
#   2. Hướng dẫn sử dụng
#   3. Thoát chương trình
# output : Chức năng 1 :Hiển thị:

#   Tổng số học viên từng chi nhánh
#   Chi nhánh có số học viên cao nhất
#   Danh sách lớp có sĩ số dưới 10 học viên
#   Nếu không có lớp nào dưới 10 học viên:
#       Không có lớp nào dưới 10 học viên

# Chức năng 2 : Hiển thị hướng dẫn sử dụng

# Chức năng 3 :Thoát chương trình

# giải pháp : Menu sử dụng: while True để chương trình luôn hiển thị menu cho đến khi người dùng chọn thoát


# Hệ thống quản lý thống kê học viên theo chi nhánh

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        branch_count = int(input("Nhập số lượng chi nhánh: "))
        max_students = 0
        max_branch = 0
        low_classes = []
        for branch in range(1, branch_count + 1):
            print(f"\n--- Chi nhánh {branch} ---")
            class_count = int(input("Nhập số lớp của chi nhánh: "))
            total_students = 0
            for classroom in range(1, class_count + 1):
                while True:
                    student_count = int(
                        input(f"Nhập số học viên lớp {classroom}: "))
                    if student_count < 0:
                        print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    else:
                        break

                total_students += student_count

                if student_count < 10:
                    low_classes.append(f"Chi nhánh {branch} - Lớp {classroom}")

            print(f"Tổng học viên chi nhánh {branch}: "f"{total_students}")

            if total_students > max_students:
                max_students = total_students
                max_branch = branch

        print("\n===== BÁO CÁO =====")

        print(f"Chi nhánh có nhiều học viên nhất: " f"Chi nhánh {max_branch} " f"({max_students} học viên)")

        if len(low_classes) == 0:
            print("Không có lớp nào dưới 10 học viên")
        else:
            print("Danh sách lớp dưới 10 học viên:")

            for classroom in low_classes:
                print(classroom)

    elif choice == "2":
        print("\n===== HƯỚNG DẪN =====")
        print("- Chọn chức năng 1 để nhập dữ liệu.")
        print("- Nhập số lượng chi nhánh.")
        print("- Nhập số lớp của từng chi nhánh.")
        print("- Nhập số học viên của từng lớp.")
        print("- Hệ thống sẽ thống kê tự động.")

    elif choice == "3":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 3.")