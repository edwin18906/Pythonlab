print("TOTAL AND AVERAGE")
def mark(m1,m2,m3):
   total=m1+m2+m3
   avg=total/3
   print("the average:",avg)
   return total
m1=int(input("enter the mark1:"))
m2=int(input("enter the mark2:"))
m3=int(input("enter the mark3:"))
result=mark(m1,m2,m3)
print("the total marks:",result)