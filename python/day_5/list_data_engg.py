orders = [
    ["ORD001", "CUST001", "Hyderabad", 2500, "SUCCESS"],
    ["ORD002", "CUST002", "Bangalore", 1800, "FAILED"],
    ["ORD003", "CUST001", "Hyderabad", 3200, "SUCCESS"],
    ["ORD003", "CUST001", "Hyderabad", 3200, "SUCCESS"],
    ["ORD004", "", "Chennai", 4500, "SUCCESS"],
    ["ORD005", "CUST004", "Pune", -1200, "FAILED"],
    ["ORD006", "CUST002", "Bangalore", 2700, "PENDING"],
    ["ORD007", "CUST005", "Delhi", 6000, "SUCCESS"],
    ["ORD008", "CUST003", "Chennai", 900, "FAILED"]
]

valid_orders = []
rejected_orders = []
duplicate_orders = []
seen_order_ids = []

for order in orders:
	if order[0] in seen_order_ids:
		duplicate_orders.append(order)
		continue
	else:
		seen_order_ids.append(order[0])
	if  order[3]<0 or len(order[1])==0 or (order[-1] not in ["SUCCESS","FAILED"]):
		rejected_orders.append(order)
		continue
	valid_orders.append(order)
		
print(f"valid_orders:{valid_orders} \n")
print(f"rejected_orders:{rejected_orders} \n")
print(f"duplicate_orders:{duplicate_orders} \n")
print(f"seen_order_ids:{seen_order_ids}")
