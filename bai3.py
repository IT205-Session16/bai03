# (1) Phân tích & Thiết kế giải pháp
# Input/Output cho từng hàm:
# display_patients(patient_list)
# Input: danh sách bệnh nhân (list of lists)
# Output: in ra màn hình, không return
# validate_gender(gender_input)
# Input: chuỗi giới tính (string)
# Output: True/False (boolean)
# add_patient(patient_list)
# Input: danh sách bệnh nhân (list of lists)
# Output: danh sách đã cập nhật (list)
# find_patient_index(patient_list, patient_id)
# Input: danh sách bệnh nhân, mã BN (string)
# Output: index (int) hoặc -1 nếu không tìm thấy
# update_diagnosis(patient_list)
# Input: danh sách bệnh nhân (list of lists)
# Output: danh sách đã cập nhật (list)
# search_by_disease(patient_list)
# Input: danh sách bệnh nhân (list of lists)
# Output: in ra kết quả tìm kiếm, không return
# Giải pháp:
# Chuỗi (String) được chuẩn hóa bằng .strip(), .upper(), .title(), .capitalize(), .lower().
# Danh sách (List) lưu từng bệnh nhân dưới dạng list con.
# Khi truyền patient_list vào hàm, thực chất là truyền tham chiếu (reference). Vì vậy, mọi thay đổi trong hàm sẽ ảnh hưởng trực tiếp đến danh sách gốc, trừ khi ta tạo bản sao.

# 
def validate_gender(gender_input: str) -> bool:
    """Kiểm tra tính hợp lệ của chuỗi giới tính nhập vào."""
    cleaned = gender_input.strip().lower()
    if cleaned == "nam" or cleaned == "nu":
        return True
    return False

def find_patient_index(patient_list: list, patient_id: str) -> int:
    """Tìm vị trí index của bệnh nhân trong mảng thông qua mã định danh."""
    cleaned_id = patient_id.strip().upper()
    for idx, patient in enumerate(patient_list):
        if patient[0] == cleaned_id:
            return idx
    return -1

def display_patients(patient_list: list):
    """Hiển thị toàn bộ danh sách bệnh nhân đang điều trị."""
    print("DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for i, patient in enumerate(patient_list, start=1):
        print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

def add_patient(patient_list: list):
    """Tiếp nhận và chuẩn hóa dữ liệu bệnh nhân mới vào danh sách."""
    print("TIẾP NHẬN BỆNH NHÂN MỚI")
    
    raw_id = input("Nhập mã bệnh nhân: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
    patient_id = raw_id.strip().upper()
    
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    raw_name = input("Nhập tên bệnh nhân: ")
    if not raw_name.strip():
        print("Tên bệnh nhân không được để trống!")
        return
    patient_name = raw_name.strip().title()

    while True:
        raw_gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(raw_gender):
            patient_gender = raw_gender.strip().lower().capitalize()
            break
        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    raw_diagnosis = input("Nhập chẩn đoán bệnh: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return
    patient_diagnosis = raw_diagnosis.strip().capitalize()

    new_patient = [patient_id, patient_name, patient_gender, patient_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list: list):
    """Cập nhật lại thông tin chẩn đoán bệnh theo mã bệnh nhân."""
    print("CẬP NHẬT CHẨN ĐOÁN BỆNH")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return

    idx = find_patient_index(patient_list, raw_id)
    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.strip().upper()}!")
        return

    patient = patient_list[idx]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    raw_diagnosis = input("Nhập chẩn đoán mới: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient[3] = raw_diagnosis.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list: list):
    """Tìm kiếm tương đối các bệnh nhân dựa trên từ khóa tên bệnh."""
    print("TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH")
    keyword = input("Nhập từ khóa tên bệnh: ")
    if not keyword.strip():
        print("Từ khóa tìm kiếm không được để trống!")
        return

    cleaned_keyword = keyword.strip().lower()
    count = 0
    has_results = False

    for patient in patient_list:
        if cleaned_keyword in patient[3].lower():
            if not has_results:
                print("Kết quả tìm kiếm:")
                has_results = True
            count += 1
            print(f"{count}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

    if not has_results:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("=============================================")

def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]

    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                display_patients(patients)
            case "2":
                add_patient(patients)
            case "3":
                update_diagnosis(patients)
            case "4":
                search_by_disease(patients)
            case "5":
                print("Thoát!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()