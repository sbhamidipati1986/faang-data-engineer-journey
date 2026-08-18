# Change Data Capture (CDC) Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for implementing Change Data Capture (CDC) during database migration. CDC enables continuous synchronization between source and target databases by capturing INSERT, UPDATE, and DELETE operations with minimal downtime.

---

# Scope

This guide covers:

- Change Data Capture (CDC)
- Log-based CDC
- Trigger-based CDC
- Change Tracking
- WAL/Binlog based replication
- Continuous synchronization
- Cutover planning
- Validation
- Recovery

---

# Objectives

The objectives of CDC are to:

- Minimize production downtime.
- Enable near real-time synchronization.
- Capture INSERT, UPDATE, and DELETE operations.
- Reduce migration risk.
- Support zero or near-zero downtime migrations.
- Maintain source and target consistency.

---

# CDC Migration Workflow

```text
Initial Full Load
        ↓
Enable CDC
        ↓
Capture Database Changes
        ↓
Read Change Stream
        ↓
Transform Changes
        ↓
Apply Changes to Target
        ↓
Validate Synchronization
        ↓
Repeat Until Cutover
        ↓
Stop Source Writes
        ↓
Final Synchronization
        ↓
Production Cutover
```

---

# CDC Architecture

```text
        Source Database
              │
              ▼
      Transaction Log
              │
              ▼
        CDC Engine
              │
              ▼
      Change Processing
              │
              ▼
     Target Database
```

---

# Types of CDC

## Log-Based CDC

Reads database transaction logs.

Advantages:

- High performance
- No application changes
- Captures all DML operations
- Minimal database overhead

Examples:

- SQL Server CDC
- Oracle LogMiner
- PostgreSQL WAL
- MySQL Binlog

---

## Trigger-Based CDC

Database triggers capture changes.

Advantages:

- Works on databases without native CDC
- Easy to understand

Disadvantages:

- Higher database overhead
- Slower than log-based CDC
- Additional maintenance

---

## Change Tracking

Tracks changed rows without storing complete row history.

Suitable for:

- Synchronization
- Incremental loads
- Lightweight change detection

---

# Database Support

## SQL Server

Supports:

- Change Data Capture (CDC)
- Change Tracking

Captured operations:

- INSERT
- UPDATE
- DELETE

Reads SQL Server transaction log.

---

## Oracle

Supports:

- LogMiner
- GoldenGate
- XStream

Captures transaction log changes.

---

## PostgreSQL

Supports:

- Logical Replication
- WAL (Write Ahead Log)
- Decoding Plugins

Popular tools:

- Debezium
- pgoutput

---

## MySQL

Supports:

- Binary Log (Binlog)

Popular tools:

- Debezium
- Maxwell
- Canal

---

# Captured Operations

CDC captures:

- INSERT
- UPDATE
- DELETE

Some platforms also expose:

- Before image
- After image
- Transaction ID
- Commit timestamp

---

# Ordering

CDC must preserve:

- Transaction order
- Commit order
- Primary key consistency
- Parent-child relationships

Out-of-order processing may cause data inconsistency.

---

# Initial Load + CDC

Recommended approach:

```text
Step 1
Full Load

↓

Step 2
Enable CDC

↓

Step 3
Apply ongoing changes

↓

Step 4
Final synchronization

↓

Step 5
Cutover
```

This minimizes production downtime.

---

# Lag Monitoring

Monitor:

- CDC lag
- Queue depth
- Transaction delay
- Replication latency
- Failed events

High lag increases cutover time.

---

# Failure Recovery

Maintain:

- Checkpoints
- Last processed Log Sequence Number (LSN) or equivalent
- Retry queue
- Dead letter queue
- Failed transaction log

Support restart without data loss.

---

# Validation Checklist

Verify:

- INSERT operations captured.
- UPDATE operations captured.
- DELETE operations captured.
- Transaction order preserved.
- No duplicate events.
- No missing events.
- CDC lag acceptable.
- Source and target synchronized before cutover.

---

# Performance Considerations

Review:

- Transaction log growth
- Network bandwidth
- CDC polling interval
- Batch size
- Commit frequency
- Replication latency
- CPU usage
- Memory usage

---

# Common Migration Issues

Examples include:

- Transaction log truncation before processing.
- CDC lag.
- Duplicate events.
- Missed events.
- Out-of-order transactions.
- Schema changes during replication.
- Long-running transactions.
- Network interruptions.

---

# Best Practices

- Perform an initial full load before enabling CDC.
- Prefer log-based CDC over trigger-based CDC.
- Monitor replication lag continuously.
- Preserve transaction order.
- Keep schema changes frozen during migration where possible.
- Validate synchronization regularly.
- Test cutover in a non-production environment.
- Maintain rollback capability until business sign-off.

---

# Recommended CDC Tools

| Database | Native Feature | Common Third-Party Tools |
|----------|----------------|---------------------------|
| SQL Server | CDC, Change Tracking | Debezium, Qlik Replicate |
| Oracle | LogMiner, GoldenGate | Oracle GoldenGate, Debezium |
| PostgreSQL | Logical Replication | Debezium, pglogical |
| MySQL | Binary Log | Debezium, Maxwell, Canal |

---

# Related Documents

- Bulk Load Strategies Guide
- Incremental Load Guide
- Parallel Loading Guide
- Batch Strategies Guide
- Large Table Migration Guide
- Data Reconciliation
- Row Count Validation
- Rollback Strategy
- Cutover Guide
