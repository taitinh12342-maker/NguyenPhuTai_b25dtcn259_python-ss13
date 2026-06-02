saving_employ=[
{
    "employ_id": "101",
    "employ_name": "Nguyen Van A",
    "salary": 10,
}
]

while True:
     choice = int(input("""
==============================
Quản lí nhân sự-STAFF MANAGER
==============================
1.Thêm nhân viên mới
2.Danh sách nhân viên
3.Tìm kiến nhân viên(theo mã)
4.Xóa nhân viên khỏi hệ thống
5.Thoát chương trình
==============================
mời bạn chọn chức năng: """))
     match choice:
        case 5:
            print("thoát chương trình")
            break

        case 1:
            print("\nThêm nhân viên mới")
            employ_id = input("Nhập mã nhân viên: ")
            employ_new_name = input("Nhập tên nhân viên mới: ")
            salary = float(input("Nhập lương nhân viên: "))
            if not employ_new_name:
                print("Tên nhân viên không được để trống")
                continue

            if salary <= 0:
                print("Lương không hợp lệ")
                continue

            new_employ = {
                "employ_id": employ_id,
                "employ_name": employ_new_name,
                "salary": salary
            }

            saving_employ.append(new_employ)
            print("Thêm nhân viên thành công")

        case 2:
            if not saving_employ:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print("\nDANH SÁCH NHÂN VIÊN")
                for employ in saving_employ:
                    print(
                        f"Mã: {employ['employ_id']} | "
                        f"Tên: {employ['employ_name']} | "
                        f"Lương: {employ['salary']:,} VNĐ"
            )
        case 3:
             search= int(input("nhập mã nhân viên bạn muốn tìm:"))
                found_employ = None
                for employ in saving_employ:
                    if employ["employ_id"] == search:
                        found_employ = employ
                        break
        case _:
             print("lựa chọn không hợp lệ vui lòng nhập lại")