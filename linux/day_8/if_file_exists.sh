#!/bin/bash/

file_name=$1

echo "============File Exists============"

res=$(find ~/  -type f -iname $file_name)

if [ -n "$res" ]
then 
	echo 'file exists'
	echo $res		
else
	echo 'file not exists'
fi
