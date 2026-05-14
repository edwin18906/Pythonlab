a=(98,22,34,28,22,33,90,99)
print("Original tuple is:",a)

print("MAXIMUM AND MINIMUM OF NUMBERS")
print("The maximum number is:",max(a))
print("The minimum number is:",min(a))

print("ELEMENT EXISTS")
b=90
exist= b in a
print("The element is found:",exist)

print("REVERSE")
rev= a[::-1]
print("The element is reversed:",rev)

print("SUM OF ELEMENTS")
total=sum(a)
print("The sum is:",total)

print("SQUARE OF ELEMENTS")
square= tuple(x**2 for x in a)
print("The square is:",square)

print("CONCATENATE WITH OTHER TUPLE")
new=(2000,3000)
combine=a+new
print("The concatenated tuple is:",combine)

print("INDEX OF THE ELEMENT")
e= 22
index_pos=a.index(e)
print("THE INDEX OF THE ELEMENT:",index_pos)

print("COUNT EVEN AND ODD ELEMENTS")
even=len([x for x in a if x%2==0])
odd=len([x for x in a if x%2!=0])
print("Even elements:",even)
print("Odd elements:",odd)

print("REMOVE DUPLICATE ELEMENTS")
unique=tuple(set(a))
print("Tuple without duplicates:",unique)

print("SECOND LARGEST ELEMENT")
unique_sorted=sorted(list(set(a)))
second=unique_sorted[-2]
print("The second largest element is:",second)