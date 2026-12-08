
n = int(input("Enter number of variables: "))

A = []
B = []

for i in range(n):
    row = []

    for j in range(n):
        row.append(float(input("Enter matrix element: ")))

    A.append(row)

for i in range(n):
    B.append(float(input("Enter constant: ")))

x = [0.0]*n

iterations = int(input("Enter number of iterations: "))

for it in range(iterations):

    new_x = [0.0]*n

    for i in range(n):

        s = 0

        for j in range(n):
            if i != j:
                s = s + A[i][j]*x[j]

        new_x[i] = (B[i]-s)/A[i][i]

    x = new_x[:]

    print("Iteration", it+1, ":", x)

print("Final Solution:")

for i in range(n):
    print("x", i+1, "=", x[i])
