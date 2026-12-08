
n = int(input("Enter matrix size: "))

A = []

print("Enter matrix:")

for i in range(n):
    row = []

    for j in range(n):
        row.append(float(input("Enter element: ")))

    A.append(row)

L = [[0.0]*n for i in range(n)]
U = [[0.0]*n for i in range(n)]

# Doolittle decomposition
for i in range(n):

    # Calculate U
    for j in range(i, n):

        s = 0

        for k in range(i):
            s = s + L[i][k]*U[k][j]

        U[i][j] = A[i][j] - s

    # Calculate L
    L[i][i] = 1

    for j in range(i+1, n):

        s = 0

        for k in range(i):
            s = s + L[j][k]*U[k][i]

        if U[i][i] == 0:
            print("Decomposition failed: zero pivot")
            break

        L[j][i] = (A[j][i]-s)/U[i][i]

    else:
        continue

    break

else:
    print("Lower Matrix L:")

    for row in L:
        print(row)

    print("Upper Matrix U:")

    for row in U:
        print(row)
