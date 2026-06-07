''' thiết kế giải pháp:
  Input/Output cho từng hàm:
    - display_students(student_list): nhận list học viên, in ra màn hình, không return.
    - add_student(student_list): nhận list, yêu cầu nhập thông tin, thêm học viên mới vào list, không return.
    - validate_score(score_input): nhận chuỗi nhập vào, kiểm tra hợp lệ (0-10, là số), trả về float nếu hợp lệ, None nếu sai.
    - find_student_by_id(student_list, student_id): nhận list và mã HV, trả về index hoặc None.
    - update_score(student_list): nhận list, tìm HV theo mã, cập nhật điểm mới, không return.
    - get_rank(average_score): nhận điểm trung bình, trả về chuỗi xếp loại.
    - evaluate_students(student_list): nhận list, in ra ĐTB và xếp loại, không return.
    - main loop: hiển thị menu, nhận lựa chọn, gọi hàm tương ứng.
'''

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

# Show list học viên
def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
    else:
        for idx, st in enumerate(student_list, start=1):
            print(f"{idx}. Mã: {st['student_id']} | Tên: {st['name']} | Toán: {st['math_score']} | Anh: {st['english_score']}")

# Validate
def validate_score(score_input):
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10.")
            return None
    except ValueError:
        print("Điểm không hợp lệ, phải là số từ 0 đến 10.")
        return None
# Tìm học viên
def find_student_by_id(student_list, student_id):
    for idx, st in enumerate(student_list):
        if st["student_id"] == student_id:
            return idx
    return None

# Thêm học viên
def add_student(student_list):
    student_id = input("Nhập Mã Học Viên: ").strip().upper()
    if find_student_by_id(student_list, student_id) is not None:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return
    name = input("Nhập Tên Học Viên: ").strip().title()
    if not name:
        print("Tên học viên không được để trống!")
        return
    math_score = None
    while math_score is None:
        math_score = validate_score(input("Nhập Điểm Toán: "))
    english_score = None
    while english_score is None:
        english_score = validate_score(input("Nhập Điểm Anh: "))
    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")

def update_score(student_list):
    # Cập nhật điểm
    student_id = input("Nhập Mã Học Viên cần cập nhật: ").strip().upper()
    idx = find_student_by_id(student_list, student_id)
    if idx is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return
    math_score = None
    while math_score is None:
        math_score = validate_score(input("Nhập Điểm Toán mới: "))
    english_score = None
    while english_score is None:
        english_score = validate_score(input("Nhập Điểm Anh mới: "))
    student_list[idx]["math_score"] = math_score
    student_list[idx]["english_score"] = english_score
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(student_list):
    # Đánh giá học lực toàn bộ học viên
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
    else:
        for st in student_list:
            avg = (st["math_score"] + st["english_score"]) / 2
            rank = get_rank(avg)
            print(f"Mã: {st['student_id']} | Tên: {st['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank}")

def display_menu():
    # Hiển thị menu chính
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

while True:
    display_menu()
    choice = input("Nhập lựa chọn (1-5): ")
    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
