use sql_learning;
go

select * from  dbo.employee;
go
select id,name,salary from dbo.employee;
go
select name,salary from dbo.employee 
where salary >5000;
go
select name,salary from dbo.employee
where salary=(select max(salary) from dbo.employee)
union all
select name,salary from dbo.employee
where salary=(select min(salary) from dbo.employee)
go
select  min(salary) as min_salary,max(salary) as max_salary from dbo.employee;
go
select id,name,salary from dbo.employee
order by salary;
go
select distinct salary from dbo.employee;
go
select sum(salary) as total_cost from employee;
go
select avg(salary) as avg_salary from employee;
go
select count(1) as total_emp from employee;
go


