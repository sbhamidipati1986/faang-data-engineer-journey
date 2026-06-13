set nocount on;
go
use sql_learning;
go
print("Rank employees by total sales.")
go
select *,dense_rank() over (order by amount desc) as rank from sales;
go
print("Find each employee’s running total by date.")
go
select *,sum(amount) over (partition by employee_id  order by sale_date) as running_total from sales;
go
print("Find previous sale amount using LAG.")
go
select *,lag(amount) over (partition by employee_id  order by sale_date) as previous_sale from sales;
go
print("Find daily difference from previous sale.")
go
select *,
amount-coalesce(previous_sale,0) as difference from (
select *,lag(amount) over (partition by employee_id  order by sale_date) as previous_sale from sales) s;
go
print("Get latest sale per employee using ROW_NUMBER.")
go
with cte as(
select *,row_number() over (partition by employee_id  order by sale_date desc) as rn from sales
)
select * from cte where rn=1;
go
