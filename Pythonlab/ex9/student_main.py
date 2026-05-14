from student.mark import calculate_total
from student.grade import assign_grade

m1=float(input("Enter mark 1:"))
m2=float(input("Enter mark 2:"))
m3=float(input("Enter mark 3:"))

marks_list=[m1,m2,m3]
total_possible_marks=300

grand_total=calculate_total(marks_list)
final_grade=assign_grade(total_possible_marks,grand_total)

print("Total Marks Obtained:",grand_total)
print("Final grade Assigned:",final_grade)