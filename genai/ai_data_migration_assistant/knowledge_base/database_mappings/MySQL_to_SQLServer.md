# MySQL to SQL Server Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating databases from MySQL to Microsoft SQL Server. It covers compatibility assessment, schema conversion, data type mapping, SQL syntax differences, stored procedure migration, data migration, validation, performance tuning, and best practices.

---

# Migration Complexity

MySQL to SQL Server migration is generally considered **Medium Complexity**.

Complexity depends on:

* Storage engine usage
* Triggers
* Stored procedures
* Views
* Generated columns
* Character encoding
* Application dependencies
* Full-text search
* Partitioning

---

# Migration Workflow

```text
Discovery
    ↓
Assessment
    ↓
Schema Conversion
    ↓
Data Type Mapping
    ↓
Data Migration
    ↓
Stored Procedure Conversion
    ↓
Validation
    ↓
Performance Testing
    ↓
Production Cutover
```

---

# Compatibility Assessment

Review:

* MySQL version
* SQL Server version
* Database size
* Storage engine (InnoDB, MyISAM, etc.)
* Schemas
* Tables
* Views
* Triggers
* Procedures
* Functions
* Events
* Partitions
* Character set
* Collation
* Foreign keys
* Full-text indexes

Document MySQL-specific features requiring redesign.

---

# Data Type Mapping

| MySQL           | SQL Server                      | Notes                              |
| --------------- | ------------------------------- | ---------------------------------- |
| TINYINT         | TINYINT                         | Often used as BOOLEAN in MySQL     |
| SMALLINT        | SMALLINT                        |                                    |
| MEDIUMINT       | INT                             | SQL Server has no MEDIUMINT        |
| INT             | INT                             |                                    |
| BIGINT          | BIGINT                          |                                    |
| DECIMAL(p,s)    | DECIMAL(p,s)                    |                                    |
| FLOAT           | FLOAT                           | Review precision                   |
| DOUBLE          | FLOAT(53)                       |                                    |
| CHAR            | CHAR                            |                                    |
| VARCHAR         | VARCHAR                         |                                    |
| TEXT            | VARCHAR(MAX)                    |                                    |
| MEDIUMTEXT      | VARCHAR(MAX)                    |                                    |
| LONGTEXT        | VARCHAR(MAX)                    |                                    |
| BLOB            | VARBINARY(MAX)                  |                                    |
| LONGBLOB        | VARBINARY(MAX)                  |                                    |
| DATE            | DATE                            |                                    |
| DATETIME        | DATETIME2                       | Prefer DATETIME2                   |
| TIMESTAMP       | DATETIME2                       | Behavior differs between databases |
| TIME            | TIME                            |                                    |
| YEAR            | SMALLINT                        |                                    |
| ENUM            | VARCHAR                         | Requires validation                |
| SET             | VARCHAR                         | Manual redesign recommended        |
| JSON            | NVARCHAR(MAX) or JSON functions | SQL Server stores JSON as text     |
| UUID (CHAR(36)) | UNIQUEIDENTIFIER                |                                    |

---

# AUTO_INCREMENT Mapping

MySQL:

```sql
AUTO_INCREMENT
```

SQL Server:

```sql
IDENTITY(1,1)
```

Verify seed values after migration.

---

# SQL Syntax Mapping

| MySQL          | SQL Server              |
| -------------- | ----------------------- |
| NOW()          | GETDATE()               |
| IFNULL()       | ISNULL()                |
| CONCAT()       | CONCAT()                |
| LENGTH()       | LEN()                   |
| LIMIT          | TOP or OFFSET FETCH     |
| UUID()         | NEWID()                 |
| CURDATE()      | CAST(GETDATE() AS DATE) |
| CURTIME()      | CAST(GETDATE() AS TIME) |
| SUBSTRING()    | SUBSTRING()             |
| GROUP_CONCAT() | STRING_AGG()            |

---

# Schema Migration

Review:

* Schemas
* Tables
* Columns
* Data types
* Constraints
* Defaults
* Identity columns
* Indexes
* Views

Create objects in dependency order.

---

# Constraint Migration

Review:

* Primary keys
* Foreign keys
* Unique constraints
* Check constraints
* Default constraints
* NOT NULL constraints

Validate referential integrity after migration.

---

# Index Migration

Review:

* Clustered indexes
* Non-clustered indexes
* Composite indexes
* Full-text indexes
* Spatial indexes

MySQL storage engine behavior may differ from SQL Server indexing.

---

# Stored Procedure Migration

Convert MySQL procedures to T-SQL.

Review:

* Variables
* Loops
* IF statements
* Cursors
* Dynamic SQL
* Error handling
* Transactions
* Temporary tables

Compile and unit test converted procedures.

---

# MySQL-Specific Features

Review:

* Storage engines
* Events
* ENUM
* SET
* Generated columns
* Partitioning
* Full-text search
* Spatial data
* JSON functions

Some features require redesign or SQL Server alternatives.

---

# Data Migration

Review:

* Character encoding
* Unicode conversion
* AUTO_INCREMENT values
* Date/time behavior
* JSON migration
* Batch size
* Parent-child load order
* Rejected records

---

# Validation Checklist

Verify:

* Object counts
* Row counts
* Data types
* NULL counts
* Aggregate values
* Constraints
* Indexes
* Procedures
* Views
* Application functionality

---

# Performance Tuning

After migration:

* Update statistics.
* Rebuild or reorganize indexes.
* Review execution plans.
* Configure maintenance jobs.
* Tune TempDB if required.
* Benchmark critical queries.

---

# Common Migration Risks

* ENUM and SET types require redesign.
* TIMESTAMP behavior differs.
* Character set conversion issues.
* Storage engine differences.
* JSON implementation differences.
* AUTO_INCREMENT mapping issues.
* Query performance regressions.
* Full-text search differences.

---

# Best Practices

* Standardize character encoding before migration.
* Review all MySQL-specific data types.
* Test stored procedures thoroughly.
* Validate AUTO_INCREMENT values.
* Benchmark business-critical queries.
* Automate validation scripts.
* Maintain rollback readiness until production acceptance.

---

# Related Documents

* Database Compatibility Guide
* Data Type Mapping Guide
* DDL Migration Guide
* DML Migration Guide
* Stored Procedure Migration Guide
* Function Mapping Guide
* Validation Checklist
* Performance Tuning Guide
* Rollback Strategy
