# Dữ liệu mẫu (Đã sửa lỗi chính tả key "refunded_points")
student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    },  
]

# Hàm phụ trợ: Tìm kiếm học viên (Đã sửa vị trí return None và thụt lề)
def find_student(records, student_id):
    clean_id = student_id.strip().upper()
    for student in records:
        if student["student_id"] == clean_id:
            return student
    return None # Phải nằm ngoài vòng lặp for

# Chức năng 1: Hiển thị điểm số (Đã sửa đưa ra làm hàm độc lập)
def display_statements(records):
    if not records:
        print("\nHệ thống chưa có dữ liệu học viên.")
        return 
        
    print("\n--- SAO KÊ ĐIỂM SỐ -----")
    for idx, student in enumerate(records, 1):
        points = student["current_points"]
        if points < 500:
            status = "Cần tích lũy thêm "
        elif 500 <= points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
            
        print(f"{idx}. Mã: {student['student_id']} | "
              f"Tên: {student['name']:<15} | "
              f"Hiện có: {student['current_points']:<4} | "
              f"Đã tiêu: {student['spent_points']:<4} | "
              f"Hoàn trả: {student['refunded_points']:<4} | "
              f"Hệ số: x{student['multiplier']:.1f} | "
              f"Trạng thái: {status}")
    print("----------------------")

# Chức năng 2: Đổi điểm lấy phần thưởng
def redeem_rewards(records):
    input_id = input("\nNhập mã học viên đổi quà: ")
    student = find_student(records, input_id)
    
    if student is None:
        print(">> Lỗi: Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            points_to_spend = int(input("Nhập số điểm cần tiêu: "))
            # Bẫy 5: Lỗi nhập liệu âm hoặc bằng 0
            if points_to_spend <= 0:
                print(">> Lỗi: Số điểm tiêu phải là số nguyên dương!")
                continue
            # Bẫy 2: Tiêu điểm quá trán
            if points_to_spend > student["current_points"]:
                print(">> Lỗi: Số dư điểm không đủ để thực hiện giao dịch!")
                continue
            break # Hợp lệ thì thoát vòng lặp nhập liệu
        except ValueError:
            print(">> Lỗi: Vui lòng nhập vào một số nguyên dương!")

    # Cập nhật số liệu
    student["current_points"] -= points_to_spend
    student["spent_points"] += points_to_spend
    print(f">> Giao dịch thành công! '{student['name']}' đã tiêu {points_to_spend} điểm. "
          f"Số dư còn lại: {student['current_points']} điểm.")

# Chức năng 3: Phúc khảo bài thi (Hoàn điểm)
def appeal_score(records):
    input_id = input("\nNhập mã học viên cần phúc khảo: ")
    student = find_student(records, input_id)
    
    if student is None:
        print(">> Lỗi: Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            points_to_refund = int(input("Nhập số điểm hoàn lại: "))
            # Bẫy 5: Lỗi nhập liệu âm hoặc bằng 0
            if points_to_refund <= 0:
                print(">> Lỗi: Số điểm hoàn lại phải là số nguyên dương!")
                continue
            # Bẫy 3: Hoàn điểm ảo
            if points_to_refund > student["spent_points"]:
                print(">> Lỗi: Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
                continue
            break
        except ValueError:
            print(">> Lỗi: Vui lòng nhập vào một số nguyên dương!")

    # Cập nhật số liệu
    student["spent_points"] -= points_to_refund
    student["current_points"] += points_to_refund
    student["refunded_points"] += points_to_refund
    print(f">> Hoàn điểm thành công! '{student['name']}' được cộng lại {points_to_refund} điểm.")

# Chức năng 4: Kích hoạt hệ số nhân điểm
def activate_multiplier(records):
    input_id = input("\nNhập mã học viên nhận hệ số: ")
    student = find_student(records, input_id)
    
    if student is None:
        print(">> Lỗi: Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            new_multiplier = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))
           
            if new_multiplier < 1.0 or new_multiplier > 3.0:
                print(">> Lỗi: Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0!")
                continue
            break
        except ValueError:
            print(">> Lỗi: Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0!")

    # Cập nhật số liệu
    student["multiplier"] = new_multiplier
    print(f">> Đã kích hoạt hệ số x{new_multiplier:.1f} cho học viên '{student['name']}'.")

# Chức năng 5: Chấm bài (thêm điểm)
def grade_assignment(records):
    input_id = input("\nNhập mã học viên vừa nộp bài: ")
    student = find_student(records, input_id)
    
    if student is None:
        print(">> Lỗi: Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            raw_score = float(input("Nhập số điểm gốc đạt được: "))
            # Bẫy 5: Lỗi nhập liệu âm hoặc bằng 0
            if raw_score <= 0:
                print(">> Lỗi: Điểm gốc phải là số dương lớn hơn 0!")
                continue
            break
        except ValueError:
            print(">> Lỗi: Vui lòng nhập vào một số điểm hợp lệ!")

    # Tính toán điểm thực nhận qua hệ số nhân
    earned_points = int(raw_score * student["multiplier"]) 
    student["current_points"] += earned_points
    
    print(f">> Hệ số hiện tại của '{student['name']}' là x{student['multiplier']:.1f}. Điểm thực nhận: {earned_points}.")
    print(f">> Đã cộng {earned_points} điểm vào tài khoản!")


def main():
    while True:
        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_statements(student_records)
        elif choice == "2":
            redeem_rewards(student_records)
        elif choice == "3":
            appeal_score(student_records)
        elif choice == "4":
            activate_multiplier(student_records)
        elif choice == "5":
            grade_assignment(student_records)
        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống! Hẹn gặp lại.")
            break
        else:
            print(">> Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 6!")

if __name__ == "__main__":
    main()