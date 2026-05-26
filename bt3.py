print("Kiosk Nhập liệu Nhân sự Số")

for employee in range(1, 4):
    MSNV = input("Nhập mã số nhân viên: ")
    name = input("Nhập tên nhân viên: ")
    department = input("Nhập phòng ban: ")

    if MSNV == "" or name == "" or department == "":
        print("Thông tin không đầy đủ, bỏ qua nhân viên này.\n")
        continue

    print(f"\nThông tin nhân viên {employee}:")
    print(f"Mã số: {MSNV}")
    print(f"Tên: {name}")
    print(f"Phòng ban: {department}")