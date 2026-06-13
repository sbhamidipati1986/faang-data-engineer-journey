set nocount on;
go
use sql_learning;
go
CREATE TABLE sales (
    id INT,
    employee_id INT,
    sale_date DATE,
    amount INT
);
go

INSERT INTO sales VALUES
(1, 101, '2026-06-01', 1000),
(2, 101, '2026-06-02', 1500),
(3, 101, '2026-06-03', 1200),
(4, 102, '2026-06-01', 2000),
(5, 102, '2026-06-02', 1800),
(6, 103, '2026-06-01', 900),
(7, 103, '2026-06-04', 2500);
go

