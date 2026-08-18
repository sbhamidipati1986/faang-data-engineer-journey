# Large Table Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating Very Large Tables (VLTs/VLDBs) between relational database systems. It covers planning, partitioning, extraction, loading, validation, performance tuning, cutover strategies, and recovery techniques for tables containing millions or billions of rows.

---

# Scope

This guide covers:

- Very Large Tables (VLT)
- Billion-row tables
- Partitioned tables
- Historical data migration
- Parallel migration
- Chunk-based migration
- CDC synchronization
- Cutover planning
- Validation
- Recovery

---

# Objectives

The objectives of large table migration are to:

- Reduce migration duration.
- Minimize production downtime.
- Avoid long-running transactions.
- Maintain data consistency.
- Support restartability.
- Ensure business continuity.

---

# Large Table Migration Workflow

```text
Analyze Table
      ↓
Collect Metadata
      ↓
Choose Migration Strategy
      ↓
Split into Chunks
      ↓
Extract Data
      ↓
Load Target
      ↓
Validate Chunk
      ↓
Repeat
      ↓
Enable CDC
      ↓
Final Synchronization
      ↓
Cutover
```

---

# Table Assessment

Collect:

- Table name
- Row count
- Table size (GB/TB)
- Average row size
- Largest row size
- Number of indexes
- Foreign keys
- Partitioning information
- LOB columns
- Update frequency

---

# Migration Strategies

## Full Load

Suitable for:

- Small to medium tables
- Maintenance window available
- Low business impact

---

## Chunk-Based Migration

Split table into manageable chunks.

Example:

```text
CustomerID

1–100000
100001–200000
200001–300000
```

Advantages:

- Easier restart
- Smaller transactions
- Better monitoring

---

## Partition Migration

Migrate one partition at a time.

Example:

```text
Sales_2022
Sales_2023
Sales_2024
```

Ideal for partitioned tables.

---

## Parallel Migration

Run multiple workers simultaneously.

Example:

```text
Worker 1 → IDs 1–1M
Worker 2 → IDs 1M–2M
Worker 3 → IDs 2M–3M
Worker 4 → IDs 3M–4M
```

---

## Full Load + CDC

Recommended for production systems.

```text
Full Load
      ↓
Enable CDC
      ↓
Continuous Synchronization
      ↓
Final Cutover
```

Provides near-zero downtime.

---

# Chunking Strategies

## Primary Key Range

Most common strategy.

Example:

```text
EmployeeID

1–500000
500001–1000000
```

---

## Date Range

Useful for historical data.

Example:

```text
January
February
March
```

---

## Partition-Based

One partition per migration task.

---

## Hash-Based

```text
HASH(CustomerID) % 16
```

Ensures balanced workload.

---

# Index Strategy

Recommended approach:

1. Create table.
2. Load data.
3. Create secondary indexes.
4. Update statistics.

For extremely large tables, disable or defer non-essential indexes until after loading.

---

# Constraint Strategy

During migration consider:

- Disable foreign keys.
- Disable triggers.
- Delay validation until load completes.
- Re-enable constraints after migration.

Always validate data integrity before production cutover.

---

# Resource Planning

Monitor:

- CPU
- Memory
- Disk throughput
- Network bandwidth
- Transaction log growth
- TempDB (SQL Server)
- Undo/Redo (Oracle)
- WAL (PostgreSQL)

---

# Monitoring

Track:

- Rows processed
- Chunks completed
- Chunks failed
- Rows per second
- Remaining duration
- Worker utilization
- CDC lag
- Retry count

---

# Restart Strategy

Maintain:

- Chunk ID
- Start key
- End key
- Batch status
- Checkpoint
- Last successful commit

Restart from the failed chunk instead of restarting the entire migration.

---

# Validation Checklist

Verify:

- Row counts match.
- Checksums match.
- No duplicate rows.
- No missing rows.
- Constraints validate successfully.
- Indexes rebuilt.
- Statistics updated.
- Application queries perform correctly.
- CDC synchronization complete before cutover.

---

# Performance Considerations

Review:

- Chunk size
- Batch size
- Worker count
- Commit frequency
- Network throughput
- Disk I/O
- Lock contention
- Parallelism
- Compression

Benchmark with production-sized datasets before migration.

---

# Common Migration Issues

Examples include:

- Long-running transactions.
- Transaction log exhaustion.
- Lock escalation.
- Chunk overlap.
- Missed rows.
- Duplicate rows.
- Uneven workload distribution.
- CDC lag during synchronization.
- Large LOB columns increasing migration time.

---

# Best Practices

- Split large tables into independent chunks.
- Prefer partition-based migration when available.
- Use parallel workers with balanced workloads.
- Maintain detailed checkpoints for restart.
- Perform an initial bulk load followed by CDC for active systems.
- Validate each chunk before proceeding.
- Rebuild indexes after loading.
- Update optimizer statistics before production.
- Conduct a full reconciliation before cutover.

---

# Related Documents

- Bulk Load Strategies Guide
- Incremental Load Guide
- CDC Guide
- Parallel Loading Guide
- Batch Strategies Guide
- LOB Migration Guide
- Row Count Validation
- Data Reconciliation
- Performance Tuning Guide
- Rollback Strategy
