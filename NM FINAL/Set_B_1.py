Problem 1: Stopping Distance of a Car

Part (a), (b), and (c) – Complete code with manual input

# Take input manually

n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    a = float(input("Enter x value: "))
    b = float(input("Enter y value: "))

    x.append(a)
    y.append(b)

# Calculate summations
sx = 0
sx2 = 0
sx3 = 0
sx4 = 0
sy = 0
sxy = 0
sx2y = 0

for i in range(n):
    sx = sx + x[i]
    sx2 = sx2 + x[i]**2
    sx3 = sx3 + x[i]**3
    sx4 = sx4 + x[i]**4
    sy = sy + y[i]
    sxy = sxy + x[i]*y[i]
    sx2y = sx2y + x[i]**2*y[i]

print("\nSummations:")
print("n =", n)
print("Sum x =", sx)
print("Sum x2 =", sx2)
print("Sum x3 =", sx3)
print("Sum x4 =", sx4)
print("Sum y =", sy)
print("Sum xy =", sxy)
print("Sum x2y =", sx2y)

# Normal equation matrix
M = [
    [n, sx, sx2, sy],
    [sx, sx2, sx3, sxy],
    [sx2, sx3, sx4, sx2y]
]

# Gaussian Elimination
for i in range(3):
    for j in range(i+1, 3):
        ratio = M[j][i] / M[i][i]

        for k in range(i, 4):
            M[j][k] = M[j][k] - ratio*M[i][k]

# Back Substitution
sol = [0, 0, 0]

for i in range(2, -1, -1):
    s = 0

    for j in range(i+1, 3):
        s = s + M[i][j]*sol[j]

    sol[i] = (M[i][3]-s)/M[i][i]

a = sol[0]
b = sol[1]
c = sol[2]

print("\nCoefficients:")
print("a =", a)
print("b =", b)
print("c =", c)

# Fitted equation
print("\nFitted Equation:")
print("y =", a, "+", b, "x +", c, "x^2")

# Take speed manually
speed = float(input("\nEnter car speed (km/h): "))

x_value = speed/10
distance = a + b*x_value + c*x_value**2

print("Stopping Distance =", distance, "metres")

obstacle = float(input("Enter obstacle distance (metres): "))

if distance <= obstacle:
    print("Car can stop before obstacle")
else:
    print("Car cannot stop before obstacle")
