balance=5000
def check_balance():
    print("your current balance is :", balance)
def deposit():
    global balance
    amount=float(input("Enter amount to deposit:"))
    if amount > 0:
         balance=balance+amount
         print("Money deposited successfully!")
         print("Updated balance:", balance)
    else:
         print("please enter a valid amount!") 
def withdraw():
    global balance
    amount=float(input("Enter amount to withdraw: "))
    if amount <=0:
         print("please enter a valid amount!")
    elif amount<= balance:
        balance = balance-amount
        print("withdrawal successfull")
        print("Remaining balance:" , balance)
    else:
        print("Insufficient balance!")
while True:
    print("\n========BANKING SYSTEM===== ")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Exit")
    choice= input("Enter your choice:")
    if choice =="1":
        check_balance()
    elif choice =="2":
        deposit()
    elif  choice == "3":
          withdraw()
    elif choice == "4":
         print("Thank youfor using ur bank!")
         break
    else:
         sprint("Invalid choice")
