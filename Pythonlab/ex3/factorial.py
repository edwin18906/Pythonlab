print("FACTORIAL")
n=int(input("enter a number:"))
def factorial(n):
   fact=1
   for n in range(1,n+1):
      fact=fact*n
   print("the factorial of number:",fact)
factorial(n)