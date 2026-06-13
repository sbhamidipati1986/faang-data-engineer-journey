Day 4 Python Notes
Date: 2026-06-13

Topics Practiced:
- Python functions
- Importing functions from another file
- List of dictionaries
- filter()
- lambda
- Dictionary aggregation
- .get() method
- ast.literal_eval()
- if __name__ == "__main__"


1. Python Modules and Imports

A Python file is called a module.

Example:
function_high_value.py

This file can store reusable functions.
Another file can import and use those functions.

Folder structure used:

~/faang/python/day_4/
    function_high_value.py
    function_input.py
    function_total_sales.py

Both files must be in the same folder for simple import to work.


2. Import Syntax

from function_high_value import high_value_orders

Meaning:
From function_high_value.py, import the function high_value_orders.

Do not write:

import high_value_orders

unless there is a file named:

high_value_orders.py


3. High Value Orders Function

File:
function_high_value.py

Function:

def high_value_orders(orders, threshold):
    return list(filter(lambda x: x["amount"] >= threshold, orders))

Input:

orders = [
    {"order_id": 1, "customer": "A", "amount": 1000},
    {"order_id": 2, "customer": "B", "amount": 1500},
    {"order_id": 3, "customer": "A", "amount": 2000},
    {"order_id": 4, "customer": "C", "amount": 700},
    {"order_id": 5, "customer": "B", "amount": 3000},
]

threshold = 1500

Expected Output:

[
    {"order_id": 2, "customer": "B", "amount": 1500},
    {"order_id": 3, "customer": "A", "amount": 2000},
    {"order_id": 5, "customer": "B", "amount": 3000}
]


4. filter() and lambda

Code:

filter(lambda x: x["amount"] >= threshold, orders)

Meaning:

For each order in orders:
- Check whether amount >= threshold
- If true, keep that order
- If false, remove that order

Why list() is used:

filter() returns a filter object.

To see the result as a list:

list(filter(...))


5. Taking Input and Converting It

File:
function_input.py

Code idea:

from function_high_value import high_value_orders
import ast

l1 = input("enter orders")
threshold = int(input("enter threshold"))

orders = ast.literal_eval(l1)

print(high_value_orders(orders, threshold))


6. input() returns string

This line:

l1 = input("enter orders")

always returns a string.

Even if we enter:

[{"order_id": 1, "customer": "A", "amount": 1000}]

Python first treats it as text.


7. ast.literal_eval()

Purpose:

ast.literal_eval(l1)

converts a string representation of a Python object into a real Python object.

Example:

l1 = '[{"order_id": 1, "customer": "A", "amount": 1000}]'
orders = ast.literal_eval(l1)

Now orders becomes a real list of dictionaries.

Important:

Use:
ast.literal_eval()

Do not use:
eval()

eval() can execute dangerous code.

ast.literal_eval() is safer because it only accepts Python literals like:
- list
- dict
- tuple
- string
- number
- boolean
- None


8. Total Sales by Customer

Function:

def total_sales_by_customer(orders):
    cust = {}

    for order in orders:
        cust[order["customer"]] = cust.get(order["customer"], 0) + order["amount"]

    return cust

Expected Output:

{'A': 3000, 'B': 4500, 'C': 700}


9. Dictionary Aggregation

Key line:

cust[order["customer"]] = cust.get(order["customer"], 0) + order["amount"]

Meaning:

For each order:
- Take customer name
- Check current total for that customer
- If customer is not present, use 0
- Add current order amount
- Store updated total


10. .get() Method

Syntax:

dictionary.get(key, default_value)

Example:

cust.get("A", 0)

Meaning:
- If "A" exists in cust, return its value
- If "A" does not exist, return 0

Why it is useful:

Without .get():

if customer not in cust:
    cust[customer] = 0

cust[customer] = cust[customer] + amount

With .get():

cust[customer] = cust.get(customer, 0) + amount

Cleaner and shorter.


11. Python Aggregation vs SQL Aggregation

Python:

cust[order["customer"]] = cust.get(order["customer"], 0) + order["amount"]

SQL:

SELECT customer, SUM(amount)
FROM orders
GROUP BY customer;

PySpark:

df.groupBy("customer").sum("amount")

Same idea:
Group by customer, add amount, return total per customer.


12. __name__ == "__main__"

Code:

if __name__ == "__main__":
    print(total_sales_by_customer(orders))

Meaning:

Run this block only when the file is executed directly.

Example:

python3 function_total_sales.py

Then the print statement runs.

But if the file is imported into another file:

from function_total_sales import total_sales_by_customer

then the print statement will not run automatically.


13. Day 4 Python Summary

Today I learned:

Function = reusable block of code
Module = Python file
Import = bring function from another file
List of dictionaries = common structure for records
filter = selects matching records
lambda = small anonymous function
dict.get = safe way to read existing value
ast.literal_eval = safely converts string to Python object
__name__ == "__main__" = controls direct execution vs import behavior


14. Interview Explanation

Question:
How do you aggregate a list of orders by customer in Python?

Answer:
I use a dictionary where the customer is the key and total sales is the value.
I loop through each order, read the customer and amount, and update the dictionary using .get(customer, 0) to handle first-time customers.

Example:

cust[customer] = cust.get(customer, 0) + amount

This is similar to SQL GROUP BY customer SUM(amount).


15. Completion

[x] Created reusable function
[x] Imported function from another file
[x] Used filter and lambda
[x] Used ast.literal_eval
[x] Built total sales aggregation
[x] Used dictionary .get()
[x] Practiced __name__ == "__main__"
