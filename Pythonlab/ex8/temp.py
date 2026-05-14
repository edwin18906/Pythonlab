try:
    temp=float(input("Enter a temperature in Celsius: "))

    if temp< -273.15:
        raise ValueError("Temperature is below absolute minimum")
    print("The temperature is:",temp)

except ValueError as e:
    print("Invalid Temperature",e)

