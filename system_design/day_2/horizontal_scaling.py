from multiprocessing import Process
import time

def worker(worker_id):
	for i in range(5):
		print(f"Worker {worker_id} processing {i}")
		time.sleep(5)

p1=Process(target=worker,args=(1,))
p2=Process(target=worker,args=(2,))
p3=Process(target=worker,args=(3,))

if __name__ == "__main__":
	p1.start()
	p2.start()
	p3.start()

	p1.join()
	p2.join()
	p3.join()

