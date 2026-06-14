orders = [
    ["ORD001", "CUST001", "Hyderabad", 2500, "SUCCESS"],
    ["ORD002", "CUST002", "Bangalore", 1800, "FAILED"],
    ["ORD003", "CUST001", "Hyderabad", 3200, "SUCCESS"],
    ["ORD004", "CUST003", "Chennai", 4500, "SUCCESS"],
    ["ORD005", "CUST004", "Pune", 1200, "FAILED"],
    ["ORD006", "CUST002", "Bangalore", 2700, "SUCCESS"],
    ["ORD007", "CUST005", "Delhi", 6000, "SUCCESS"],
    ["ORD008", "CUST003", "Chennai", 900, "FAILED"],
    ["ORD009", "CUST006", "Hyderabad", 1500, "SUCCESS"],
    ["ORD010", "CUST001", "Hyderabad", 4000, "SUCCESS"]
]

print("Print each order list one by one.")
for order in orders:print(order)
print("Print only order IDs")
for order in orders:print(order[0])
print("Print order ID and amount")
for order in orders:print(order[0],order[3])
print("Filter only SUCCESS orders")
success_orders=[order[0] for order in orders if order[-1]=="SUCCESS"]
for i in success_orders:print(i)
print("Filter only FAILED orders")
failed_orders=[order[0] for order in orders if order[-1]!="SUCCESS"]
for i in failed_orders:print(i)
print("Get only high-value orders")
print(list(map(lambda o:o[0],filter(lambda x:x[3]>=3000,orders))))
print("Get Hyderabad orders")
print(list(map(lambda o:(o[0],o[2]),filter(lambda x:x[2]=="Hyderabad",orders))))
print("Extract only amounts into a new list")
amounts=[order[3] for order in orders]
print(amounts)
print("Find total SUCCESS amount")
print("without sum")
success_amount=0
for order in orders:
        if order[-1]=="SUCCESS":
                success_amount+=order[3]
print(f"success amount: {success_amount}")
print("with sum")
print(sum([order[3] for order in orders if order[-1]=="SUCCESS"]))
print("Find maximum order amount")
max_amount=orders[1][3]
for order in orders[1:]:
        if order[3]>max_amount:
                max_amount=order[3]
print(f"max amount:{max_amount}")
print("Find order with maximum amount")
max_amount=orders[1][3]
l1=orders[0][3]
for order in orders[1:]:
        if order[3]>max_amount:
                max_amount=order[3]
                l1=order
print(l1)
print("Create list of customer IDs")
customers=[order[1] for order in orders]
print(customers)
print("Create unique customer list using list only")
unique_customers=[]
for order in orders:
        if order[1] not in unique_customers:
                unique_customers.append(order[1])
print(unique_customers)
