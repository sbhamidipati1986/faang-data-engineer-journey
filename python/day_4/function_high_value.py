def high_value_orders(orders, threshold):
	return list(filter(lambda x:x["amount"]>=threshold,orders))

