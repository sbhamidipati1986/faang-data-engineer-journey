# Data Type Mapping Guide

**Version:** 1.0

---

# Purpose

This document provides recommended data type mappings between supported relational database management systems (RDBMS). It serves as a reference during schema migration and should be used with the Database Compatibility Guide.

Where an exact equivalent does not exist, the migration team should review the recommendation and validate application behavior after migration.

---

# Supported Platforms

* Microsoft SQL Server
* Oracle Database
* PostgreSQL
* MySQL

---

# General Mapping Principles

* Preserve data accuracy over storage optimization.
* Avoid narrowing data types.
* Validate precision and scale for numeric columns.
* Verify character encoding during migration.
* Test date and timestamp behavior.
* Review application dependencies before changing data types.

---

# Integer Types

| SQL Server | PostgreSQL | Oracle     | MySQL    | Notes                         |
| ---------- | ---------- | ---------- | -------- | ----------------------------- |
| TINYINT    | SMALLINT   | NUMBER(3)  | TINYINT  | Oracle does not have TINYINT. |
| SMALLINT   | SMALLINT   | NUMBER(5)  | SMALLINT |                               |
| INT        | INTEGER    | NUMBER(10) | INT      |                               |
| BIGINT     | BIGINT     | NUMBER(19) | BIGINT   |                               |

---

# Decimal Types

| SQL Server   | PostgreSQL    | Oracle       | MySQL         |
| ------------ | ------------- | ------------ | ------------- |
| DECIMAL(p,s) | NUMERIC(p,s)  | NUMBER(p,s)  | DECIMAL(p,s)  |
| NUMERIC(p,s) | NUMERIC(p,s)  | NUMBER(p,s)  | NUMERIC(p,s)  |
| MONEY        | NUMERIC(19,4) | NUMBER(19,4) | DECIMAL(19,4) |
| SMALLMONEY   | NUMERIC(10,4) | NUMBER(10,4) | DECIMAL(10,4) |

---

# Character Types

| SQL Server    | PostgreSQL | Oracle    | MySQL    |
| ------------- | ---------- | --------- | -------- |
| CHAR          | CHAR       | CHAR      | CHAR     |
| VARCHAR       | VARCHAR    | VARCHAR2  | VARCHAR  |
| VARCHAR(MAX)  | TEXT       | CLOB      | LONGTEXT |
| NCHAR         | CHAR       | NCHAR     | NCHAR    |
| NVARCHAR      | VARCHAR    | NVARCHAR2 | VARCHAR  |
| NVARCHAR(MAX) | TEXT       | NCLOB     | LONGTEXT |
| TEXT          | TEXT       | CLOB      | TEXT     |

---

# Date and Time Types

| SQL Server    | PostgreSQL | Oracle                         | MySQL    |
| ------------- | ---------- | ------------------------------ | -------- |
| DATE          | DATE       | DATE                           | DATE     |
| DATETIME      | TIMESTAMP  | TIMESTAMP                      | DATETIME |
| DATETIME2     | TIMESTAMP  | TIMESTAMP                      | DATETIME |
| SMALLDATETIME | TIMESTAMP  | DATE                           | DATETIME |
| TIME          | TIME       | INTERVAL DAY TO SECOND or DATE | TIME     |

---

# Boolean Types

| SQL Server | PostgreSQL | Oracle    | MySQL                |
| ---------- | ---------- | --------- | -------------------- |
| BIT        | BOOLEAN    | NUMBER(1) | BOOLEAN / TINYINT(1) |

---

# Binary Types

| SQL Server     | PostgreSQL | Oracle | MySQL     |
| -------------- | ---------- | ------ | --------- |
| BINARY         | BYTEA      | RAW    | BINARY    |
| VARBINARY      | BYTEA      | RAW    | VARBINARY |
| VARBINARY(MAX) | BYTEA      | BLOB   | LONGBLOB  |
| IMAGE          | BYTEA      | BLOB   | LONGBLOB  |

---

# Large Object Types

| SQL Server | PostgreSQL | Oracle | MySQL    |
| ---------- | ---------- | ------ | -------- |
| TEXT       | TEXT       | CLOB   | TEXT     |
| NTEXT      | TEXT       | NCLOB  | LONGTEXT |
| IMAGE      | BYTEA      | BLOB   | LONGBLOB |

---

# Identifier Types

| SQL Server       | PostgreSQL | Oracle                  | MySQL    |
| ---------------- | ---------- | ----------------------- | -------- |
| UNIQUEIDENTIFIER | UUID       | RAW(16) or VARCHAR2(36) | CHAR(36) |

---

# Identity Columns

| Database   | Implementation                         |
| ---------- | -------------------------------------- |
| SQL Server | IDENTITY                               |
| PostgreSQL | GENERATED ALWAYS AS IDENTITY or SERIAL |
| Oracle     | IDENTITY or SEQUENCE                   |
| MySQL      | AUTO_INCREMENT                         |

Review application logic that depends on identity generation before migration.

---

# Unsupported or Vendor-Specific Types

Examples include:

* SQL Server SQL_VARIANT
* SQL Server HIERARCHYID
* Oracle XMLTYPE
* Oracle UROWID
* PostgreSQL JSONB
* PostgreSQL ARRAY
* MySQL ENUM
* MySQL SET

These types require manual assessment before migration.

---

# Validation Checklist

After migration, verify:

* Column count
* Data type
* Precision
* Scale
* Length
* NULLability
* Default values
* Character encoding
* Sample data accuracy

---

# Best Practices

* Do not reduce numeric precision without business approval.
* Validate timestamp precision across platforms.
* Review Unicode requirements before migrating character data.
* Test all vendor-specific data types individually.
* Document every manual conversion.

---

# Related Documents

* Database Compatibility Guide
* DDL Migration Guide
* SQL Function Mapping Guide
* Stored Procedure Migration Guide
* Validation Checklist
