
print("NUMERICAL INTEGRATION")
print("1. Trapezoidal Rule")
print("2. Simpson's 1/3 Rule")
print("3. Simpson's 3/8 Rule")
print("4. Boole's Rule")
print("5. Weddle's Rule")

choice = int(input("Enter your choice: "))

a = float(input("Enter lower limit: "))
b = float(input("Enter upper limit: "))

n = int(input("Enter number of intervals: "))

h = (b-a)/n

y = []

print("Enter function values:")

for i in range(n+1):
    value = float(input("Enter y" + str(i) + ": "))
    y.append(value)

result = 0

# 1. Trapezoidal Rule
if choice == 1:

    s = y[0]+y[n]

    for i in range(1, n):
        s = s+2*y[i]

    result = (h/2)*s

# 2. Simpson's 1/3 Rule
elif choice == 2:

    if n % 2 != 0:
        print("Number of intervals must be even")

    else:
        s = y[0]+y[n]

        for i in range(1, n):
            if i % 2 == 0:
                s = s+2*y[i]
            else:
                s = s+4*y[i]

        result = (h/3)*s

# 3. Simpson's 3/8 Rule
elif choice == 3:

    if n % 3 != 0:
        print("Number of intervals must be divisible by 3")

    else:
        s = y[0]+y[n]

        for i in range(1, n):
            if i % 3 == 0:
                s = s+2*y[i]
            else:
                s = s+3*y[i]

        result = (3*h/8)*s

# 4. Boole's Rule (Composite)
elif choice == 4:

    if n % 4 != 0:
        print("Number of intervals must be divisible by 4")

    else:
        s = 0

        for i in range(0, n, 4):

            s = s + (
                7*y[i]
                + 32*y[i+1]
                + 12*y[i+2]
                + 32*y[i+3]
                + 7*y[i+4]
            )

        result = (2*h/45)*s

# 5. Weddle's Rule (Composite)
elif choice == 5:

    if n % 6 != 0:
        print("Number of intervals must be divisible by 6")

    else:
        s = 0

        for i in range(0, n, 6):

            s = s + (
                y[i]
                + 5*y[i+1]
                + y[i+2]
                + 6*y[i+3]
                + y[i+4]
                + 5*y[i+5]
                + y[i+6]
            )

        result = (3*h/10)*s

else:
    print("Invalid choice")

if choice >= 1 and choice <= 5:
    if (choice != 2 or n % 2 == 0) and \
       (choice != 3 or n % 3 == 0) and \
       (choice != 4 or n % 4 == 0) and \
       (choice != 5 or n % 6 == 0):

        print("Integration result =", result)
