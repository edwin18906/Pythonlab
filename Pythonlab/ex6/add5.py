print("ADDING 5 IN LIST")
num=[]
for i in range(5):
    value=int(input("Enter a number:"))
    num.append(value)

add=[value+5 for value in num]
print(add)