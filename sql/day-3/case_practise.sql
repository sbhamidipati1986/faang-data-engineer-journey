set nocount on;
go
select *,case when salary<30000 then 'low' when salary>60000 then 'high' else 'medium'  end as category into #temp from emp;
go
select category,count(1) as categorical_count from #temp
group by category
go
select 'high',count(1) as high_sal_count from #temp
where  category='high'
go
select 'low',count(1) as low_sal_count from #temp
where  category='low'
go
--Don't know how the table and records in it

