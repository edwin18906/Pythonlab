numbers=[]
for i in range(5):
    value= int(input("Enter a number:"))
    numbers.append(value)

print("Exercise 1")
print("CREATING A LIST")
print(numbers)

print("Exercise 2")
print("SUM OF LIST")
print(sum(numbers))

print("Exercise 3")
print("SMALLEST NUMBER")
print(min(numbers))

print("Exercise 4")
print("SEARCH AN ELEMENT")
find=int(input("Enter a number to search:"))
if find in numbers:
    print("Found")
else:
    print("Not Found")

print("Exercise 5")
print("REVERSE A LIST")
numbers.reverse()
print(numbers)

print("Exercise 6")
print("COUNT ODD NUMBERS")
odd_count=0
for n in numbers:
    if n%2!=0:
        odd_count+=1

print(odd_count)

