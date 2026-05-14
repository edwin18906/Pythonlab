from calculator.sum import sum
from calculator.diff import diff

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))

sum_result=sum(num1,num2)
diff_result=diff(num1,num2)

print("The sum is:",sum_result)
print("The difference is:",diff_result)