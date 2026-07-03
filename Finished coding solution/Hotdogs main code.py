vendors = []

# Read the text file
with open("Hotdogs.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")
        vendors.append(data)

# Bubble sort
n = len(vendors)
for i in range(n):
    for j in range(n - 1):
        if vendors[j] > vendors[j + 1]:
            vendors[j], vendors[j + 1] = vendors[j + 1]

# Binary search for first occurrence of vendor ID
def binary_search_vendor(arr, target):
    low = 0
    high = len(arr) - 1
    result = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid][0] == target:
            result = mid
            high = mid - 1
        elif arr[mid][0] < target:
            low = mid + 1
        else: high = mid - 1

    return result

# Get all rows for that vendor
def get_vendor_records(arr, start_index, vendor_id):
    records = []
    i = start_index

    while i < len(arr) and arr[i][0] == vendor_id:
        records.append(arr[i])
        i += 1

    return records

# Search by date
def binary_search_date(records, target_date):
    low = 0
    high = len(records) - 1

    while low <= high:
        mid = (low + high) // 2

        if records[mid][2] == target_date:
            return records[mid]
        elif records[mid][2] < target_date:
            low = mid + 1
        else:
            high = mid - 1

    return None

# Ask user for vendor ID to search
search_id = input("Enter Vendor ID to search: ")

# Search for vendor ID
index = binary_search_vendor(vendors, search_id)

# Check if vendor ID was found
if index == -1:
    print("Vendor ID not found")
else:
    print("Vendor ID found")

    # Get all records for the selected vendor
    vendor_records = get_vendor_records(vendors, index, search_id)

    # Ask user for date to search
    search_date = input("Enter date to search (yyyyww): ")

    # Search for record with matching date
    result = binary_search_date(vendor_records, search_date)

    # Display search result
    if result:
        print("Record found:", result)
    else:
        print("No record found for that date")

# Validation function 
def validate_data(vendor_data):
    valid_vendors = []
    for data in vendor_data:
        vendor_id, vendor_name, year_week, vegan_hotdogs, meat_hotdogs, onions, ketchup = data
        
        # Vendor ID validation
        if not (vendor_id.isupper() and len(vendor_id) == 6 and vendor_id[2] == '_'):
            continue
        
        # Vendor name validation
        if not (2 <= len(vendor_name) <= 25):
            continue
        
        # Year and Week validation
        try:
            year = int(year_week[:4])
            week = int(year_week[4:])
            if not (1 <= week <= 52):
                continue
        except:
            continue
        
        # Vegan hotdogs validation 
        if int(vegan_hotdogs) % 10 != 0:
            continue
        
        # Meat hotdogs validation 
        if int(meat_hotdogs) % 10 != 0:
            continue
        
        # Onions validation 
        try:
            if float(onions) % 0.5 != 0:
                continue
        except:
            continue
        
        # Ketchup validation 
        try:
            if not (1 <= int(ketchup) <= 4):
                continue
        except:
            continue
        
        # If all validations pass, add the vendor to valid vendors
        valid_vendors.append(data)
    
    return valid_vendors

# Analyze the data
def analyze_data(valid_vendors):
    vendor_data = {}
    
    for data in valid_vendors:
        vendor_id, vendor_name, year_week, vegan_hotdogs, meat_hotdogs, onions, ketchup = data
        vegan_hotdogs = int(vegan_hotdogs)
        meat_hotdogs = int(meat_hotdogs)
        onions = float(onions)
        ketchup = int(ketchup)
        
        if vendor_id not in vendor_data:
            vendor_data[vendor_id] = {
                "name": vendor_name,
                "total_vegan_hotdogs": 0,
                "total_meat_hotdogs": 0,
                "total_ketchup": 0,
                "total_onions": 0,
                "weeks": set()
            }
        
        # Update vendor data
        vendor_data[vendor_id]["total_vegan_hotdogs"] += vegan_hotdogs
        vendor_data[vendor_id]["total_meat_hotdogs"] += meat_hotdogs
        vendor_data[vendor_id]["total_ketchup"] += ketchup
        vendor_data[vendor_id]["total_onions"] += onions
        vendor_data[vendor_id]["weeks"].add(year_week)
    
    # Finding the most productive vendor
    most_productive_vendor = max(vendor_data.items(), key=lambda x: len(x[1]["weeks"]))
    
    # Finding the vendor with the least ketchup usage
    least_ketchup_vendor = min(vendor_data.items(), key=lambda x: x[1]["total_ketchup"])
    
    analysis = []
    analysis.append(f"Most Productive Vendor: {most_productive_vendor[1]['name']} ({most_productive_vendor[0]})")
    analysis.append(f"Total Weeks Worked: {len(most_productive_vendor[1]['weeks'])}")
    analysis.append(f"\nVendor with the Least Ketchup Usage: {least_ketchup_vendor[1]['name']} ({least_ketchup_vendor[0]})")
    analysis.append(f"Total Ketchup Used: {least_ketchup_vendor[1]['total_ketchup']} Litres")
    
    # Comparing vegan vs meat hotdogs supplied
    for vendor_id, vendor_info in vendor_data.items():
        analysis.append(f"\nVendor: {vendor_info['name']} ({vendor_id})")
        analysis.append(f"Total Vegan Hotdogs: {vendor_info['total_vegan_hotdogs']}")
        analysis.append(f"Total Meat Hotdogs: {vendor_info['total_meat_hotdogs']}")
        analysis.append(f"Vegan Hotdogs vs Meat Hotdogs: {vendor_info['total_vegan_hotdogs']} : {vendor_info['total_meat_hotdogs']}")
    
    return analysis

# Validate the data
valid_vendors = validate_data(vendors)

# Analyze the valid data
analysis = analyze_data(valid_vendors)

# Write the analysis to a file
def write_analysis_to_file(analysis):
    with open("Hotdogs_Analysis.txt", "w") as file:
        for line in analysis:
            file.write(line + "\n")

write_analysis_to_file(analysis)

print("Analysis written to Hotdogs_Analysis.txt")
