#!/bin/bash

dir_path=$1

echo "1. Accept folder path as argument"


if  [ $# -eq 0 ]
then
	echo "Provide directory path : $#"
	exit 1
else
	echo "Arguments provided:$1"
fi


echo "2. Check if directory exists"

if [ ! -d "$dir_path" ]
then
	echo "path doesn't exist $dir_path"
	exit 1
else
        echo "path exists: $(ls -l $dir_path)"
fi

echo "3. Find csv/json/parquet files"

find "$dir_path" -type f \( -iname "*.parquet" -o -iname "*.csv" -o -iname "*.json" \)

echo "4. Non-empty data files:"

find "$dir_path" -type f \( -iname "*.parquet" -o -iname "*.csv" -o -iname "*.json" \) ! -empty

echo "5. Find empty data files"

find "$dir_path" -type f \( -iname "*.parquet" -o -iname "*.csv" -o -iname "*.json" \) -empty

echo  "6. Empty data file count:"

find "$dir_path" -type f \( -iname "*.parquet" -o -iname "*.csv" -o -iname "*.json" \) -empty | wc -l

echo "7. Non-empty data files count:"

find "$dir_path" -type f \( -iname "*.parquet" -o -iname "*.csv" -o -iname "*.json" \) ! -empty | wc -l

echo "========== VALIDATION COMPLETED =========="
