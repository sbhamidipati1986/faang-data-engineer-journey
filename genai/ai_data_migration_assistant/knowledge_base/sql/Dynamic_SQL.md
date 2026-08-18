# Dynamic SQL Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for identifying, analyzing, and migrating Dynamic SQL between Microsoft SQL Server, Oracle, PostgreSQL, and MySQL. It covers execution methods, parameterization, security considerations, conversion strategies, validation, and best practices.

---

# Scope

This guide covers:

- Dynamic SQL generation
- Runtime SQL execution
- Parameterized SQL
- Dynamic DDL
- Dynamic DML
- Dynamic object names
- Prepared statements
- SQL injection prevention
- Performance optimization

---

# Objectives

The objectives of Dynamic SQL migration are to:

- Preserve application functionality.
- Maintain query correctness.
- Prevent SQL injection.
- Improve maintainability.
- Preserve performance.
- Ensure compatibility across databases.

---

# Migration Workflow

```text
Identify Dynamic SQL
          ↓
Classify Complexity
          ↓
Analyze Parameters
          ↓
Determine Target Syntax
          ↓
Rewrite Dynamic SQL
          ↓
Security Review
          ↓
Testing
          ↓
Performance Validation
```

---

# Dynamic SQL Inventory

Collect:

- Procedure name
- Function name
- Dynamic SQL statement
- Input parameters
- Output parameters
- Dynamic object names
- Dynamic WHERE clauses
- Dynamic ORDER BY
- Dynamic DDL usage

---

# Database Implementations

## SQL Server

Methods:

```sql
EXEC(@sql)

EXECUTE(@sql)

sp_executesql
```

Preferred:

```sql
sp_executesql
```

because it supports parameters and execution plan reuse.

---

## Oracle

Methods:

```sql
EXECUTE IMMEDIATE
```

For result sets:

```sql
OPEN cursor FOR dynamic_sql;
```

---

## PostgreSQL

Methods:

```sql
EXECUTE
```

inside PL/pgSQL.

Example:

```sql
EXECUTE format(
'SELECT * FROM %I',
table_name
);
```

---

## MySQL

Methods:

```sql
PREPARE
EXECUTE
DEALLOCATE PREPARE
```

---

# Common Dynamic SQL Patterns

Examples include:

- Dynamic table names
- Dynamic schema names
- Dynamic WHERE clauses
- Dynamic ORDER BY
- Dynamic pivot queries
- Dynamic search filters
- Metadata-driven SQL

---

# Parameterization

Prefer parameterized execution.

Avoid:

```text
String concatenation
```

Prefer:

```text
Prepared statements
Bound parameters
Named parameters
```

Benefits:

- SQL injection protection
- Better execution plan reuse
- Easier maintenance

---

# Dynamic DDL

Examples:

- CREATE TABLE
- ALTER TABLE
- DROP TABLE
- CREATE INDEX
- CREATE VIEW

Review permissions and object dependencies before execution.

---

# Dynamic DML

Examples:

- INSERT
- UPDATE
- DELETE
- MERGE

Validate generated SQL before execution.

---

# Dynamic Object Names

Examples:

- Table names
- Column names
- Schema names
- Database names

Use database-specific identifier quoting functions where applicable.

---

# SQL Injection Prevention

Review:

- User input
- Parameter validation
- Escaping
- Object name validation
- Least privilege access

Never concatenate untrusted input directly into SQL statements.

---

# Performance Considerations

Review:

- Execution plan reuse
- Parameter sniffing
- Statement caching
- Parse overhead
- Large dynamic statements
- Frequent recompilation

Parameterized SQL generally performs better than string-concatenated SQL.

---

# Validation Checklist

Verify:

- Generated SQL is syntactically correct.
- Parameters are passed correctly.
- Dynamic object names resolve correctly.
- Results match the source system.
- SQL injection protections are in place.
- Performance is acceptable.

---

# Common Migration Issues

Examples include:

- Vendor-specific execution syntax.
- Unsupported dynamic functions.
- Quoting differences.
- Identifier escaping.
- Parameter binding issues.
- SQL injection vulnerabilities.
- Execution plan regressions.
- Permission errors.

---

# Best Practices

- Prefer parameterized SQL.
- Minimize dynamic SQL where possible.
- Validate object names before execution.
- Log generated SQL for troubleshooting.
- Avoid dynamic DDL in high-frequency operations.
- Test every dynamic execution path.
- Document manual rewrites.

---

# Migration Examples

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| EXEC() | EXECUTE IMMEDIATE | EXECUTE | PREPARE / EXECUTE |
| sp_executesql | EXECUTE IMMEDIATE USING | EXECUTE USING | PREPARE |

---

# Related Documents

- Stored Procedure Migration Guide
- Function Mapping Guide
- Cursor Migration Guide
- Exception Handling Guide
- Transaction Management Guide
- DML Migration Guide
- Performance Tuning Guide
- Validation Checklist
