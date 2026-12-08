
n = int(input("Enter number of variables: "))

A = []

# Input augmented matrix
print("Enter augmented matrix:")

for i in range(n):
    row = []
    for j in range(n+1):
        value = float(input("Enter element: "))
        row.append(value)
    A.append(row)

# Gauss-Jordan Elimination
for i in range(n):

    # Partial pivoting
    max_row = i

    for j in range(i+1, n):
        if abs(A[j][i]) > abs(A[max_row][i]):
            max_row = j

    A[i], A[max_row] = A[max_row], A[i]

    if A[i][i] == 0:
        print("No unique solution")
        break

    # Make pivot equal to 1
    pivot = A[i][i]

    for j in range(n+1):
        A[i][j] = A[i][j]/pivot

    # Make other elements zero
    for k in range(n):
        if k != i:
            ratio = A[k][i]

            for j in range(n+1):
                A[k][j] = A[k][j] - ratio*A[i][j]

else:
    print("Solution:")

    for i in range(n):
        print("x", i+1, "=", A[i][n])
