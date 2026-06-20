#!/bin/bash
	echo "Find all .log files"
find . -type f -name '*.log'

echo "Print filename."
for file in  $(find ~/faang/linux/day_9/ -type f)
do
	echo "$file"
done

echo  "Print file size."
find ~/faang/linux/day_9/ -type f -printf "%p : %s bytes\n"


echo "Count total log files."
echo "Print filename."
count=0
for file in  $(find ~/faang/linux/day_9/ -type f -name '*.log')
do
	 echo $file
         count=$((count+1))
done
echo $count

echo 'Print "ERROR FOUND" if file contains ERROR.'
for file in  $(find ~/faang/linux/day_9/ -type f )
do
	if grep -q -i "ERROR" "$file"
	then
		echo "$file:Error found"
	fi
done
