create database faang_sql;
go
use faang_sql;
go
create table customer_orders
(
order_id int,
customer_name varchar(50),
city varchar(50)
) 
go
insert into customer_orders
(
order_id,
customer_name,
city
)
values
(1,'Surya','Bangalore'),
(2,'Surya','Hyderabad'),
(3,'Lucky','Hyderabad'),
(4,'Kiran','California'),
(5,'Sudha','Vizag'),
(6,'Sandy','Hyderabad'),
(7,'Lucky','Vizag'),
(8,'Sandy','Hyderabad')
go

