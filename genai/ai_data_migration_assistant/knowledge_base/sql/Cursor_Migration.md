# Cursor Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating database cursors between Microsoft SQL Server, Oracle, PostgreSQL, and MySQL. It covers cursor types, implementation differences, migration strategies, performance considerations, validation, and best practices.

---

# Scope

This guide covers:

- Explicit cursors
- Implicit cursors
- Forward-only cursors
- Scrollable cursors
- Read-only cursors
- Updateable cursors
- Cursor variables
- Cursor loops
- Cursor replacement techniques

---

# Objectives

The objectives of cursor migration are to:

- Preserve business logic.
- Maintain application functionality.
- Improve performance where possible.
- Replace cursors with set-based SQL when appropriate.
- Minimize manual code changes.

---

# Migration Workflow

```text
Inventory Stored Procedures
        ↓
Identify Cursor Usage
        ↓
Classify Cursor Complexity
        ↓
Determine Target Implementation
        ↓
Convert Cursor Logic
        ↓
Unit Testing
        ↓
Performance Testing
```

---

# Cursor Inventory

Collect:

- Procedure name
- Cursor name
- Cursor type
- Query used by cursor
- Loop logic
- Fetch operations
- Exit conditions
- Update operations
- Error handling

---

# Database Implementations

## SQL Server

Supports:

- LOCAL
- GLOBAL
- STATIC
- DYNAMIC
- FAST_FORWARD
- FORWARD_ONLY
- KEYSET

Common statements:

- DECLARE CURSOR
- OPEN
- FETCH
- CLOSE
- DEALLOCATE

---

## Oracle

Supports:

- Explicit cursors
- Implicit cursors
- Cursor FOR LOOP
- REF CURSOR

Common statements:

- CURSOR
- OPEN
- FETCH
- CLOSE

---

## PostgreSQL

Supports:

- Cursor variables
- Refcursor
- Cursor FOR loops

Implemented inside PL/pgSQL blocks.

---

## MySQL

Supports:

- Forward-only cursors
- Read-only cursors

Only available inside stored procedures.

---

# Cursor Lifecycle

Typical sequence:

```text
Declare Cursor
      ↓
Open Cursor
      ↓
Fetch Row
      ↓
Process Row
      ↓
Repeat Until End
      ↓
Close Cursor
      ↓
Release Resources
```

---

# Cursor Mapping

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| DECLARE CURSOR | CURSOR | CURSOR | DECLARE CURSOR |
| OPEN | OPEN | OPEN | OPEN |
| FETCH | FETCH | FETCH | FETCH |
| CLOSE | CLOSE | CLOSE | CLOSE |
| DEALLOCATE | Automatic | Automatic | Automatic |

---

# Cursor Conversion Strategy

For every cursor:

Determine:

- Can it be replaced with a JOIN?
- Can it be replaced with MERGE?
- Can it be replaced with UPDATE?
- Can it be replaced with INSERT SELECT?
- Can it be replaced with a window function?

Only retain cursors when row-by-row processing is required.

---

# Common Cursor Patterns

## Row-by-Row Updates

Possible replacement:

```text
Cursor
        ↓
Single UPDATE statement
```

---

## Row-by-Row Inserts

Possible replacement:

```text
Cursor
        ↓
INSERT INTO
SELECT ...
```

---

## Row-by-Row Deletes

Possible replacement:

```text
Cursor
        ↓
DELETE
WHERE ...
```

---

## Aggregation

Possible replacement:

- GROUP BY
- Window functions
- Common Table Expressions

---

# Performance Considerations

Review:

- Cursor size
- Fetch frequency
- Locking
- Memory usage
- Transaction size
- Nested cursors
- Recursive processing

Large cursors can significantly impact migration performance.

---

# Error Handling

Verify:

- OPEN failures
- FETCH failures
- Empty result sets
- Cursor exhaustion
- Transaction rollback
- Resource cleanup

---

# Validation Checklist

Verify:

- Cursor compiles successfully.
- Fetch order is correct.
- All rows processed.
- No duplicate processing.
- No missing rows.
- Transactions commit correctly.
- Performance meets expectations.

---

# Common Migration Issues

Examples include:

- Unsupported cursor types.
- Nested cursor complexity.
- FETCH syntax differences.
- REF CURSOR differences.
- Locking behavior.
- Transaction scope differences.
- Memory usage.
- Poor performance.

---

# Best Practices

- Replace cursors with set-based SQL whenever possible.
- Avoid nested cursors.
- Process data in batches when appropriate.
- Close cursors immediately after use.
- Test large datasets separately.
- Benchmark cursor performance before production.
- Document all manual cursor conversions.

---

# Cursor Optimization Opportunities

Prefer these alternatives:

- JOIN
- MERGE
- Window Functions
- Common Table Expressions (CTEs)
- INSERT INTO ... SELECT
- UPDATE ... FROM
- DELETE ... USING

Set-based operations are generally faster and easier to maintain.

---

# Related Documents

- Stored Procedure Migration Guide
- Function Mapping Guide
- Dynamic SQL Guide
- Exception Handling Guide
- DML Migration Guide
- Performance Tuning Guide
- Validation Checklist
