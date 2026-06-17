employee={
"id":101,
"name":"Surya",
"role":"Data Engineer",
"city":"Hyderabad"
}

print(employee["id"],
employee["name"],
employee["role"],
employee["city"])

employee["salary"]=1000000
employee["role"]="Senior Data Engineer"

print(employee)
del employee["city"]
print(employee)

order = {
    "order_id": "O1",
    "amount": 1000,
    "status": "SUCCESS"
}

print(order["order_id"],order["amount"],order.get("customer_id","UNKNOWN"))

orders = [
    {"order_id": "O1", "status": "SUCCESS"},
    {"order_id": "O2", "status": "FAILED"},
    {"order_id": "O3", "status": "SUCCESS"},
    {"order_id": "O4", "status": "PENDING"},
    {"order_id": "O5", "status": "FAILED"},
    {"order_id": "O6", "status": "SUCCESS"}
]
result={}
for order in orders:
	result[order["status"]]=result.get(order["status"],0)+1

print(result)

orders = [
    {"order_id": "O1", "customer_id": 1},
    {"order_id": "O2", "customer_id": 2},
    {"order_id": "O3", "customer_id": 1},
    {"order_id": "O4", "customer_id": 3},
    {"order_id": "O5", "customer_id": 2},
    {"order_id": "O6", "customer_id": 1}
]

result={}
for order in orders:
	result[order["customer_id"]]=result.get(order["customer_id"],0)+1

print(result)

orders = [
    {"order_id": "O1"},
    {"order_id": "O2"},
    {"order_id": "O3"},
    {"order_id": "O2"},
    {"order_id": "O4"},
    {"order_id": "O1"}
]

l1=set()
s1=set()

for order in orders:
	if order["order_id"] in s1:
		l1.add(order["order_id"])
		continue
	s1.add(order["order_id"])


print(l1)

customers = {
    1: "Amit",
    2: "Neha",
    3: "John"
}
id=int(input("Enter id in in integer value:"))
print("\n")
print(customers.get(id,"Unknown"))

customers = [
    {"customer_id": 1, "name": "Amit", "city": "Hyderabad"},
    {"customer_id": 2, "name": "Neha", "city": "Bangalore"},
    {"customer_id": 3, "name": "John", "city": "Mumbai"}
]

orders = [
    {"order_id": "O1", "customer_id": 1, "amount": 1000},
    {"order_id": "O2", "customer_id": 2, "amount": 2000},
    {"order_id": "O3", "customer_id": 1, "amount": 1500},
    {"order_id": "O4", "customer_id": 4, "amount": 500}
]
customer_lookup={}
for  id in customers:
	customer_lookup[id["customer_id"]]=id

print(customer_lookup)
l2=[]
for order in orders:
        o1={"order_id":order["order_id"]}
        d2=(customer_lookup.get(order["customer_id"],{"customer_id":order["customer_id"],'customer_name': None, 'city': None}))
        a={"amount":order["amount"]}
        o1.update(d2)
        o1.update(a)
        l2.append(o1)
print(l2)
