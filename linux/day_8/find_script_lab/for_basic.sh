#!/bin/bash

echo "========== BASIC FOR LOOP =========="

for item in csv json parquet
do
        echo "File type: $item"
done

echo "Loop completed"
