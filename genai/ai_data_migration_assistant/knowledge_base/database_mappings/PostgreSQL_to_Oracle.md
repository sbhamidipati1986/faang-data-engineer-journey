# PostgreSQL to Oracle Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating databases from PostgreSQL to Oracle Database. It covers compatibility assessment, schema conversion, data type mapping, SQL syntax differences, PL/pgSQL to PL/SQL conversion, data migration, validation, and performance tuning.

---

# Migration Complexity

PostgreSQL to Oracle migration is generally considered **High Complexity** due to differences in:

* Data types
* SQL syntax
* PL/pgSQL vs PL/SQL
* JSON support
* Arrays
* Sequences and identity columns
* Transaction behavior
* Index implementations
* Extension support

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
Procedure Conversion
    ↓
Validation
    ↓
Performance Testing
    ↓
Cutover
```

---

# Compatibility Assessment

Review:

* PostgreSQL version
* Oracle version
* Database size
* Schemas
* Tables
* Views
* Materialized views
* Functions
* Procedures
* Triggers
* Sequences
* Extensions
* JSON usage
* Arrays
* Partitioning
* Full-text search
* Foreign Data Wrappers (FDW)

Identify PostgreSQL-specific features that require redesign.

---

# Data Type Mapping

| PostgreSQL       | Oracle                             | Notes                     |
| ---------------- | ---------------------------------- | ------------------------- |
| SMALLINT         | NUMBER(5)                          |                           |
| INTEGER          | NUMBER(10)                         |                           |
| BIGINT           | NUMBER(19)                         |                           |
| NUMERIC(p,s)     | NUMBER(p,s)                        |                           |
| REAL             | BINARY_FLOAT                       |                           |
| DOUBLE PRECISION | BINARY_DOUBLE                      |                           |
| CHAR             | CHAR                               |                           |
| VARCHAR          | VARCHAR2                           |                           |
| TEXT             | CLOB                               |                           |
| BOOLEAN          | NUMBER(1)                          | 1=True, 0=False           |
| DATE             | DATE                               |                           |
| TIMESTAMP        | TIMESTAMP                          |                           |
| TIME             | INTERVAL DAY TO SECOND or VARCHAR2 | Review application usage  |
| UUID             | RAW(16) or VARCHAR2(36)            |                           |
| BYTEA            | BLOB                               |                           |
| JSON             | CLOB or JSON (Oracle 21c+)         |                           |
| JSONB            | JSON or CLOB                       | Manual review recommended |
| XML              | XMLTYPE                            |                           |
| ARRAY            | Child table or collection          | Requires redesign         |

---

# Identity and Sequence Mapping

PostgreSQL:

```sql
GENERATED ALWAYS AS IDENTITY
```

Oracle:

```sql
GENERATED ALWAYS AS IDENTITY
```

or

```sql
CREATE SEQUENCE sequence_name;
```

Review application code that references sequence values directly.

---

# SQL Syntax Mapping

| PostgreSQL        | Oracle                          |
| ----------------- | ------------------------------- |
| CURRENT_TIMESTAMP | SYSTIMESTAMP                    |
| NOW()             | SYSDATE or SYSTIMESTAMP         |
| COALESCE()        | COALESCE() or NVL()             |
| LENGTH()          | LENGTH()                        |
| LIMIT n           | FETCH FIRST n ROWS ONLY         |
| OFFSET            | OFFSET                          |
| STRING_AGG()      | LISTAGG()                       |
| ILIKE             | UPPER(column) LIKE UPPER(value) |
| RETURNING         | RETURNING INTO                  |

---

# Schema Migration

Review:

* Schemas
* Tables
* Data types
* Constraints
* Indexes
* Views
* Materialized views
* Sequences
* Synonyms

Deploy dependent objects in the correct order.

---

# Constraint Migration

Review:

* Primary keys
* Foreign keys
* Unique constraints
* Check constraints
* Default values
* NOT NULL constraints

Validate referential integrity after migration.

---

# Index Migration

Review:

* B-tree indexes
* Expression indexes
* Partial indexes
* Composite indexes
* GIN indexes
* GiST indexes
* BRIN indexes

Oracle does not support every PostgreSQL index type directly. Alternative indexing strategies may be required.

---

# Function and Procedure Migration

Convert PL/pgSQL to PL/SQL.

Review:

* Variables
* Loops
* Exception handling
* Dynamic SQL
* Cursor usage
* Temporary tables
* Transactions
* Record types

Compile and unit test all converted code.

---

# PostgreSQL Extensions

Review use of extensions such as:

* PostGIS
* pgcrypto
* pg_trgm
* hstore
* citext
* uuid-ossp

Oracle equivalents may not exist and could require redesign.

---

# JSON Migration

Review:

* JSON storage
* JSON indexing
* JSON functions
* JSON path expressions

Oracle 21c and later provide native JSON support. Earlier versions may require CLOB storage.

---

# Data Migration

Review:

* Character encoding
* LOB migration
* UUID conversion
* Array handling
* JSON handling
* Batch size
* Parent-child loading
* Rejected records

---

# Validation Checklist

Verify:

* Schema objects
* Row counts
* Data types
* NULL counts
* Aggregate values
* Constraints
* Indexes
* Procedures
* Functions
* JSON data
* Application functionality

---

# Performance Tuning

After migration:

* Gather optimizer statistics.
* Review execution plans.
* Rebuild indexes where required.
* Tune Oracle memory parameters.
* Monitor wait events.
* Validate query response times.

---

# Common Migration Risks

* ARRAY data types requiring redesign.
* PostgreSQL extensions with no Oracle equivalent.
* JSONB functionality differences.
* Index type incompatibilities.
* PL/pgSQL syntax differences.
* Sequence usage differences.
* Query optimizer behavior.
* Character encoding issues.

---

# Best Practices

* Assess PostgreSQL extensions before planning.
* Review all JSON and ARRAY usage.
* Convert procedural code in phases.
* Validate all business-critical reports.
* Gather Oracle statistics immediately after loading.
* Perform production-like performance testing.
* Maintain rollback readiness until migration approval.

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
