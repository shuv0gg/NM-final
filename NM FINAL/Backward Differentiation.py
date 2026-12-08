
n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    x.append(float(input("Enter x: ")))
    y.append(float(input("Enter y: ")))

h = x[1]-x[0]

derivative = (3*y[n-1]-4*y[n-2]+y[n-3])/(2*h)

print("Backward derivative =", derivative)
