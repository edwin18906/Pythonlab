print("AREA OF CIRCLE AND RECTANGLE")
pi=3.14
r=float(input("enter the radius:"))
l=float(input("enter the length:"))
b=float(input("enter the breadth:"))
def area(r,l,b):
   area1=pi*r*r
   area2=l*b
   print("the area of rectangle:",area2)
   return area1
result=area(r,l,b)
print("the area of circle:",result)