#!/bin/bash
echo "Print all files in shell_day9_data"
find  . -type f 
echo "Print only .csv files."
find . -type f -name "*.csv"
echo "Print only .log files."
find . -type f -name "*.log"
echo "Print only .sh files."
find . -type f -name "*.sh"
echo "Count total files."
count=0
for file in $(find  . -type f)
do
	count=$((count+1))
done
echo "Total_files:$count"
echo "Count total directories."
count=0
for file in $(find  . -type d)
do
        count=$((count+1))
done
echo "Total_dir:$count"
echo "Find all empty files/directories."
find .  -empty
echo "Print log files containing ERROR."
for file in $(find  . -type f -name "*.log")
do
        cnt=$(grep -i -c "error" "$file")
	if [ $cnt -gt 0 ]
	then
		echo "$file contains error"
	fi
done
echo "Count total ERROR messages across all logs."
count=0
cnt=0
for file in $(find  . -type f -name "*.log")
do
        cnt=$(grep -i -c "error" "$file")
	count=$((count+cnt))
done
echo "Total_errors:$count"
echo "Count total WARN messages across all logs."
count=0
cnt=0
for file in $(find  . -type f)
do
        cnt=$(grep -i -c "warn" "$file")
        count=$((count+cnt))
done
echo "Total_warnings:$count"
echo "Print the filename having the most ERRORs."
grep -R -c "ERROR" ~/faang/linux/day_9/shell_day9_data/logs \
| sort -t: -k2 -nr \
| head -1
echo "Print only log files with zero errors."
for file in $(find  . -type f -name "*.log")
do
        cnt=$(grep -i -c "error" "$file")
        if [ $cnt -eq 0 ]
        then
                echo "$file with no error"
        fi
done
echo "Generate a report"
error_count=0
warn_count=0
for file in $(find  . -type f -name "*.log")
do
        error_count=$(grep -i -c "error" "$file")
        warn_count=$(grep -i -c "warn" "$file")
	status="ok"
	if [ $error_count -gt 0 ]
	then
		status="Action_required"
	fi
	echo "$file | $error_count | $warn_count | $status"
done
