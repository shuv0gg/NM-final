Problem 2: Drug Infusion in a Patient
Part (a), (b), and (c) – Complete code with manual input
Here we will manually enter:
- Initial time t
- Initial concentration C
- Step size h
- Final time
- Therapeutic level


# Differential equation
def f(t, C):
    return 8 - 0.5*C

# RK4 function
def rk4_step(f, t, C, h):

    k1 = h*f(t, C)
    k2 = h*f(t+h/2, C+k1/2)
    k3 = h*f(t+h/2, C+k2/2)
    k4 = h*f(t+h, C+k3)

    C_new = C + (k1+2*k2+2*k3+k4)/6

    return k1, k2, k3, k4, C_new


# Take input manually
t = float(input("Enter initial time: "))
C = float(input("Enter initial concentration: "))
h = float(input("Enter step size: "))
end = float(input("Enter final time: "))

# First step
k1, k2, k3, k4, C_new = rk4_step(f, t, C, h)

print("\nFirst Step:")
print("k1 =", k1)
print("k2 =", k2)
print("k3 =", k3)
print("k4 =", k4)
print("C(new) =", C_new)

# Table calculation
print("\nTime       Concentration")
print(t, "       ", C)

while t < end:
    k1, k2, k3, k4, C_new = rk4_step(f, t, C, h)

    C = C_new
    t = t + h

    print(t, "       ", C)

# Exact solution and error
# Exact solution: C(t) = 16(1 - e^(-0.5t))
# Approximate e using its numerical value
exact = 16*(1 - 2.718281828459045**(-0.5*t))

error = abs(exact-C)

print("\nExact Value =", exact)
print("Numerical Value =", C)
print("Absolute Error =", error)

# Therapeutic level
therapeutic = float(input("\nEnter therapeutic level: "))

if C >= therapeutic:
    print("Therapeutic level reached")
else:
    print("Therapeutic level not reached")

