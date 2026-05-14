import si1
principle=int(input("Enter the principle amount:"))
rate=float(input("Enter the rate:"))
time=float(input("Enter the time:"))

result=si1.calc_si(principle,rate,time)
print("The simple interest is:",round(result,2))