import random

class Generate:
    def __init__(self, first_name, last_name):
        self.FirstName = first_name
        self.LastName = last_name
        self.Email = ""
        self.Password = ""
        self.Department = ""
    def determine_department(self):
        print("Enter the Department")
        print("1) Technical\n2) Admin\n3) Human Resource\n4) Legal")
        choice = int(input("Enter choice: "))
        if choice == 1:
            self.Department = "technical"
        elif choice == 2:
            self.Department = "admin"
        elif choice == 3:
            self.Department = "hr"
        elif choice == 4:
            self.Department = "legal"
        else:
            print("Invalid choice, defaulting to 'general'")
            self.Department = "general"
    def generate_email_address(self):
        self.Email = f"{self.FirstName.lower()}.{self.LastName.lower()}@{self.Department}.skit.ac.in"
    def generate_password(self):
        capital = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        smaller = capital.lower()
        num = "0123456789"
        special = "!~#$%^&*?><"
        values = capital + smaller + num + special
        self.Password = "".join(random.choice(values) for _ in range(8))
    def print_credentials(self):
        print("\nYour Login Credentials:")
        print(f"Email   : {self.Email}")
        print(f"Password: {self.Password}")
    def login_flow(self):
        input_email = input("\nEnter Email: ")
        input_pass = input("Enter Password: ")
        if input_email == self.Email and input_pass == self.Password:
            otp = random.randint(100000, 999999)
            print(f"\nOTP sent to your email: {otp}")
            user_otp = int(input("Enter OTP: "))
            if user_otp == otp:
                print("\n✅ Welcome to Home!")
            else:
                print("\n❌ Incorrect OTP.")
        else:
            print("\n❌ Invalid Email or Password.")
if __name__ == "__main__":
    first_name = input("Enter your First Name: ")
    last_name = input("Enter your Last Name: ")
    g1 = Generate(first_name, last_name)
    g1.determine_department()
    g1.generate_email_address()
    g1.generate_password()
    g1.print_credentials()
    g1.login_flow()
