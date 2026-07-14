vendors = []

# read the text file
with open("Hotdogs.txt", "r") as file:
    for line in file:
        if line.strip() == "":
            continue  # skip empty lines
        data = line.strip().split(",")
        vendors.append(data)

# quick sort
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

vendors = quicksort(vendors)

for row in vendors:
    print(','.join(row))
