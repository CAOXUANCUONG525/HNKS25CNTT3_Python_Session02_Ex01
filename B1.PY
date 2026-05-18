# Dò luồng thực thi: Chương trình gặp if heart_rate >= 60. Vì 135 >= 60 là Đúng, máy in ra GREEN và thoát cấu trúc.
# Luồng thực thi từ trên xuống: Máy tính kiểm tra điều kiện tuần tự từ trên xuống.
# Khi thấy một điều kiện Đúng, nó thực thi lệnh rồi bỏ qua toàn bộ các nhánh phía dưới.
# Nguyên nhân bỏ qua RED: Do sắp xếp sai thứ tự. Điều kiện >= 60 bao quát cả mức >= 130. 
# Nó nằm ở trên cùng nên đã "chặn đứng" và xử lý mất giá trị 135 trước khi lệnh RED được xét đến.

# SỬA CODE
print(""" -- EMERGENCY TRIAGE SYSTEM -- """)
heart_rate = int(input("Enter patient's heart rate (bpm): "))
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
