use faang_sql
go
set nocount on;
go
--Display all cities from the table.
select city from customer_orders;
go
--Display only unique cities.
select distinct city from customer_orders;
go
--Count the total number of rows.
select count(1) no_of_orders from customer_orders;
go
--Count the number of unique cities
select count(distinct city) city_names from customer_orders;
go
--Find how many customers belong to each city.
select city,count(1) as no_of_customers from customer_orders
group by city;
go

