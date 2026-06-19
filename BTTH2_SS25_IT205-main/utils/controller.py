# module tính năng làm việc chính
from netflix_package.model import NetflixAccount


def register_account():
    print("\n--- ĐĂNG KÝ TÀI KHOẢN NETFLIX ---")

    # nhập email
    while True:
        try:
            email = input("Nhập email: ").strip()

            # gọi phương thức validate
            NetflixAccount.validate_email(email)
            break

        except (ValueError, TypeError) as error:
            print(error)

    # nhập mật khẩu
    while True:
        try:
            password = input("Nhập mật khẩu: ").strip()

            # setter tự gọi và check password
            new_account = NetflixAccount(email, password)
            return new_account

        except (ValueError, TypeError) as error:
            print(error)


# chức năng thêm hồ sơ người dùng
def add_new_feature(current_account):

    if current_account is None:
        print("user chưa tồn tại vui lòng khởi tạo!")
        return

    print("\n--- THÊM NGƯỜI XEM ---")
    while True:
        try:
            user_input = input("nhập tên Profile mới: ").strip()
            break

        except (ValueError, TypeError, AttributeError) as e:
            print(e)

    # được r thì thêm
    current_account.add_profile(user_input)


def upgrade_plan_feature(current_account):

    if current_account is None:
        print("user chưa tồn tại vui lòng khởi tạo!")
        return

    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
    print("Các gói hiện có: Basic, Standard, Premium")

    while True:
        try:
            new_plan = input("Nhập gói cước muốn nâng cấp: ").strip()

            if not new_plan:
                print("Gói cước không được để trống!")
                continue

            current_account.upgrade_plan(new_plan)

            print(f"Gói cước hiện tại: {current_account.plan.title()}")
            break

        except (ValueError, TypeError, AttributeError) as e:
            print(e)


def update_netflix_policy():

    print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---")

    while True:
        try:
            new_limit = int(input("Nhập số lượng Profile tối đa mới: "))

            NetflixAccount.update_max_profiles(new_limit)

            print(
                f"Đã cập nhật giới hạn Profile toàn hệ thống thành "
                f"{NetflixAccount.max_profiles}"
            )
            break

        except (TypeError, ValueError) as e:
            print(e)
