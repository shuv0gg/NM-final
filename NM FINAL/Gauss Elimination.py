. Gauss Elimination (Partial Pivoting & Back Substitution)
Possible exam question:
Write a Python program to solve a system of linear equations using Gauss Elimination with partial pivoting and back substitution.

For example:
\[2x+y+z=10\]

\[3x+2y+3z=18\]

\[x+4y+9z=16]

n = int(input("Enter number of variables: "))

A = []
B = []

# Input coefficient matrix
print("Enter coefficient matrix:")

for i in range(n):
    row = []
    for j in range(n):
        value = float(input("Enter A[" + str(i) + "][" + str(j) + "]: "))
        row.append(value)
    A.append(row)

# Input constant vector
print("Enter constant vector:")

for i in range(n):
    value = float(input("Enter B[" + str(i) + "]: "))
    B.append(value)

# Augmented matrix
for i in range(n):
    A[i].append(B[i])

# Forward Elimination with Partial Pivoting
for i in range(n):

    # Find maximum pivot
    max_row = i

    for j in range(i+1, n):
        if abs(A[j][i]) > abs(A[max_row][i]):
            max_row = j

    # Swap rows
    A[i], A[max_row] = A[max_row], A[i]

    if A[i][i] == 0:
        print("No unique solution")
        break

    # Elimination
    for j in range(i+1, n):
        ratio = A[j][i] / A[i][i]

        for k in range(i, n+1):
            A[j][k] = A[j][k] - ratio*A[i][k]

else:
    # Back Substitution
    x = [0]*n

    for i in range(n-1, -1, -1):
        s = 0

        for j in range(i+1, n):
            s = s + A[i][j]*x[j]

        x[i] = (A[i][n]-s)/A[i][i]

    print("Solution:")
    for i in range(n):
        print("x", i+1, "=", x[i])
