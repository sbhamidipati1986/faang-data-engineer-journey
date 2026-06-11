#!/bin/bash
echo "===== FILES & DIRECTORIES PRACTICE ====="
echo ""
echo "1. Current Directory"
pwd
echo ""
echo "2. Create Practice Directory"
mkdir -p linux/day1/test
echo ""
echo "3. Display Directory Structure"
tree linux
echo ""
echo "4. Create Files"
touch employees.txt
touch employees_backup.txt
echo ""
echo "5. Write Data Into File"
echo "Surya" > employees.txt
echo ""
echo "6.Display file contents"
cat employees.txt
echo ""
echo "7. Copy File"
cp employees.txt employees_backup.txt
echo ""
echo "8. List Files"
ls -la
echo ""
echo "9. Search Text Using grep"
grep "Surya" employees.txt
echo ""
echo "10. Find All TXT Files"
find -name "*.txt"
echo ""
echo "11. Rename File"
mv employees_backup.txt employees_old.txt
echo ""
echo "12. Display Updated Files"
ls -la
echo ""
echo "13. Show First Lines"
head employees.txt
echo ""
echo "14. Show Last Lines"
tail employees.txt
echo ""
echo "15. Display Linux Lab Structure"
tree linux

echo ""
echo "===== FILES & DIRECTORIES PRACTICE COMPLETED ====="

