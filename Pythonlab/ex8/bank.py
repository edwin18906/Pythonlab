print("BANK DEPOSIT")
balance=int(input("Enter your balance: "))
try:
    deposit=float(input("Enter deposit amount: "))

    if deposit<=0:
        raise Exception("Deposit amount must be positive")

    balance= balance+deposit
    print("Updated balance after deposit:",balance)

except Exception as e:
    print("Invalid",e)