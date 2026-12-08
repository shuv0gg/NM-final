
n = int(input("Enter odd number of data points: "))

if n < 5 or n % 2 == 0:
    print("Enter an odd number of at least 5")

else:
    x = []
    y = []

    for i in range(n):
        x.append(float(input("Enter x: ")))
        y.append(float(input("Enter y: ")))

    h = x[1]-x[0]

    # Difference table
    table = [y[:]]

    for i in range(1, n):
        previous = table[i-1]
        current = []

        for j in range(len(previous)-1):
            current.append(previous[j+1]-previous[j])

        table.append(current)

    m = n//2

    # First difference average
    d1 = (table[1][m-1]+table[1][m])/2

    # Third difference average
    d3 = (table[3][m-2]+table[3][m-1])/2

    derivative = (d1-d3/6)/h

    print("Stirling derivative =", derivative)
