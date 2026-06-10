student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    """Tính điểm trung bình của sinh viên."""
    return (student["math"] +
            student["physics"] +
            student["chemistry"]) / 3


def get_rank(average):
    """Xếp loại học lực."""
    if average >= 8:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def find_student(records, student_id):
    """Tìm sinh viên theo mã."""
    for student in records:
        if student["student_id"] == student_id:
            return student

    return None


def display_grades(records):
    """Hiển thị bảng điểm và học lực."""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for i in range(len(records)):
        student = records[i]

        average = calculate_average(student)
        rank = get_rank(average)

        print(
            f"{i + 1}. [{student['student_id']}] {student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {average:.2f} - {rank}"
        )

    print("---------------------------")


def update_student_score(records):
    """Cập nhật điểm sinh viên."""

    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()

    student = find_student(records, student_id)

    if student is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    while True:
        subject = input(
            "Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "
        )

        if subject in ["1", "2", "3"]:
            break

        print("Lựa chọn môn học không hợp lệ!")

    while True:
        try:
            score = float(input("Nhập điểm mới: "))

            if 0 <= score <= 10:
                break

            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

    if subject == "1":
        student["math"] = score
        subject_name = "Toán"