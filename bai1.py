""" 
    PHÂN TÍCH LỖI
    DÒNG LỆNH raw_diagnosis.strip() và raw_diagnosis.title()
    KHÔNG THỂ  THAY ĐỔI GIÁ TRỊ CỦA RAW_DIAGNOSIS 
    TẠI VÌ CHUỖI LÀ BẤT BIẾN NÊN KHÔNG THAY ĐỔI ĐƯỢC !
    + ĐỂ HÀM XỬ LÝ CHUỖI Ở  TRÊN THÌ TA CẦN PHẢI GẮN LẠI CHUỖI LẠI BẰNG CÁC  PHƯƠNG THỨC ĐÓ
    + PHƯƠNG  THỨC EXTEND() CỦA LIST TẠO MỞ RỘNG DANH SÁCH VỚI CHUỖI ĐÃ CHO
    => TA SẼ THAY EXTEND() BẰNG APPPEND()
    SỬA CODE 

"""
# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)