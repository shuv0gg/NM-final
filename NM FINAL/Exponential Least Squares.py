
def my_ln(v):

    if v <= 0:
        return 0

    k = 0

    while v > 1.5:
        v = v/2
        k = k+1

    while v < 0.75:
        v = v*2
        k = k-1

    z = (v-1)/(v+1)
    total = 0
    power = z

    for i in range(1, 101, 2):
        total = total + power/i
        power = power*z*z

    z = 1/3
    power = z
    ln2 = 0

    for i in range(1, 101, 2):
        ln2 = ln2 + power/i
        power = power*z*z

    return 2*total + 2*k*ln2


def my_exp(x):

    total = 1
    term = 1

    for i in range(1, 51):
        term = term*x/i
        total = total+term

    return total


n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    x.append(float(input("Enter x: ")))
    y.append(float(input("Enter positive y: ")))

Y = []

for i in range(n):
    Y.append(my_ln(y[i]))

sx = sy = sx2 = sxy = 0

for i in range(n):
    sx = sx+x[i]
    sy = sy+Y[i]
    sx2 = sx2+x[i]**2
    sxy = sxy+x[i]*Y[i]

b = (n*sxy-sx*sy)/(n*sx2-sx*sx)

A = (sy-b*sx)/n

a = my_exp(A)

print("a =", a)
print("b =", b)

print("Exponential equation: y =", a, "* e^(", b, "x)")

x_value = float(input("Enter x for prediction: "))

y_value = a*my_exp(b*x_value)

print("Predicted y =", y_value)
