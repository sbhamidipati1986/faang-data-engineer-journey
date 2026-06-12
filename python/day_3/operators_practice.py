employees = [
    {"emp_id": 101, "name": "Surya", "department": "IT", "salary": 25000, "city": "Hyderabad", "experience": 2},
    {"emp_id": 102, "name": "Ravi", "department": "HR", "salary": 45000, "city": "Bangalore", "experience": 5},
    {"emp_id": 103, "name": "Lucky", "department": "IT", "salary": 65000, "city": "Hyderabad", "experience": 8},
    {"emp_id": 104, "name": "Kiran", "department": "Finance", "salary": 55000, "city": "Vizag", "experience": 6},
    {"emp_id": 105, "name": "Sudha", "department": "IT", "salary": 85000, "city": "Hyderabad", "experience": 12},
    {"emp_id": 106, "name": "Sandy", "department": "Sales", "salary": 30000, "city": "Chennai", "experience": 3},
    {"emp_id": 107, "name": "John", "department": "Finance", "salary": 72000, "city": "Bangalore", "experience": 9},
    {"emp_id": 108, "name": "Mary", "department": "HR", "salary": 28000, "city": "Vizag", "experience": 1}
]

print("Count total employees.")
print(len(employees))

print("Find employees with salary > 50000.")
print(list(filter(lambda x: x["salary"]>50000,employees)))

print("Find employees with salary between 30000 and 70000.")
print(list(filter(lambda x: x["salary"]>=30000 and x["salary"]<=70000 ,employees)))
	
print("Find employees from Hyderabad")
print(list(filter(lambda x: x["city"]=="Hyderabad" ,employees)))

print("Find employees from Hyderabad AND IT.")
print(list(filter(lambda x: x["city"]=="Hyderabad" and x["department"]=="IT" ,employees)))

print("Find employees from Hyderabad OR Bangalore.")
print(list(filter(lambda x: x["city"]=="Hyderabad" or x["city"]=="Bangalore" ,employees)))

print("Check whether Marketing exists in departments.")
print(len(list(filter(lambda x: x["department"]=="Marketing" ,employees)))>0)

print("Increase every salary by 10%.")
print(list(map(lambda x: {**x,"salary":int(x["salary"]*1.1)},employees)))

print("Calculate annual salary for each employee.")
print(list(map(lambda x: {**x,"annual_salary":int(x["salary"]*12)},employees)))

print("Find employees whose experience is greater than 5 years.")
print(list(filter(lambda x: x["experience"]>5,employees)))
