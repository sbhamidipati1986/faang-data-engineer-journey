echo 'Find all log files'
find . -type f -name "*.log"
echo 'Find only error logs'
find . -type f -name "error*.log"
echo 'Find all data files: csv/json/parquet'
find . -type f \( -name '*.log' -o -name "*.parquet" -o -name  "*.json" \)
echo 'Find files inside only raw folder'
find ./data/raw -type f
echo 'Find Python scripts'
find . -type f -name '*.py'
echo 'Find shell scripts and make them executable'
find . -type f -name '*.sh'
find . -type f -name '*.sh' -exec chmod +x  {} \;
echo 'Find temporary files and delete'
find . -type f -name '*.tmp'
find . -type f -name '*.tmp' -delete
echo 'Find archived CSV files'
find ./archive/ -type f -name '*.csv'
echo 'Count all files'
find . /type f | wc -l
echo 'Data Engineering real use case'
cho 'Find all pipeline-related files for orders:'
find  . -type f -name "*orders*"
