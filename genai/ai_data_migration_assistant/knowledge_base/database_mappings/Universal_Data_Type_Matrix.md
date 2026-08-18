# Universal Data Type Matrix

**Version:** 1.0

---

# Purpose

This document provides a universal data type comparison matrix across SQL Server, Oracle, PostgreSQL, and MySQL. It helps migration teams quickly identify equivalent data types and areas requiring manual review during schema conversion.

---

# Numeric Types

| Generic Type   | SQL Server   | Oracle        | PostgreSQL       | MySQL         | Notes                            |
| -------------- | ------------ | ------------- | ---------------- | ------------- | -------------------------------- |
| Small integer  | SMALLINT     | NUMBER(5)     | SMALLINT         | SMALLINT      |                                  |
| Integer        | INT          | NUMBER(10)    | INTEGER          | INT           |                                  |
| Large integer  | BIGINT       | NUMBER(19)    | BIGINT           | BIGINT        |                                  |
| Decimal        | DECIMAL(p,s) | NUMBER(p,s)   | NUMERIC(p,s)     | DECIMAL(p,s)  | Preserve precision and scale.    |
| Floating point | FLOAT        | BINARY_DOUBLE | DOUBLE PRECISION | DOUBLE        | Validate precision.              |
| Money          | MONEY        | NUMBER(19,4)  | NUMERIC(19,4)    | DECIMAL(19,4) | Validate financial calculations. |

---

# Character Types

| Generic Type       | SQL Server    | Oracle    | PostgreSQL | MySQL    | Notes                                |
| ------------------ | ------------- | --------- | ---------- | -------- | ------------------------------------ |
| Fixed string       | CHAR          | CHAR      | CHAR       | CHAR     |                                      |
| Variable string    | VARCHAR       | VARCHAR2  | VARCHAR    | VARCHAR  |                                      |
| Unicode string     | NVARCHAR      | NVARCHAR2 | VARCHAR    | VARCHAR  | PostgreSQL uses UTF-8 encoding.      |
| Large text         | VARCHAR(MAX)  | CLOB      | TEXT       | LONGTEXT | Manual review for very large values. |
| Large Unicode text | NVARCHAR(MAX) | NCLOB     | TEXT       | LONGTEXT | Validate encoding.                   |

---

# Date and Time Types

| Generic Type             | SQL Server     | Oracle                   | PostgreSQL  | MySQL       | Notes                         |
| ------------------------ | -------------- | ------------------------ | ----------- | ----------- | ----------------------------- |
| Date                     | DATE           | DATE                     | DATE        | DATE        | Oracle DATE can include time. |
| Date time                | DATETIME       | TIMESTAMP                | TIMESTAMP   | DATETIME    | Validate precision.           |
| High precision timestamp | DATETIME2      | TIMESTAMP                | TIMESTAMP   | DATETIME(6) |                               |
| Time                     | TIME           | INTERVAL DAY TO SECOND   | TIME        | TIME        | Oracle requires review.       |
| Timestamp with timezone  | DATETIMEOFFSET | TIMESTAMP WITH TIME ZONE | TIMESTAMPTZ | TIMESTAMP   | Validate timezone behavior.   |

---

# Boolean Types

| Generic Type | SQL Server | Oracle    | PostgreSQL | MySQL                | Notes                          |
| ------------ | ---------- | --------- | ---------- | -------------------- | ------------------------------ |
| Boolean      | BIT        | NUMBER(1) | BOOLEAN    | BOOLEAN / TINYINT(1) | Standardize TRUE/FALSE or 0/1. |

---

# Binary and LOB Types

| Generic Type    | SQL Server     | Oracle | PostgreSQL | MySQL     | Notes                              |
| --------------- | -------------- | ------ | ---------- | --------- | ---------------------------------- |
| Binary          | BINARY         | RAW    | BYTEA      | BINARY    |                                    |
| Variable binary | VARBINARY      | RAW    | BYTEA      | VARBINARY |                                    |
| Large binary    | VARBINARY(MAX) | BLOB   | BYTEA      | LONGBLOB  |                                    |
| Image/BLOB      | IMAGE          | BLOB   | BYTEA      | LONGBLOB  | IMAGE is deprecated in SQL Server. |

---

# Identifier and Special Types

| Generic Type | SQL Server       | Oracle                 | PostgreSQL   | MySQL                   | Notes                   |
| ------------ | ---------------- | ---------------------- | ------------ | ----------------------- | ----------------------- |
| UUID         | UNIQUEIDENTIFIER | RAW(16) / VARCHAR2(36) | UUID         | CHAR(36)                | Validate format.        |
| JSON         | NVARCHAR(MAX)    | JSON / CLOB            | JSONB / JSON | JSON                    | Review query behavior.  |
| XML          | XML              | XMLTYPE                | XML          | TEXT / XML-like storage | Manual review required. |

---

# Auto-Generated Keys

| Database   | Common Implementation |
| ---------- | --------------------- |
| SQL Server | IDENTITY              |
| Oracle     | IDENTITY or SEQUENCE  |
| PostgreSQL | GENERATED AS IDENTITY |
| MySQL      | AUTO_INCREMENT        |

---

# Manual Review Required

The following types usually require manual assessment:

* SQL Server `SQL_VARIANT`
* SQL Server `HIERARCHYID`
* Oracle `XMLTYPE`
* Oracle `UROWID`
* PostgreSQL `ARRAY`
* PostgreSQL `JSONB`
* PostgreSQL extension-specific types
* MySQL `ENUM`
* MySQL `SET`

---

# Validation Checklist

After data type conversion, verify:

* Column data type
* Length
* Precision
* Scale
* NULLability
* Default values
* Date/time precision
* Unicode behavior
* Large object behavior
* Application compatibility

---

# Related Documents

* Data Type Mapping Guide
* Database Compatibility Guide
* SQLServer to PostgreSQL Migration Guide
* SQLServer to Oracle Migration Guide
* Oracle to PostgreSQL Migration Guide
* PostgreSQL to Oracle Migration Guide
* MySQL to SQL Server Migration Guide
