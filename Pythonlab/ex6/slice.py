print("SLICE IN LIST")
num=[]
for i in range(5):
    value=int(input("Enter a number:"))
    num.append(value)

start=int(input("Enter a starting number:"))
end=int(input("Enter a ending number:"))
print(num[start:end])