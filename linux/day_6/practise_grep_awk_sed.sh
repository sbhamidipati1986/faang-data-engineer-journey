echo '1. Show all lines that contain ERROR.'

grep -i 'Error' app.log

echo '2. Count how many ERROR lines are present.'

grep -c -i 'error' app.log

echo '3. Show all lines except DEBUG lines.'

grep -i -v 'debug' app.log

echo '4. Show line numbers for WARN lines.'

grep -i -n 'WARN' app.log

echo '5. Replace ERROR with FAILED in the output only.'

sed 's/ERROR/FAILED/g' app.log

echo '6. Print only the 5th line from app.log.'

sed -n '5P' app.log

echo '7. Print lines 3 to 7 from app.log.'

sed -n '3,7P' app.log

echo '8. Delete all DEBUG lines from output only.'

sed '/DEBUG/d' app.log

echo '9. Search for "error" without caring about uppercase/lowercase.'

grep -i 'Error' app.log

echo '10. Replace "Kafka" with "RabbitMQ" in output only.'

sed 's/Kafka/RabbitMQ/g' app.log

echo '11. Print only order_id and status.'

awk -F, 'NR>1 {print $1,$5}' orders.csv

echo '12. Print only customer and amount.'

awk -F, 'NR>1 {print $2,$4}' orders.csv

echo '13. Show only FAILED orders.'

awk -F, 'NR>1 && $5=="FAILED"' orders.csv

echo  '14. Show only SUCCESS orders.'

awk -F, 'NR>1 && $5=="SUCCESS"' orders.csv

echo '15. Show only Hyderabad orders.'

awk -F, 'NR>1 && $3=="Hyderabad"' orders.csv

echo '16. Show orders where amount is greater than 3000.'

awk -F, 'NR>1 && $4>3000' orders.csv

echo  '17. Count how many FAILED orders are present.'

awk -F, 'NR>1 && $5=="FAILED" {count++} END {print count}' orders.csv

echo '18. Find total amount of all orders.'

awk -F, 'NR>1 {t+=$4} END {print t}' orders.csv

echo '19. Replace Hyderabad with HYD in output only.'

sed 's/Hyderabad/HYD/g' orders.csv

echo '20. Print only rows 2 to 4 from orders.csv.'

awk -F, 'NR>=2 && NR<5' orders.csv

echo '21. From app.log, show all lines except INFO lines.'

grep -i -v "info" app.log

echo '22. From app.log, count how many WARN lines are present.'

grep -i -c "warn" app.log

echo '23. From app.log, replace DEBUG with TRACE in output only.'

sed 's/debug/trace/gI' app.log

echo '24. From orders.csv, print orders where status is SUCCESS and amount > 4000.'

awk -F, 'BEGIN{IGNORECASE=1} NR>1 && $4>4000 && $5=="SUCCESS"' orders.csv

echo '25. From orders.csv, print only city names.'

awk -F, 'NR>1 {print $3}' orders.csv

echo '26. From orders.csv, count Hyderabad orders.'

awk -F, 'BEGIN{IGNORECASE=1} NR>1 && $3=="hyderabad" {count++} END {print count}' orders.csv

echo '27. From orders.csv, find total amount for SUCCESS orders only.'

awk -F, 'BEGIN{IGNORECASE=1} NR>1 && $5=="success" {total+=$4} END {print total}' orders.csv

echo '28. From app.log, print only first 3 lines.'

sed -n "1,3P" app.log

echo '29. From orders.csv, remove the header from output.'

awk -F, 'NR>1' orders.csv

echo '30. From app.log, replace all spaces with underscores in output only.'
sed 's/ /_/g' app.log
