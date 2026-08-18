# DML Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating data between supported relational database management systems (RDBMS). It covers Data Manipulation Language (DML) operations, migration strategies, bulk loading techniques, transaction handling, validation, and performance considerations.

---

# Scope

This guide covers:

* INSERT operations
* UPDATE operations
* DELETE operations
* MERGE / UPSERT operations
* Bulk data loading
* Initial data load
* Incremental data load
* Change Data Capture (CDC)
* Transaction management
* Error handling
* Data validation

---

# DML Migration Workflow

```text
Extract Source Data
        ↓
Transform Data (if required)
        ↓
Validate Data Types
        ↓
Load Target Database
        ↓
Handle Errors
        ↓
Validate Loaded Data
        ↓
Generate Migration Report
```

---

# Migration Strategies

## Full Load

Use when:

* Initial migration
* Small or medium-sized databases
* Downtime is acceptable

Advantages

* Simple implementation
* Easier validation

Limitations

* Longer downtime
* Requires complete reload

---

## Incremental Load

Use when:

* Large databases
* Limited downtime
* Continuous synchronization is required

Common techniques:

* Timestamp columns
* Version columns
* High-water mark
* Change tables
* CDC

---

## Change Data Capture (CDC)

CDC captures only changed rows after the initial load.

Typical operations:

* INSERT
* UPDATE
* DELETE

Benefits:

* Reduced downtime
* Smaller data movement
* Faster synchronization

---

# INSERT Migration

Review:

* Column mappings
* Default values
* Identity handling
* Batch size
* Commit frequency

Best Practices

* Use batch inserts.
* Disable indexes during large loads when appropriate.
* Rebuild indexes after loading.

---

# UPDATE Migration

Review:

* Primary keys
* Business keys
* Transaction size
* Locking behavior

Validate updated row counts after execution.

---

# DELETE Migration

Review:

* Referential integrity
* Cascade rules
* Soft delete vs hard delete
* Archive requirements

Always validate delete operations before production execution.

---

# MERGE / UPSERT

Different databases implement MERGE differently.

Review:

* Matching conditions
* Update rules
* Insert rules
* Duplicate handling
* Transaction behavior

Validate MERGE logic using representative test data.

---

# Bulk Data Loading

Common approaches:

* Native bulk load utilities
* ETL tools
* Batch processing
* Parallel loading

Review:

* File format
* Character encoding
* Batch size
* Error threshold
* Logging

---

# Transaction Management

Review:

* Auto-commit behavior
* Manual commits
* Rollback strategy
* Savepoints
* Isolation levels

Large transactions should be divided into manageable batches.

---

# Error Handling

Capture and review:

* Data conversion failures
* Constraint violations
* Duplicate keys
* Missing parent records
* Invalid dates
* Numeric overflow
* Character encoding issues

Rejected records should be logged for analysis.

---

# Performance Considerations

Review:

* Batch size
* Parallel loading
* Network latency
* Commit frequency
* Index maintenance
* Constraint validation
* Logging overhead

Tune loading parameters based on database size and hardware capacity.

---

# Validation Checklist

Verify:

* Total rows migrated
* Row counts by table
* NULL value counts
* Duplicate records
* Aggregate values
* Checksum comparisons
* Sample record verification
* Business rule validation

---

# Migration Metrics

Record the following:

* Start time
* End time
* Duration
* Rows extracted
* Rows loaded
* Failed rows
* Rejected rows
* Throughput (rows/sec)
* Data volume migrated

---

# Common Migration Issues

Examples include:

* Data truncation
* Numeric precision loss
* Character encoding mismatch
* Foreign key violations
* Duplicate keys
* Deadlocks
* Transaction timeouts
* Lock contention

Document all issues and resolutions.

---

# Best Practices

* Load parent tables before child tables.
* Use bulk loading for large datasets.
* Validate data after every migration phase.
* Keep migration logs.
* Automate reconciliation wherever possible.
* Perform trial migrations before production.
* Maintain a tested rollback plan.

---

# Related Documents

* Migration Runbook
* Pre-Migration Assessment
* DDL Migration Guide
* Data Type Mapping Guide
* Validation Checklist
* Rollback Strategy
* Performance Tuning Guide
