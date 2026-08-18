# SQL Server to Oracle Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating databases from Microsoft SQL Server to Oracle Database. It covers compatibility, data type mapping, schema conversion, SQL syntax differences, procedural code conversion, validation, and migration risks.

---

# Migration Complexity

SQL Server to Oracle migration is considered **high complexity** because SQL Server and Oracle differ significantly in:

* Data types
* Identity and sequence handling
* T-SQL vs PL/SQL
* Date/time behavior
* NULL handling
* Temporary table behavior
* Transaction handling
* Error handling
* Index types
* Security model

---

# Recommended Migration Approach

1. Complete discovery and assessment.
2. Extract SQL Server schema metadata.
3. Identify unsupported or vendor-specific features.
4. Convert SQL Server DDL to Oracle-compatible DDL.
5. Convert data types.
6. Convert identity columns to Oracle identity columns or sequences.
7. Convert constraints and indexes.
8. Migrate data.
9. Convert stored procedures from T-SQL to PL/SQL.
10. Validate data, schema, and application behavior.
11. Perform performance tuning.
12. Execute cutover with rollback readiness.

---

# Data Type Mapping

| SQL Server       | Oracle                             | Notes                                |
| ---------------- | ---------------------------------- | ------------------------------------ |
| TINYINT          | NUMBER(3)                          | Oracle does not have TINYINT.        |
| SMALLINT         | NUMBER(5)                          |                                      |
| INT              | NUMBER(10)                         |                                      |
| BIGINT           | NUMBER(19)                         |                                      |
| DECIMAL(p,s)     | NUMBER(p,s)                        | Preserve precision and scale.        |
| NUMERIC(p,s)     | NUMBER(p,s)                        | Preserve precision and scale.        |
| MONEY            | NUMBER(19,4)                       | Validate financial calculations.     |
| FLOAT            | BINARY_DOUBLE                      | Review precision.                    |
| REAL             | BINARY_FLOAT                       | Review precision.                    |
| CHAR(n)          | CHAR(n)                            |                                      |
| VARCHAR(n)       | VARCHAR2(n)                        |                                      |
| VARCHAR(MAX)     | CLOB                               |                                      |
| NCHAR(n)         | NCHAR(n)                           |                                      |
| NVARCHAR(n)      | NVARCHAR2(n)                       |                                      |
| NVARCHAR(MAX)    | NCLOB                              |                                      |
| TEXT             | CLOB                               | Deprecated in SQL Server.            |
| NTEXT            | NCLOB                              | Deprecated in SQL Server.            |
| DATE             | DATE                               | Oracle DATE includes time component. |
| DATETIME         | TIMESTAMP                          |                                      |
| DATETIME2        | TIMESTAMP                          |                                      |
| TIME             | INTERVAL DAY TO SECOND or VARCHAR2 | Review application usage.            |
| BIT              | NUMBER(1)                          | Use 0/1 or Y/N based on standard.    |
| BINARY           | RAW                                |                                      |
| VARBINARY        | RAW                                |                                      |
| VARBINARY(MAX)   | BLOB                               |                                      |
| IMAGE            | BLOB                               | Deprecated in SQL Server.            |
| UNIQUEIDENTIFIER | RAW(16) or VARCHAR2(36)            | Review application expectations.     |

---

# Identity Columns

SQL Server uses:

```sql
IDENTITY(1,1)
```

Oracle options:

```sql
GENERATED ALWAYS AS IDENTITY
```

or:

```sql
CREATE SEQUENCE sequence_name START WITH 1 INCREMENT BY 1;
```

Use Oracle identity columns for simple cases. Use sequences when application logic needs explicit control.

---

# SQL Syntax Mapping

| SQL Server       | Oracle                                       |
| ---------------- | -------------------------------------------- |
| GETDATE()        | SYSDATE or SYSTIMESTAMP                      |
| ISNULL(a,b)      | NVL(a,b) or COALESCE(a,b)                    |
| LEN(col)         | LENGTH(col)                                  |
| TOP 10           | FETCH FIRST 10 ROWS ONLY                     |
| + string concat  | ||                                           |
| DATEADD          | date arithmetic or ADD_MONTHS                |
| DATEDIFF         | date subtraction / MONTHS_BETWEEN            |
| NEWID()          | SYS_GUID()                                   |
| SCOPE_IDENTITY() | sequence.CURRVAL or identity return handling |

---

# DDL Conversion Considerations

Review:

* Schema names
* Table names
* Column names
* Reserved keywords
* Maximum identifier length
* Data type compatibility
* Default expressions
* Identity columns
* Constraints
* Indexes
* Views

---

# Constraint Migration

Review:

* Primary keys
* Foreign keys
* Unique constraints
* Check constraints
* Default constraints
* NOT NULL constraints

Foreign keys may be created after data load to reduce load failures.

---

# Index Migration

SQL Server clustered indexes do not directly map to Oracle clustered indexes.

Review:

* B-tree indexes
* Unique indexes
* Composite indexes
* Function-based indexes
* Bitmap indexes
* Included columns
* Filtered indexes

Oracle bitmap indexes may be useful for low-cardinality analytical workloads but should be avoided for high-concurrency OLTP tables.

---

# Stored Procedure Migration

SQL Server stored procedures written in T-SQL must be converted to Oracle PL/SQL.

Review:

* Variable declarations
* Temporary tables
* Table variables
* Cursors
* TRY...CATCH blocks
* Dynamic SQL
* Transactions
* Error handling
* Return values
* Output parameters

High-complexity procedures should be manually reviewed and tested.

---

# Temporary Table Differences

SQL Server uses local temporary tables:

```sql
#temp_table
```

Oracle commonly uses:

```sql
GLOBAL TEMPORARY TABLE
```

Review session-level and transaction-level data retention behavior.

---

# Transaction Handling

Review differences in:

* Autocommit behavior
* Explicit commits
* Savepoints
* Rollback behavior
* Locking
* Isolation levels

Oracle does not support SQL Server-style nested transactions in the same way.

---

# Data Migration Considerations

Review:

* Character encoding
* Date/time precision
* Numeric precision
* Large object migration
* Identity/sequence values
* Parent-child load order
* Batch size
* Rejected records

---

# Validation Checklist

After migration, verify:

* Table counts
* Column counts
* Row counts
* Data type mappings
* NULL counts
* Duplicate counts
* Min/max values
* Aggregate totals
* Constraints
* Indexes
* Stored procedure outputs
* Application smoke tests

---

# Common Risks

* T-SQL logic not directly compatible with PL/SQL.
* SQL Server identity logic not preserved.
* String concatenation differences.
* Date/time behavior differences.
* Temporary table behavior differences.
* Clustered index assumptions.
* Data truncation due to length differences.
* Character encoding issues.
* Performance degradation after migration.

---

# Best Practices

* Perform a full assessment before conversion.
* Separate schema migration from data migration.
* Convert and test stored procedures in phases.
* Use automated validation scripts.
* Load data before creating secondary indexes where practical.
* Gather Oracle optimizer statistics after data load.
* Test application workflows before cutover.
* Maintain rollback readiness until business sign-off.

---

# Related Documents

* Database Compatibility Guide
* Data Type Mapping Guide
* DDL Migration Guide
* DML Migration Guide
* Stored Procedure Migration Guide
* Function Mapping Guide
* Row Count Validation
* Checksum Validation
* Rollback Strategy
