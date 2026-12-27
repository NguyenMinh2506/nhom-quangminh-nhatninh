
from sinhvien import them_sinh_vien, hien_thi_sinh_vien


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
