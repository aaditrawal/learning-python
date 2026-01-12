#ATM Machine Simulation
# Initial account balance
balance = 10000

set_pin=input(" SET pin:")
# Take PIN input from user
entered_pin = input("Enter PIN: ")

# Check if entered PIN is correct
if entered_pin ==set_pin:
    print("Login successful")
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        # Take user choice
        choice = input("Choose option: ")

# Check balance
        if choice == "1":
            print("Your balance is ₹", balance)

#  Deposit money
        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            balance += amount  # Add deposited amount to balance
            print("Amount deposited successfully")

# Withdraw money
        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))

 # Check if sufficient balance is available
            if amount <= balance:
                balance -= amount  # Deduct amount from balance
                print("Please collect your cash")
            else:
                print("Insufficient balance")

        #Exit ATM
        elif choice == "4":
            print("Thank you for using the ATM")
            break  # Exit the loop and program

 #If user enters wrong menu option
        else:
            print("Invalid")

#If PIN is incorrect
else:
    print("Incorrect PIN")
