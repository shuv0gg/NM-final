
n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    x.append(float(input("Enter x: ")))
    y.append(float(input("Enter y: ")))

sx = 0
sy = 0
sx2 = 0
sxy = 0

for i in range(n):
    sx = sx + x[i]
    sy = sy + y[i]
    sx2 = sx2 + x[i]**2
    sxy = sxy + x[i]*y[i]

# Calculate coefficients
b = (n*sxy-sx*sy)/(n*sx2-sx*sx)
a = (sy-b*sx)/n

print("a =", a)
print("b =", b)

print("Fitted equation: y =", a, "+", b, "x")

x_value = float(input("Enter x for prediction: "))

y_value = a + b*x_value

print("Predicted y =", y_value)
