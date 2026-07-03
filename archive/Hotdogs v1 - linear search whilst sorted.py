#################################################################################################################################

# V1 complete, Linear search implemented 04/04/26

#################################################################################################################################


vendors = []

# read the text file
with open("Hotdogs.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")
        vendors.append.(data)

# bubble sort
n = len(vendors)
for i in range(n):
    for k in range(n - 1):
        if vendors[j] > vendors[j + 1]:
            vendors[j], vendors[j + 1] = vendors[j+1], vendors[j]

# ask user for vendor ID
search_id = input("Enter Vendor ID to search: ")

# linear search vendor ID
found = False
for vendor in vendors:
    if vendor[0] == search_id:
        found = True

if found:
    print("Vendor found")

if not found:
    print("Vendor not found")

