echo 'Print only order IDs.'
awk -F, 'NR > 1 {print $1}' orders.csv
echo 'Print order ID and status.'
awk -F, 'NR > 1 {print $1,$5}' orders.csv
echo 'Print only SUCCESS orders'
awk -F, 'NR > 1 && $5=="SUCCESS"' orders.csv
echo 'Print only orders where amount > 3000.'
awk -F, 'NR > 1 && $4>3000' orders.csv
echo 'Print only Hyderabad orders.'
awk -F, 'NR > 1 && $3=="Hyderabad"' orders.csv
echo 'Count FAILED orders.'
awk -F, 'NR > 1 && $5=="FAILED" {count++} END {print count}' orders.csv
echo 'Find total amount of all orders.'
awk -F, 'NR > 1 {total+=$4} END {print total}' orders.csv
echo 'Find total amount of SUCCESS orders.'
awk -F,  'NR > 1 && $5=="SUCCESS" {total += $4} END {print total}' orders.csv
echo 'Print orders whose status is not SUCCESS or FAILED.'
awk -F, 'NR > 1 &&  $5!="SUCCESS" &&  $5!="FAILED" ' orders.csv
echo 'Create audit summary:'
awk -F, 'NR > 1 {count++; total += $4} END {print "Total Orders:", count; print "Total Amount:", total}' orders.csv
