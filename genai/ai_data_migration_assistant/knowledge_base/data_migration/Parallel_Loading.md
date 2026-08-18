# Parallel Loading Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for performing parallel data loading during database migration. Parallel loading improves migration performance by distributing data extraction, transformation, and loading across multiple concurrent workers while maintaining data consistency.

---

# Scope

This guide covers:

- Parallel extraction
- Parallel transformation
- Parallel loading
- Table-level parallelism
- Partition-level parallelism
- File-level parallelism
- Thread management
- Resource optimization
- Validation

---

# Objectives

The objectives of parallel loading are to:

- Reduce migration time.
- Maximize hardware utilization.
- Increase throughput.
- Minimize downtime.
- Support large-scale database migrations.
- Maintain data integrity.

---

# Parallel Loading Workflow

```text
Migration Planning
        ↓
Identify Independent Workloads
        ↓
Split Data into Parallel Units
        ↓
Launch Parallel Workers
        ↓
Monitor Progress
        ↓
Handle Errors and Retries
        ↓
Merge Results
        ↓
Validate Data
```

---

# Parallelization Strategies

## Table-Level Parallelism

Load multiple independent tables simultaneously.

Example:

```text
Worker 1 → Customers
Worker 2 → Products
Worker 3 → Suppliers
Worker 4 → Regions
```

Suitable for:

- Independent tables
- Reference data
- Lookup tables

---

## Partition-Level Parallelism

Each worker processes a separate table partition.

Example:

```text
Sales_2023
Sales_2024
Sales_2025
```

Suitable for:

- Partitioned tables
- Historical data
- Very large datasets

---

## Range-Based Parallelism

Split data using key ranges.

Example:

```text
Worker 1 → CustomerID 1–100000
Worker 2 → CustomerID 100001–200000
Worker 3 → CustomerID 200001–300000
```

---

## Hash-Based Parallelism

Split workload using a hash of the primary key.

Example:

```text
HASH(CustomerID) % 8
```

Benefits:

- Even workload distribution
- Reduced hotspots

---

## File-Level Parallelism

Large export files are divided into multiple files.

Example:

```text
customers_part1.csv
customers_part2.csv
customers_part3.csv
```

Each file is loaded independently.

---

# Choosing the Right Strategy

| Scenario | Recommended Strategy |
|----------|----------------------|
| Many small tables | Table-level parallelism |
| Large partitioned tables | Partition-level parallelism |
| Huge single table | Range or Hash partitioning |
| File-based migration | File-level parallelism |

---

# Dependency Management

Do not process dependent tables in parallel without planning.

Recommended order:

```text
Parent Tables
        ↓
Reference Tables
        ↓
Child Tables
```

Examples:

- Customers → Orders
- Departments → Employees
- Products → OrderItems

---

# Worker Management

Each worker should maintain:

- Worker ID
- Assigned workload
- Batch ID
- Start time
- End time
- Rows processed
- Errors encountered
- Retry count
- Status

---

# Resource Planning

Monitor:

- CPU utilization
- Memory usage
- Network bandwidth
- Disk I/O
- Database connections
- Transaction log growth

Avoid creating more workers than the infrastructure can support.

---

# Batch Processing

Within each worker:

- Process data in batches.
- Commit periodically.
- Log progress.
- Retry failed batches.

Typical batch sizes:

- 10,000 rows
- 50,000 rows
- 100,000 rows

---

# Error Handling

If one worker fails:

- Retry failed batch.
- Preserve completed batches.
- Resume from last checkpoint.
- Record failure details.
- Continue unaffected workers where appropriate.

---

# Load Balancing

Aim for balanced workloads.

Avoid:

- One worker processing significantly more data.
- Skewed partitions.
- Large hot tables assigned to a single worker.

---

# Performance Considerations

Review:

- Number of workers
- Batch size
- Network throughput
- CPU utilization
- Memory consumption
- Lock contention
- Disk throughput
- Parallel query limits

Benchmark different worker counts before production.

---

# Validation Checklist

Verify:

- All workers completed successfully.
- No duplicate records.
- No missing records.
- Row counts match.
- Constraints validate successfully.
- Indexes rebuilt successfully.
- Performance targets achieved.

---

# Common Migration Issues

Examples include:

- Resource contention.
- Lock escalation.
- Uneven workload distribution.
- Duplicate processing.
- Missing partitions.
- Network bottlenecks.
- Excessive parallelism.
- Worker failures.

---

# Best Practices

- Use independent tables for parallel execution.
- Process parent tables before child tables.
- Balance workloads evenly.
- Use checkpoints for restart capability.
- Monitor worker health continuously.
- Tune worker count based on hardware capacity.
- Validate every completed workload.
- Perform end-to-end reconciliation after all workers finish.

---

# Related Documents

- Bulk Load Strategies Guide
- Incremental Load Guide
- CDC Guide
- Batch Strategies Guide
- Large Table Migration Guide
- LOB Migration Guide
- Data Reconciliation
- Row Count Validation
- Performance Tuning Guide
