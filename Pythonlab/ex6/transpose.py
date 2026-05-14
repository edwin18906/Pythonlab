print("FIND TRANSPOSE")
mat=[]
for i in range(3):
    mat.append([])
    for j in range(3):
        mat[i].append(int(input("Enter a number:")))

transpose=[[row[i] for row in mat] for i in range(len(mat[0]))]
print("Transpose of matrix:")
print(transpose)