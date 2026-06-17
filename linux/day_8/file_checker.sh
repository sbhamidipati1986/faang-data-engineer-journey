#!/bin/bash

file_name=$1

echo "===== FILE CHECKER ====="
echo "Checking file: $file_name"

ls -l "$file_name"
