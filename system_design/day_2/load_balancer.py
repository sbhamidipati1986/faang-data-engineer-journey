servers=["server1","server2","server3"]

counter=0

for i in range(5):
	server=counter%len(servers)
	print(f"request_{i} is processed on {servers[server]}")
	counter+=1

