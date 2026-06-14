set nocount on;
go
use sql_learning;
go
print 'Find customers who placed orders.';
go
select  c.customer_id,c.customer_name ,o.order_id, o.order_amount
from customers  c 
join orders o
on c.customer_id =o.customer_id 
go
print 'Find all customers and their orders, including customers with no orders.';
go
select  c.customer_id,c.customer_name ,o.order_id, o.order_amount
from customers  c 
left join orders o
on c.customer_id =o.customer_id
go
print'Find all orders and matching customer details.';
go
select  c.customer_id,c.customer_name ,o.order_id, o.order_amount
from customers  c
right join orders o
on c.customer_id =o.customer_id
go
print 'Show everything from both sides.'
go
select  c.customer_id,c.customer_name ,o.order_id, o.order_amount
from customers  c
full join orders o
on c.customer_id =o.customer_id
go
print 'Find customers who never placed any order.';
go
select  c.customer_id,c.customer_name ,o.order_id, o.order_amount
from customers  c
left join orders o
on c.customer_id =o.customer_id
where o.customer_id is null;
go
print '7.Find orders where customer does not exist.'
go
select  c.customer_id,c.customer_name ,o.order_id, o.order_amount
from customers  c
right join orders o
on c.customer_id =o.customer_id
where c.customer_id is null;
go
print 'where vs on'
print 'with where'
SELECT *
FROM customers c
LEFT JOIN orders o
ON c.customer_id = o.customer_id
WHERE o.order_amount > 4000;
go
print 'with when'
go
SELECT *
FROM customers c
LEFT JOIN orders o
ON c.customer_id = o.customer_id
AND o.order_amount > 4000;
go

