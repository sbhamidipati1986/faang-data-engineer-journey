INSERT INTO employees
SELECT
    generate_series(4,10003),
    'Employee_' || generate_series(4,10003),
    floor(random()*100000)+50000;

