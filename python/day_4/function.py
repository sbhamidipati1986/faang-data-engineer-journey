orders = [
    {"order_id": 1, "customer": "A", "amount": 1000},
    {"order_id": 2, "customer": "B", "amount": 1500},
    {"order_id": 3, "customer": "A", "amount": 2000},
    {"order_id": 4, "customer": "C", "amount": 700},
    {"order_id": 5, "customer": "B", "amount": 3000},
]
def total_sale_customer(l):
	total_amount=0
	cust={}
	for i in l:
		cust[i["customer"]]=cust.get(i["customer"],0)+i["amount"]
	return cust
if __name__=="__main__":
	print(total_sale_customer(orders))


