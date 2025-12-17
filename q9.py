#Perform matrix addition and subtraction using nested lists.
a=[
    [1,2,3],
    [2,3,4],
    [5,6,7],
    ]
b=[
    [7,8,9],
    [5,4,3],
    [2,1,0],
    ]
#matrix addition 
add_matrix = [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
#matrix subtraction 
sub_matrix = [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
print("Matrix A:", a)
print("Matrix B:", b)
print("Added Matrix:", add_matrix)
print("Subtracted Matrix:", sub_matrix)
