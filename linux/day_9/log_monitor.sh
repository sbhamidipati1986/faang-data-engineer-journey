#!/bin/bash
BASE=~/faang/linux/day_9/shell_day9_data/logs

for file in $(find "$BASE" -type f -name '*.log')
do
	error_count=$(grep -i -c "ERROR"  "$file")
	warn_count=$(grep -i -c "WARN" "$file")
	echo "ERRORS in $file:$error_count"
	echo "warns in $file:$warn_count"
	if [ $error_count -gt 0 ]
	then
		echo "Error found: Action required"
	else
		echo "Status:OK"
	fi

done
