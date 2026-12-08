
n = int(input("Enter matrix size: "))

A = []

# Input matrix and identity matrix
for i in range(n):
    row = []

    for j in range(n):
        value = float(input("Enter matrix element: "))
        row.append(value)

    for j in range(n):
        if i == j:
            row.append(1.0)
        else:
            row.append(0.0)

    A.append(row)

# Gauss-Jordan
for i in range(n):

    # Partial pivoting
    max_row = i

    for j in range(i+1, n):
        if abs(A[j][i]) > abs(A[max_row][i]):
            max_row = j

    A[i], A[max_row] = A[max_row], A[i]

    if A[i][i] == 0:
        print("Inverse does not exist")
        break

    # Normalize pivot row
    pivot = A[i][i]

    for j in range(2*n):
        A[i][j] = A[i][j]/pivot

    # Eliminate other rows
    for k in range(n):
        if k != i:
            ratio = A[k][i]

            for j in range(2*n):
                A[k][j] = A[k][j] - ratio*A[i][j]

else:
    print("Inverse Matrix:")

    for i in range(n):
        for j in range(n, 2*n):
            print(round(A[i][j], 4), end="  ")
        print()
