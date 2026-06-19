# module làm class

class NetflixAccount:

    # class attribute
    platform_name = "Netflix"
    max_profiles = 5

    # khởi tạo thuộc tính cho các instance
    def __init__(self, email: str, password: str):
        self.email = email
        self.password = password
        self.__plan = "Basic"
        self.profiles = []

    # 3. Tính Đóng Gói (@property & setter - Lesson 05):
    @property
    def email(self) -> str:
        return self.__email

    @property
    def plan(self) -> str:
        return self.__plan

    @property
    def password(self) -> str:
        return "********"

    @password.setter
    def password(self, new_password: str):

        if not isinstance(new_password, str):
            raise TypeError("Mật khẩu phải là chuỗi")

        if len(new_password) < 6:
            raise ValueError("Mật khẩu phải có trên 6 ký tự")

        self.__password = new_password

    @email.setter
    def email(self, new_email: str):
        self.__email = self.validate_email(new_email)

    # staticMethod
    @staticmethod
    def format_string(string: str):
        return string.replace("  ", "").strip().lower()

    @staticmethod
    def validate_email(email) -> str:

        if not isinstance(email, str):
            raise TypeError("Sai kiểu dữ liệu")

        formatted_email = NetflixAccount.format_string(email)

        if "@" not in formatted_email or "." not in formatted_email:
            raise ValueError("email chưa đúng định dạng!")

        return formatted_email

    @staticmethod
    def validate_name(account_name: str) -> str:

        if not isinstance(account_name, str):
            raise TypeError("Kiểu dữ liệu của tên không hợp lệ!")

        formatted_name = NetflixAccount.format_string(account_name)

        if not formatted_name.replace(" ", "").isalpha():
            raise AttributeError("Giá trị tên tài khoản không hợp lệ")

        return account_name

    # class method
    @classmethod
    def update_max_profiles(cls, new_limit: int):
        if new_limit <= 0:
            raise ValueError("Giá trị không hợp lệ!")

        cls.max_profiles = new_limit

    # instance method

    def add_profile(self, profile_name: str):
        
        profile_name = self.validate_name(profile_name)

        if len(self.profiles) >= self.max_profiles:
            print("hồ sơ đã đầy!")
            return

        # thêm dô
        self.profiles.append(profile_name)

    def upgrade_plan(self, new_plane: str):
        new_plane = self.format_string(new_plane)

        if new_plane.title() not in ["Basic", "Standard", "Premium"]:
            print("plan hợp lệ là: Basic, Standard, Premium ")
            return

        # dc thì cập nhật
        self.__plan = new_plane

    def display_info(self): 
        print("\n--- THÔNG TIN TÀI KHOẢN NETFLIX ---")
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước hiện tại: {self.plan.title()}")

        if len(self.profiles) == 0:
            print("Danh sách profiles: Chưa có profile nào")
        else:
            print("Danh sách profiles:")

            for index, profile in enumerate(self.profiles, start=1):
                print(f"{index}. {profile}")


newAccount = NetflixAccount("lephuocloc00z12@gmail.com", "0375646013")


newAccount.display_info()
