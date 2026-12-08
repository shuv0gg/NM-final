
def my_exp(x):

    total = 1.0
    term = 1.0

    for i in range(1, 31):
        term = term*x/i
        total = total + term

    return total


x = float(input("Enter x: "))

result = my_exp(x)

print("Exponential value =", result)

my_ln(v)


def my_ln(v):

    if v <= 0:
        print("Logarithm is not defined")
        return 0

    # Range reduction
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

    # Calculate ln(2)
    z2 = 1/3
    power2 = z2
    ln2 = 0

    for i in range(1, 101, 2):
        ln2 = ln2 + power2/i
        power2 = power2*z2*z2

    ln2 = 2*ln2

    return 2*total + k*ln2


v = float(input("Enter v: "))

result = my_ln(v)

print("Natural logarithm =", result)
