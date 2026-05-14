try:
    price=float(input("Enter a price: "))
    quantity=int(input("Enter quantity: "))

    if price<0 or quantity<0:
        raise ValueError("Price or quantity cannot be negative")

    total_bill = price*quantity
    print("Total Amount :",total_bill)

except ValueError as e:
    print("Error",e)