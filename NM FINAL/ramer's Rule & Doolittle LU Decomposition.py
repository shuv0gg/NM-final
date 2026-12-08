
# Determinant using recursive expansion
def determinant(A, n):

    if n == 1:
        return A[0][0]

    if n == 2:
        return A[0][0]*A[1][1] - A[0][1]*A[1][0]

    det = 0

    for j in range(n):

        minor = []

        for r in range(1, n):
            row = []

            for c in range(n):
                if c != j:
                    row.append(A[r][c])

            minor.append(row)

        sign = 1 if j % 2 == 0 else -1

        det = det + sign*A[0][j]*determinant(minor, n-1)

    return det


n = int(input("Enter number of variables: "))

A = []
B = []

print("Enter coefficient matrix:")

for i in range(n):
    row = []

    for j in range(n):
        row.append(float(input("Enter element: ")))

    A.append(row)

print("Enter constant vector:")

for i in range(n):
    B.append(float(input("Enter constant: ")))

D = determinant(A, n)

if D == 0:
    print("Cramer's Rule cannot give a unique solution")

else:
    for col in range(n):

        temp = []

        for i in range(n):
            row = A[i][:]

            row[col] = B[i]
            temp.append(row)

        Di = determinant(temp, n)

        x = Di/D

        print("x", col+1, "=", x)
