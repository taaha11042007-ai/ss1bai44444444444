age = int(input("Nhập tuổi bệnh nhân: "))
sbp = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập đường huyết (mg/dL): "))

if age <= 0 or sbp <= 0 or blood_sugar <= 0:
    print("\nDữ liệu nhập vào không hợp lệ")
else:
    if age < 75 and (90 <= sbp <= 140) and blood_sugar < 150:
        print("\nKẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("\nKẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
        print("Lý do vi phạm chỉ số an toàn:")
        if age >= 75:
            print(f"- Tuổi hiện tại ({age}) lớn hơn hoặc bằng giới hạn cho phép (< 75).")
        if sbp < 90 or sbp > 140:
            print(f"- Huyết áp tâm thu ({sbp} mmHg) nằm ngoài khoảng an toàn (90 - 140 mmHg).")
        if blood_sugar >= 150:
            print(f"- Đường huyết ({blood_sugar} mg/dL) vượt quá mức cho phép (< 150 mg/dL).")