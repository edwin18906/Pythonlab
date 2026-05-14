print("DIVISIBLE BY 3 AND 5")
num=[]
for i in range(5):
    num.append(i)
div=[i for i in range(1,101) if i%3==0 and i%5==0]
print(div)