s=input("Enter a string:")
result=""
for i in s:
    if not i.isspace():
        result += i

print(result)