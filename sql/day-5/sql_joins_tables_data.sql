set nocount on;
go
use sql_learning;
go
CREATE TABLE customers (
    customer_id INT,
    customer_name VARCHAR(50),
    city VARCHAR(50)
);
go
CREATE TABLE orders (
    order_id INT,
    customer_id INT,
    order_amount INT,
    order_date DATE
);
go

INSERT INTO customers VALUES
(1, 'Amit', 'Hyderabad'),
(2, 'Ravi', 'Bangalore'),
(3, 'Neha', 'Chennai'),
(4, 'Priya', 'Pune'),
(5, 'John', 'Delhi');
go
INSERT INTO orders VALUES
(101, 1, 5000, '2024-01-10'),
(102, 1, 3000, '2024-01-15'),
(103, 2, 7000, '2024-02-01'),
(104, 3, 2000, '2024-02-05'),
(105, 6, 9000, '2024-03-01');
go
