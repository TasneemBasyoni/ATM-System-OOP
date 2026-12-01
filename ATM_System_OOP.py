""" Name: Tasneem Ahmed Ismail Ali Basyoni
    Code: 25020078
    Assignment_01 """

## Class ##
class BankAccount:

    def __init__(self, account_name, account_id, balance):
        # private fields
        self.__account_name = account_name
        self.__account_id = account_id
        self.__balance = balance

    def Deposit(self):
        amount = float(input("Enter amount to deposit: "))

        if amount > 0:
            with open(str(self.__account_id), "a") as file:
                file.write("Deposit: " + str(amount) + "\n")

            self.__balance += amount
            print("Deposit Successful")
            print("Current Balance:", self.__balance)

        else:
            print("Invalid Amount")

    def Withdraw(self):
        amount = float(input("Enter amount to withdraw: "))

        if amount <= 0:
            print("Invalid Amount")

        elif amount <= self.__balance:
            with open(str(self.__account_id), "a") as file:
                file.write("Withdraw: " + str(amount) + "\n")

            self.__balance -= amount
            print("Withdraw Successful")
            print("Current Balance:", self.__balance)

        else:
            print("Insufficient Balance")

    def CheckBalance(self):
        print("Your balance is:", self.__balance)

    def ViewTransactionHistory(self):
        try:
            with open(str(self.__account_id), "r") as file:
                print(file.read())

        except FileNotFoundError:
            print("No transactions yet")

    def GetID(self):
        return self.__account_id


## Main Program ##

cards = []

print("Enter 'done' to stop")

while True:
    account_name = input("Enter account name: ")

    if account_name == "done":
        break

    account_id = int(input("Enter account ID: "))
    balance = float(input("Enter account balance: "))

    account = BankAccount(account_name, account_id, balance)
    cards.append(account)


ID = int(input("Please enter your ID: "))

valid_account = None

for card in cards:
    if card.GetID() == ID:
        valid_account = card
        break


if valid_account is not None:

    while True:
        print("\n===== ATM System =====")
        print("1. Deposit money")
        print("2. Withdraw money")
        print("3. Check balance")
        print("4. View transaction history")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            valid_account.Deposit()

        elif choice == "2":
            valid_account.Withdraw()

        elif choice == "3":
            valid_account.CheckBalance()

        elif choice == "4":
            valid_account.ViewTransactionHistory()

        elif choice == "5":
            print("Thank you for using our bank")
            break

        else:
            print("Invalid Choice")

else:
    print("Invalid ID. Access denied.")