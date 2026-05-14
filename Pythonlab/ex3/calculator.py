print("CALCULATOR")
a=int(input("enter a number:"))
b=int(input("enter a number:"))
def calci():
   print("1.add 2.sub 3.multiply 4.division")
   op=("1.add 2.sub 3.multiply 4.division")
   method=int(input("enter your choice:"))
   if method==1:
      print("the sum of the number:",a+b)
   if method==2:
      print("the difference of the number:",a-b)
   if method==3:
      print("the product of the number:",a*b)
   if method==4:
      print("the quotient of the number:",a/b)
calci()