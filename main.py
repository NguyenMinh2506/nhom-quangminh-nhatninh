
"""
Chương trình quản lý sinh viên.
Cho phép thêm và hiển thị thông tin sinh viên.
"""

danh_sach_sinh_vien = []


def them_sinh_vien():
    """
    Thêm một sinh viên mới vào danh sách.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    ten = input("Nhập tên sinh viên: ")
    ma_sv = input("Nhập mã sinh viên: ")

    sinh_vien = {
        "ten": ten,
        "ma_sv": ma_sv
    }

    danh_sach_sinh_vien.append(sinh_vien)
    print("Thêm sinh viên thành công!")


def hien_thi_sinh_vien():
    """
    Hiển thị thông tin tất cả sinh viên trong danh sách.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    if not danh_sach_sinh_vien:
        print("Chưa có sinh viên nào!")
    else:
        for sv in danh_sach_sinh_vien:
            print("Tên:", sv["ten"])
            print("Mã sinh viên:", sv["ma_sv"])


def main():
    """
    Chạy menu chính của chương trình quản lý sinh viên.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    while True:
        print("\n===== QUẢN LÝ SINH VIÊN =====")
        print("1. Thêm sinh viên")
        print("2. Hiển thị sinh viên")
        print("3. Thoát")

        lua_chon = input("Chọn chức năng: ")

        if lua_chon == "1":
            them_sinh_vien()
        elif lua_chon == "2":
            hien_thi_sinh_vien()
        elif lua_chon == "3":
            print("Kết thúc chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
