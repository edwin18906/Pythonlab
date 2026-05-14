print("ELECTRICITY BILL")
unit=int(input("enter the used unit:"))
def bill():
   if unit<=100:
      print("need not to pay the bill")
   elif 100<unit+100<=300:
      avg=unit-100
      amt=100+(avg*5)
      print("your bill amount:",amt)
   else:
      wat=2000+(unit-500)
      amt2=wat*10
      print("your bill amount:",amt2)
bill()