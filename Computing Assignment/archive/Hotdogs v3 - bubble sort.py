vendors = []

# read the text file
with open("Hotdogs.txt", "r") as file:
    for line in file:
        if line.strip() == "":
            continue   # skip empty lines
        data = line.strip().split(",")
        vendors.append(data)

# bubble sort
n = len(vendors)
for i in range(n):
    for j in range (n - 1):
        if vendors[j] > vendors[j + 1]:
            vendors[j], vendors[j + 1] = vendors[j + 1], vendors[j]

for row in vendors:
    print(','.join(row))

