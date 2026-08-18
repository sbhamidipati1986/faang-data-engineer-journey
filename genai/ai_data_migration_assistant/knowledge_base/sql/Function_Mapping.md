# Function Mapping Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for mapping SQL functions between Microsoft SQL Server, Oracle, PostgreSQL, and MySQL. It helps migration teams identify equivalent functions, understand behavioral differences, and reduce manual code conversion effort.

---

# Scope

This guide covers:

- String functions
- Numeric functions
- Date and time functions
- NULL handling
- Aggregate functions
- Conversion functions
- Conditional functions
- System functions
- Window functions
- JSON functions
- XML functions

---

# Objectives

The objectives of function mapping are to:

- Preserve application behavior.
- Minimize manual SQL rewriting.
- Ensure compatibility across databases.
- Identify unsupported functions.
- Improve migration automation.

---

# Function Conversion Workflow

```text
Extract SQL Objects
        ↓
Identify Built-in Functions
        ↓
Lookup Equivalent Function
        ↓
Rewrite SQL
        ↓
Validate Output
        ↓
Performance Testing
```

---

# String Functions

| Purpose | SQL Server | Oracle | PostgreSQL | MySQL |
|----------|------------|---------|------------|--------|
| String Length | LEN() | LENGTH() | LENGTH() | LENGTH() |
| Substring | SUBSTRING() | SUBSTR() | SUBSTRING() | SUBSTRING() |
| Concatenate | CONCAT() / + | \|\| / CONCAT() | CONCAT() / \|\| | CONCAT() |
| Uppercase | UPPER() | UPPER() | UPPER() | UPPER() |
| Lowercase | LOWER() | LOWER() | LOWER() | LOWER() |
| Trim | TRIM() | TRIM() | TRIM() | TRIM() |
| Replace | REPLACE() | REPLACE() | REPLACE() | REPLACE() |
| Left | LEFT() | SUBSTR() | LEFT() | LEFT() |
| Right | RIGHT() | SUBSTR() | RIGHT() | RIGHT() |

---

# NULL Handling

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| ISNULL() | NVL() | COALESCE() | IFNULL() |
| COALESCE() | COALESCE() | COALESCE() | COALESCE() |
| NULLIF() | NULLIF() | NULLIF() | NULLIF() |

Review NULL handling because behavior may differ depending on data types.

---

# Date and Time Functions

| Purpose | SQL Server | Oracle | PostgreSQL | MySQL |
|----------|------------|---------|------------|--------|
| Current Date | CAST(GETDATE() AS DATE) | TRUNC(SYSDATE) | CURRENT_DATE | CURRENT_DATE |
| Current Timestamp | GETDATE() | SYSTIMESTAMP | CURRENT_TIMESTAMP | NOW() |
| Add Days | DATEADD() | + n | + INTERVAL | DATE_ADD() |
| Difference | DATEDIFF() | Date subtraction | AGE() | DATEDIFF() |
| Extract Year | YEAR() | EXTRACT(YEAR FROM) | EXTRACT(YEAR FROM) | YEAR() |
| Extract Month | MONTH() | EXTRACT(MONTH FROM) | EXTRACT(MONTH FROM) | MONTH() |

---

# Numeric Functions

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| ABS() | ABS() | ABS() | ABS() |
| ROUND() | ROUND() | ROUND() | ROUND() |
| CEILING() | CEIL() | CEIL() | CEIL() |
| FLOOR() | FLOOR() | FLOOR() | FLOOR() |
| POWER() | POWER() | POWER() | POWER() |
| SQRT() | SQRT() | SQRT() | SQRT() |

---

# Aggregate Functions

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| COUNT() | COUNT() | COUNT() | COUNT() |
| SUM() | SUM() | SUM() | SUM() |
| AVG() | AVG() | AVG() | AVG() |
| MIN() | MIN() | MIN() | MIN() |
| MAX() | MAX() | MAX() | MAX() |
| STRING_AGG() | LISTAGG() | STRING_AGG() | GROUP_CONCAT() |

---

# Conditional Functions

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| IIF() | CASE | CASE | IF() |
| CASE | CASE | CASE | CASE |

Prefer ANSI SQL CASE expressions where possible.

---

# Conversion Functions

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| CAST() | CAST() | CAST() | CAST() |
| CONVERT() | CAST() | CAST() | CAST() |
| TRY_CAST() | Manual handling | CAST() with validation | CAST() |

---

# System Functions

| SQL Server | Oracle | PostgreSQL | MySQL |
|------------|---------|------------|--------|
| GETDATE() | SYSDATE | CURRENT_TIMESTAMP | NOW() |
| NEWID() | SYS_GUID() | gen_random_uuid() | UUID() |
| @@ROWCOUNT | SQL%ROWCOUNT | GET DIAGNOSTICS | ROW_COUNT() |

---

# Window Functions

Supported by all major databases:

- ROW_NUMBER()
- RANK()
- DENSE_RANK()
- NTILE()
- LAG()
- LEAD()
- FIRST_VALUE()
- LAST_VALUE()

Review syntax differences for frame clauses and ordering.

---

# JSON Functions

Review differences in:

- JSON extraction
- JSON path expressions
- JSON modification
- JSON indexing

Native support varies by database version.

---

# XML Functions

Review:

- XML storage
- XPath queries
- XML generation
- XML validation

Oracle XMLTYPE and PostgreSQL XML implementations differ significantly.

---

# Unsupported Functions

Examples requiring manual review:

- SQL Server FORMAT()
- Oracle DECODE()
- Oracle CONNECT BY
- SQL Server OPENJSON()
- MySQL GROUP_CONCAT()
- PostgreSQL DISTINCT ON

Provide equivalent SQL or redesign where necessary.

---

# Validation Checklist

Verify:

- Function returns expected results.
- NULL behavior is correct.
- Date calculations match.
- Numeric precision is preserved.
- Performance is acceptable.
- Business logic is unchanged.

---

# Common Migration Issues

Examples include:

- Different NULL handling.
- Date arithmetic differences.
- String concatenation differences.
- Unsupported vendor-specific functions.
- JSON implementation differences.
- XML behavior differences.
- Performance regressions after conversion.

---

# Best Practices

- Prefer ANSI SQL functions when possible.
- Minimize vendor-specific SQL.
- Test converted functions with representative data.
- Validate edge cases involving NULL values.
- Benchmark performance after migration.
- Document manual function conversions.

---

# Related Documents

- Database Compatibility Guide
- Data Type Mapping Guide
- Stored Procedure Migration Guide
- DDL Migration Guide
- DML Migration Guide
- Validation Checklist
- Performance Tuning Guide
