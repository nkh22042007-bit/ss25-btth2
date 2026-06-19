from utils import controller as ctrl
from netflix_package.model import NetflixAccount


def main():
    current_account = None
    while True:

        try:
            choice = int(input("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
Chọn chức năng (1-6): """))

            match choice:
                case 1:
                    current_account = ctrl.register_account()

                case 2:
                    if current_account is None:
                        print("Vui lòng chọn chức năng 1!")
                    else:
                        current_account.display_info()
                case 3:
                    ctrl.add_new_feature(current_account)

                case 4:
                    ctrl.upgrade_plan_feature

                case 5:
                    ctrl.update_netflix_policy

                case 6:
                    print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6!")

        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 6!")


if __name__ == "__main__":
    main()
