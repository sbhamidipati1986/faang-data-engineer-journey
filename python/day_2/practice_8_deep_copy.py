import copy
a=[[1,2],[3,4]]
b=copy.deepcopy(a)
a[0][0]=99
print(f"a is {a}",f"b is {b}")

