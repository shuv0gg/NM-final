
n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    x.append(float(input("Enter x: ")))
    y.append(float(input("Enter y: ")))

sx = sx2 = sx3 = sx4 = 0
sy = sxy = sx2y = 0

for i in range(n):
    sx = sx + x[i]
    sx2 = sx2 + x[i]**2
    sx3 = sx3 + x[i]**3
    sx4 = sx4 + x[i]**4

    sy = sy + y[i]
    sxy = sxy + x[i]*y[i]
    sx2y = sx2y + x[i]**2*y[i]

# Normal equation matrix
M = [
    [n, sx, sx2, sy],
    [sx, sx2, sx3, sxy],
    [sx2, sx3, sx4, sx2y]
]

# Forward elimination
for i in range(3):
    for j in range(i+1, 3):

        ratio = M[j][i]/M[i][i]

        for k in range(i, 4):
            M[j][k] = M[j][k]-ratio*M[i][k]

# Back substitution
sol = [0.0, 0.0, 0.0]

for i in range(2, -1, -1):

    s = 0

    for j in range(i+1, 3):
        s = s + M[i][j]*sol[j]

    sol[i] = (M[i][3]-s)/M[i][i]

a = sol[0]
b = sol[1]
c = sol[2]

print("a =", a)
print("b =", b)
print("c =", c)

print("Equation: y =", a, "+", b, "x +", c, "x^2")

x_value = float(input("Enter x for prediction: "))

y_value = a + b*x_value + c*x_value**2

print("Predicted y =", y_value)
