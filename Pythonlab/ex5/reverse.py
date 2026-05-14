print("REVERSE LIST")
n=[14,22,44,54,33,65]
reversed_list=[]
for i in range(len(n)-1,-1,-1):
    reversed_list.append(n[i])

print("Original list:",n)
print("Reversed list:",reversed_list)