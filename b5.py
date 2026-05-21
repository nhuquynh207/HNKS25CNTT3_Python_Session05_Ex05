# (1) Phân tích và thiết kế giải pháp
# Phân tích Input/Output
# Input

# Người dùng nhập:

# Lựa chọn menu → int
# Số lượng chi nhánh → int
# Số lớp học của từng chi nhánh → int
# Số học viên của từng lớp → int
# Output

# Hệ thống hiển thị:

# Tổng số học viên của từng chi nhánh
# Chi nhánh có số học viên cao nhất
# Danh sách lớp có dưới 10 học viên
# Hoặc thông báo không có lớp nào dưới 10 học viên
# Hướng dẫn sử dụng
# Thông báo thoát chương trình

# Đề xuất giải pháp:

# Vòng lặp while để hiển thị menu liên tục
# Vòng lặp for để duyệt chi nhánh và lớp học
# Điều kiện if...elif...else để:
# xử lý menu
# kiểm tra dữ liệu hợp lệ
# thống kê sĩ số lớp


while True:
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    choice = int(input("Nhập lựa chọn của bạn: "))
    if choice == 1:
        branch_count = int(input("Nhập số lượng chi nhánh: "))
        max_students = 0
        best_branch = 0
        for branch in range(1, branch_count + 1):
            print(f"\n--- Chi nhánh {branch} ---")
            class_count = int(
                input("Nhập số lớp học của chi nhánh: ")
            )
            total_students = 0
            low_class_found = False
            for classroom in range(1, class_count + 1):
                while True:
                    student_count = int(
                        input(
                            f"Nhập số học viên lớp {classroom}: "
                        )
                    )
                    if student_count < 0:
                        print(
                            "Số học viên không hợp lệ. "
                            "Vui lòng nhập lại."
                        )
                    else:
                        break
                total_students += student_count
                if student_count < 10:
                    print(
                        f"Lớp {classroom} có sĩ số dưới 10 học viên"
                    )
                    low_class_found = True
            print(
                f"Tổng số học viên của chi nhánh "
                f"{branch}: {total_students}"
            )
            if not low_class_found:

                print(
                    "Không có lớp nào dưới 10 học viên"
                )
            if total_students > max_students:

                max_students = total_students
                best_branch = branch
        print(
            f"\nChi nhánh có tổng số học viên cao nhất: "
            f"Chi nhánh {best_branch}"
        )
    elif choice == 2:

        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("- Nhập số lượng chi nhánh")
        print("- Nhập số lớp học của từng chi nhánh")
        print("- Nhập số học viên của từng lớp")
        print("- Hệ thống sẽ thống kê tự động")
    elif choice == 3:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")