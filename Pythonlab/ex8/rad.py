print("EXCEPT NEGATIVE RADIUS")
try:
    r=int(input("Enter a Radius:"))
    if r<0:
        raise ValueError("Radius cannot be less than zero.")
    area=r*r*3.14
    print("Area of the circle is",area)
except ValueError as e:
    print("Error",e)

