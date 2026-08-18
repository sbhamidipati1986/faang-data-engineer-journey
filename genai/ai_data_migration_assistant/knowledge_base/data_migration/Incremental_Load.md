# Incremental Load Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for performing incremental data loads during database migration. Incremental loading transfers only new or modified data after an initial full load, minimizing downtime and reducing migration windows.

---

# Scope

This guide covers:

- Delta loads
- Incremental synchronization
- Watermark-based loading
- Timestamp-based loading
- Change tracking
- Batch incremental loads
- Validation
- Error recovery

---

# Objectives

The objectives of incremental loading are to:

- Minimize production downtime.
- Reduce network traffic.
- Transfer only changed records.
- Maintain source and target synchronization.
- Support rollback and restart.
- Improve migration efficiency.

---

# Incremental Load Workflow

```text
Perform Initial Full Load
        ↓
Identify Changed Records
        ↓
Extract Delta Data
        ↓
Transform Data
        ↓
Load Target Database
        ↓
Validate Changes
        ↓
Update Watermark
        ↓
Repeat Until Cutover
```

---

# Incremental Load Strategies

## Timestamp-Based Loading

Uses a timestamp column such as:

- LastModifiedDate
- UpdatedAt
- ModifiedTime

Example:

```sql
SELECT *
FROM Customers
WHERE LastModifiedDate > :last_watermark;
```

Advantages:

- Simple
- Efficient
- Widely supported

Limitations:

- Requires reliable timestamp updates.

---

## Watermark-Based Loading

Maintain the last successfully processed value.

Examples:

- Maximum timestamp
- Maximum ID
- Version number

Example:

```text
Last Watermark:
2026-06-30 23:59:59
```

Only records beyond this value are extracted.

---

## Version-Based Loading

Uses:

- Row version
- Sequence number
- Change version

Suitable for systems supporting row versioning.

---

## Flag-Based Loading

Uses a flag such as:

```text
MigrationStatus = 'NEW'
```

or

```text
Processed = 'N'
```

Useful for custom applications.

---

# Database Support

## SQL Server

Supports:

- Change Tracking
- Change Data Capture (CDC)
- RowVersion
- Timestamp columns

---

## Oracle

Supports:

- Materialized View Logs
- Flashback
- SCN (System Change Number)
- Timestamp columns

---

## PostgreSQL

Supports:

- WAL-based replication
- Logical Replication
- Timestamp columns
- Triggers

---

## MySQL

Supports:

- Binary Log (Binlog)
- Timestamp columns
- Triggers

---

# Delta Detection

Identify:

- New records
- Updated records
- Deleted records

Deletion tracking should be handled explicitly, as deleted rows are not returned by standard incremental queries.

---

# Incremental Delete Strategy

Common approaches:

- Soft delete flag
- Delete log table
- CDC
- Audit table
- Trigger-based tracking

---

# Watermark Management

Maintain a control table containing:

- Process name
- Last successful watermark
- Last execution time
- Batch ID
- Status

Example:

| Process | Last Watermark |
|----------|----------------|
| Customer Load | 2026-06-30 23:59:59 |

---

# Batch Processing

Incremental loads may be processed in batches.

Typical batch sizes:

- 5,000 rows
- 10,000 rows
- 50,000 rows

Choose based on:

- Database size
- Network bandwidth
- SLA requirements
- Rollback strategy

---

# Error Handling

Capture:

- Failed records
- Batch failures
- Watermark position
- Retry attempts
- Error messages
- Processing duration

Do not advance the watermark until the batch completes successfully.

---

# Validation Checklist

Verify:

- New records loaded.
- Updated records synchronized.
- Deleted records handled correctly.
- Watermark updated correctly.
- No duplicate records.
- No missing records.
- Row counts match expected changes.
- Business validation completed.

---

# Performance Considerations

Review:

- Indexes on watermark columns.
- Batch size.
- Network throughput.
- Query execution plans.
- Locking behavior.
- Parallel execution.
- Commit frequency.

---

# Common Migration Issues

Examples include:

- Missing timestamp updates.
- Incorrect watermark.
- Duplicate processing.
- Missed updates.
- Deleted records not captured.
- Long-running incremental queries.
- Time zone differences.
- Clock synchronization issues.

---

# Best Practices

- Perform one initial full load before incremental loads.
- Store watermarks in a dedicated control table.
- Index watermark columns.
- Validate each incremental batch.
- Never advance the watermark before successful completion.
- Log all incremental executions.
- Test restart scenarios before production.

---

# Related Documents

- Bulk Load Strategies Guide
- CDC Guide
- Batch Strategies Guide
- Parallel Loading Guide
- Large Table Migration Guide
- Data Reconciliation
- Row Count Validation
- Rollback Strategy
