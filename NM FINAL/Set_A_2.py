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
