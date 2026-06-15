numbers = (10, 20, 30, 40, 50)
print("""full tuple
first element
last element
length""")
print(numbers,'\n',numbers[0],'\n',numbers[-1],'\n',len(numbers))
print("""first 3 elements
last 2 elements
index 1 to 3""")
print(numbers[0:4])
print(numbers[-2:])
print(numbers[1:4])
nums = (10, 20, 10, 30, 10, 40)
print("""how many times 10 appears
index of 30""")
print(nums.count(10))
print(nums.index(30))
print("Tuple unpacking")
person = ("Surya", 39, "Data Engineer")
name,age,role=person
print(name)
print(age)
print(role)
try:
	numbers[0] = 100
except Exception as e:
	print(e)
data = (1, 2, [10, 20])
data[2][0] = 99
print(data)
