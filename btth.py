patient_name = input('Nhập tên bệnh nhân: ').strip()
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input('Nhập số ngày bị bệnh: '))
body_temperature = float(input('Nhập nhiệt độ cơ thể: '))
base_fee = float(input('Chi phí khám: '))

if patient_name == "":
    print('Lỗi: tên không được để trống')
    exit()

if birth_year < 1900 or birth_year > 2026:
    print(f'Lỗi: năm sinh phải từ 1900 đến {birth_year}')
    exit()

if days_sick < 0:
    print('Lỗi: số ngày bệnh không hợp lệ')
    exit()

if body_temperature < 30 or body_temperature > 45:
    print('Lỗi: nhiệt độ không hợp lệ')
    exit()

if base_fee <= 0:
    print('Chi phí yêu cầu lớn hơn 0')
    exit()


patient_age = 2026 - birth_year

surcharge = base_fee * 0.1
total_fee = surcharge + base_fee

if body_temperature > 38 and days_sick > 3:
    health_status = 'Nguy hiểm'
elif body_temperature > 38:
    health_status = 'Sốt cao'
elif body_temperature > 37.5:
    health_status = 'Sốt nhẹ'
else:
    health_status = 'Bình thường'

if health_status == 'Nguy hiểm':
    if patient_age > 60:
        priority = 'Cấp cứu'
    else:
        priority = 'Ưu tiên cao'
else:
    priority = 'Bình thường'

if total_fee > 500000:
    cost_level = 'Cao'
else:
    cost_level = 'Thấp'

print("---- PHIẾU ĐÁNH GIÁ BỆNH NHÂN ----")
print(f"Tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Tình trạng: {health_status}")
print(f"Mức ưu tiên: {priority}")
print(f"Tổng chi phí: {total_fee} VNĐ")
print(f"Mức chi phí: {cost_level}")
