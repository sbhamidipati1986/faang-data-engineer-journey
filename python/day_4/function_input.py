from function_high_value import high_value_orders
import ast
l1=input("enter orders")
threshold=int(input("enter threshold"))
d1=ast.literal_eval(l1)
print(high_value_orders(d1,threshold))
