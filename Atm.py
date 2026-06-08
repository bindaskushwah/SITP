# ATM PROJECT IN PYTHON
# Account Holder Name : Pratap
# =========================

# Account Details
account_holder = "Pratap"
pin = 1234
balance = 5000

print("")
print("   WELCOME TO ATM MACHINE   ")
print("")

# PIN Check
user_pin = int(input("Enter Your ATM PIN : "))

if user_pin == pin:
    print("\nLogin Successful")
    
    while True:
        print("\n============================")
        print("ATM MENU")
        print("============================")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Account Holder Name")
        print("5. Exit")
        
        choice = int(input("Enter Your Choice : "))

        # Check Balance
        if choice == 1:
            print("\nYour Current Balance is : ₹", balance)

        # Deposit Money
        elif choice == 2:
            deposit = int(input("Enter Deposit Amount : ₹"))
            balance = balance + deposit
            print("\nMoney Deposited Successfully")
            print("Updated Balance : ₹", balance)

        # Withdraw Money
        elif choice == 3:
            withdraw = int(input("Enter Withdraw Amount : ₹"))

            if withdraw <= balance:
                balance = balance - withdraw
                print("\nPlease Collect Your Cash")
                print("Remaining Balance : ₹", balance)
            else:
                print("\nInsufficient Balance")

        # Account Holder Name
        elif choice == 4:
            print("\nAccount Holder Name :", account_holder)

        # Exit
        elif choice == 5:
            print("\nThank You For Using ATM")
            break

        else:
            print("\nInvalid Choice, Try Again")

else:
    print("\nWrong PIN Entered")


