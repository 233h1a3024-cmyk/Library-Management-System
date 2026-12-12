
class ATM:
    def __init__(self):
        self.balance = 10000
        self.pin = 1234

    def check_balance(self):
        print("Your current balance is:", self.balance)

    def deposit(self):
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
            print("Available balance:", self.balance)
        else:
            print("Invalid amount!")

    def withdraw(self):
        amount = int(input("Enter withdrawal amount: "))

        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print("Please collect your cash.")
                print("Remaining balance:", self.balance)
            else:
                print("Insufficient balance!")
        else:
            print("Invalid amount!")

    def start(self):
        entered_pin = int(input("Enter your ATM PIN: "))

        if entered_pin == self.pin:
            print("\nWelcome to ATM!")

            while True:
                print("\n----- ATM MENU -----")
                print("1. Check Balance")
                print("2. Deposit Money")
                print("3. Withdraw Money")
                print("4. Exit")

                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.check_balance()

                elif choice == 2:
                    self.deposit()

                elif choice == 3:
                    self.withdraw()

                elif choice == 4:
                    print("Thank you for using ATM!")
                    break

                else:
                    print("Invalid choice! Try again.")

        else:
            print("Incorrect PIN!")


# Creating an object
atm = ATM()

# Calling the start method
atm.start()
