
n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    x.append(float(input("Enter x: ")))
    y.append(float(input("Enter y: ")))

h = x[1]-x[0]

derivative = (-3*y[0]+4*y[1]-y[2])/(2*h)

print("Forward derivative =", derivative)
