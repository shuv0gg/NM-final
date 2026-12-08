
# =====================================================
# NUMERICAL METHODS - FINAL LAB EXAM
# =====================================================


# =====================================================
# PROBLEM 1: GROWTH OF BACTERIA IN A CULTURE
# =====================================================


# STEP 1: Define ln(v) using series (20 terms)

def ln(v):

    # Calculate ln(2)
    u = 1 / 3
    ln2 = 0
    power = u

    for i in range(20):
        ln2 += 2 * power / (2 * i + 1)
        power *= u * u

    # Range reduction
    m = v
    k = 0

    while m >= 2:
        m = m / 2
        k += 1

    while m < 1:
        m = m * 2
        k -= 1

    # Calculate ln(m)
    u = (m - 1) / (m + 1)

    result = 0
    power = u

    for i in range(20):
        result += 2 * power / (2 * i + 1)
        power *= u * u

    return k * ln2 + result


# STEP 2: Define exponential e^x using series (20 terms)

def exp(x):

    result = 1
    term = 1

    for i in range(1, 20):
        term = term * x / i
        result += term

    return result


# STEP 3: Manually input the data

x = [1, 2, 3, 4, 5]
y = [12, 18, 27, 41, 61]


# STEP 4: Linearize the model
# Original model: y = a * e^(bx)
# Linear model: Y = A + bx
# Where Y = ln(y), A = ln(a)

Y = []

for i in range(len(y)):
    Y.append(ln(y[i]))


# STEP 5: Print the linearized table

print("\n========== PROBLEM 1 ==========")

print("\nLinearized Data Table")
print("x\t y\t Y=ln(y)")

for i in range(len(x)):
    print(x[i], "\t", y[i], "\t", Y[i])


# STEP 6: Calculate summations for Least Squares

n = len(x)

sum_x = 0
sum_y = 0
sum_xy = 0
sum_x2 = 0

for i in range(n):

    sum_x += x[i]
    sum_y += Y[i]
    sum_xy += x[i] * Y[i]
    sum_x2 += x[i] * x[i]


# STEP 7: Calculate slope b

b = (n * sum_xy - sum_x * sum_y) / (
    n * sum_x2 - sum_x * sum_x
)


# STEP 8: Calculate intercept A

A = (sum_y - b * sum_x) / n


# STEP 9: Calculate a = e^A

a = exp(A)


# STEP 10: Print a, b and A

print("\nLeast Squares Results")

print("A =", A)
print("b =", b)
print("a =", a)


# STEP 11: Print fitted equation

print("\nFitted Equation:")
print("y =", a, "* e^(", b, "* x)")


# STEP 12: Estimate bacteria count at x = 7

x7 = 7

y7 = a * exp(b * x7)

print("\nBacteria count at 7 hours =", y7, "thousand")


# STEP 13: Find time when bacteria count reaches 200

target = 200

time = (ln(target) - A) / b

print("Time to reach 200 thousand =", time, "hours")



# =====================================================
# PROBLEM 2: SAVINGS ACCOUNT WITH GROWING DEPOSITS
# =====================================================


# STEP 1: Define the differential equation
# dB/dt = 0.05B + 100t

def f(t, B):

    return 0.05 * B + 100 * t


# STEP 2: Define Euler's method

def euler(f, t0, B0, h, n):

    t_values = [t0]
    B_values = [B0]

    t = t0
    B = B0

    for i in range(n):

        # Euler formula
        B = B + h * f(t, B)

        # Update time
        t = t + h

        # Store new values
        t_values.append(t)
        B_values.append(B)

    return t_values, B_values


# STEP 3: Manually input initial values

t0 = 0
B0 = 2000
h = 0.5
n = 4


# STEP 4: Call Euler function

t_values, B_values = euler(f, t0, B0, h, n)


# STEP 5: Print Euler table

print("\n========== PROBLEM 2 ==========")

print("\nEuler Method Table")

print("Time\t Balance")

for i in range(len(t_values)):

    print(t_values[i], "\t", B_values[i])


# STEP 6: Print required balance values

print("\nB(0.5) =", B_values[1])

print("B(2.0) =", B_values[4])


# STEP 7: Calculate exact solution at t = 2

# Exact formula:
# B(t) = 42000 * e^(0.05t) - 2000t - 40000

exact = 42000 * exp(0.05 * 2) - 2000 * 2 - 40000


# STEP 8: Get Euler approximate value

approx = B_values[4]


# STEP 9: Calculate percentage error

error = abs(exact - approx) / abs(exact) * 100


# STEP 10: Print exact value and percentage error

print("\nExact B(2) =", exact)

print("Euler B(2) =", approx)

print("Percentage Error =", error, "%")


# STEP 11: Check underestimation or overestimation

if approx < exact:

    print("Euler underestimates the actual balance.")

elif approx > exact:

    print("Euler overestimates the actual balance.")

else:

    print("Euler gives the exact balance.")


# =====================================================
# END OF PROGRAM
# =====================================================
