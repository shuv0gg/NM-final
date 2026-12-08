
n = int(input("Enter number of data points: "))

x = []
y = []

for i in range(n):
    x.append(float(input("Enter x: ")))
    y.append(float(input("Enter y: ")))

table = [y[:]]

# Calculate difference table
for i in range(1, n):
    previous = table[i-1]
    current = []

    for j in range(len(previous)-1):
        current.append(previous[j+1]-previous[j])

    table.append(current)

print("\nDifference Table:")

for i in range(n):
    print("Order", i, ":", table[i])
