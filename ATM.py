class ATM:

    def __init__(self):
        self.__pin = ""
        self.__balance = 0
        self.name = str(input("Enter your name first :"))
    def get_pin(self):
            return self.__pin
    def set_pin(self,new_pin):
        if type(new_pin)==str:
            self.__pin=self.new_pin
            print("pin changed")
        else:
            print("Not allowed")

    def menu(self):
        user_input=int(input(f'''Hello! {self.name}
        Enter 1 for creating your pin
        Enter 2 for check balance
        Enter 3 for deposit
        Enter 4 for withdraw
        Enter 5 for Exit
        '''))
        if user_input==1:
            self.create_pin()
            self.menu()
        elif user_input==2:
            self.check_balance()
            self.menu()
        elif user_input==3:
            self.deposit()
            self.menu()
        elif user_input==4:
            self.withdraw()
            self.menu()
        else:
            print("thank you !!")
            self.menu()

    def create_pin(self):
        num = int(input("Enter your pin : "))
        self.__pin=num
        print("pin set successfully")

    def check_balance(self):
        pin = int(input("Enter pin for checking balance : "))
        if pin == self.__pin:
            print("total balance : ",self.__balance)
        else:
            print("Invalid PIN")

    def deposit(self):
        pin = int(input("Enter pin for deposit : "))
        if pin == self.__pin:
            amount = int(input("Enter your amount for deposit :"))
            self.__balance = self.__balance + amount
            return self.__balance
        else:
            print("Invalid PIN")
    def withdraw(self):
        pin = int(input("Enter pin for withdraw : "))
        if pin == self.__pin:
            amount = int(input("Enter your amount for withdraw :"))
            self.__balance-=amount
            print("your amount debited successfully")
            return self.__balance
        else:
            print("Invalid PIN")

a = ATM()
a.create_pin()
a.menu()