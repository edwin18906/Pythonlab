secret_pin='6789'
try:
    user_pin=(input("Enter a PIN number: "))
    if user_pin!=secret_pin:
        raise Exception("Incorrect pin Access Denied.")
    balance=float(input("Enter your balance: "))
    withdraw=float(input("Enter your withdraw amount: "))

    if withdraw<0:
        raise ValueError ("Withdrawal amount canno0t be negative.")
    if withdraw>balance:
        raise Exception("Insufficient balance")

    remaining_balance=balance-withdraw
    print("Withdrawal successful, Remaining balance:",remaining_balance)

except ValueError as ve:
    print("Enput Error",ve)
except Exception as e:
    print("Error",e)