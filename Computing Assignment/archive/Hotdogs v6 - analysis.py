vendors = []

# Read the text file
with open("Hotdogs.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")  
        vendors.append(data)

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
