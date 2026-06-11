def shard(customer):
	return customer%3+1

if __name__=="__main__":
	for i in range(1,21):
		print(f"customer data {i} stored in {shard(i)}")

