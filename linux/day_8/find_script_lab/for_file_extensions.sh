#!/bin/bash

dir_path=$1

if [ $# -eq 0 ]
then
	echo "please provide the directory path:"
fi

if [ ! -d $dir_path ]
then
	echo "path doesn't exist"
fi

echo $dir_path

for i in csv parquet json
do
	find "$dir_path" -type f -name "*.$i" 	
	echo "found $i extension files"
	echo ""
done
