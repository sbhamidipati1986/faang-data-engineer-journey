#!/bin/bash

echo "===== LOG CHECKER ====="

echo "Finding log files:"
find ~/ -type f -name "*.log"

echo "Searching ERROR in log files:"
grep -R "ERROR" ~/ --include="*.log"

echo "Searching FAILED case-insensitive:"
grep -Ri "failed" ~/ --include="*.log"
