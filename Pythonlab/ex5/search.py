print("SEARCH ELEMENT")
number=[14,22,44,54,33,65]
search_value= 44
found= False

for n in number:
    if n==search_value:
        found= True

if found:
    print(search_value,"is present in the list")
else:
    print(search_value,"is not present in the list")