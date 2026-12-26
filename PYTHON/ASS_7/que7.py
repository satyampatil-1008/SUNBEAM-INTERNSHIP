#Create a class BankAccount with:account number balance Add methods to deposit and withdraw money.

class BackAccount:
    def __init__(self,acc_no,balance):
        self.__acc_no=acc_no
        self.__balance=balance

    def deposit(self):
        amt = int(input("Enter amount to deposit :"))
        self.__balance=self.__balance+amt
        print(f"Amount Deposited successfully ..!")
        print(f"New Balance = {self.__balance}")

    def withdraw(self):
        amt = int(input("Enter amount to withdraw :"))
        if amt>self.__balance:
            print("Insufficient Balance.")
        else :
            self.__balance=self.__balance-amt
            print(f"Amount Withdrawal successfully ..!")
            print(f"Balance left = {self.__balance}")

acc=BackAccount(123,25000)
acc.deposit()
acc.withdraw()    
        