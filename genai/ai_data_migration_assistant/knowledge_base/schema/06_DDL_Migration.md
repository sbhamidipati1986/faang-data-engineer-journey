# DDL Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidelines for migrating Data Definition Language (DDL) objects between supported relational database management systems (RDBMS). It covers schema objects, syntax differences, compatibility considerations, and validation steps required during schema migration.

---

# Scope

This guide applies to the migration of:

* Schemas
* Tables
* Columns
* Data types
* Constraints
* Primary keys
* Foreign keys
* Unique constraints
* Check constraints
* Default constraints
* Indexes
* Sequences
* Identity columns
* Views
* Synonyms
* Comments

Stored procedures, functions, and triggers are covered in separate documents.

---

# DDL Migration Workflow

```text
Extract Source DDL
        ↓
Analyze Object Dependencies
        ↓
Convert Syntax
        ↓
Review Data Types
        ↓
Create Target Objects
        ↓
Validate Schema
        ↓
Resolve Errors
        ↓
Approve Migration
```

---

# Schema Migration

## Objective

Create database schemas in the target system before creating dependent objects.

### Checklist

* Create schemas.
* Validate schema names.
* Review naming conventions.
* Verify owner assignments.
* Grant required privileges.

---

# Table Migration

## Objective

Create equivalent tables in the target database.

### Review

* Table names
* Column names
* Column order
* Data types
* NULLability
* Default values
* Generated columns
* Identity columns

---

# Column Migration

Review each column for:

* Data type compatibility
* Length
* Precision
* Scale
* NULL constraints
* Default values
* Character encoding

---

# Constraint Migration

The following constraints should be migrated:

* PRIMARY KEY
* FOREIGN KEY
* UNIQUE
* CHECK
* DEFAULT

Review unsupported constraint features before deployment.

---

# Identity and Sequence Migration

Different databases generate keys differently.

Examples:

* SQL Server → IDENTITY
* PostgreSQL → GENERATED AS IDENTITY
* Oracle → IDENTITY or SEQUENCE
* MySQL → AUTO_INCREMENT

Application code depending on identity values should be validated after migration.

---

# Index Migration

Review:

* Clustered indexes
* Non-clustered indexes
* Composite indexes
* Unique indexes
* Function-based indexes
* Bitmap indexes (Oracle)

Not all index types are supported across databases.

---

# View Migration

Review:

* SQL syntax
* Function compatibility
* JOIN syntax
* Aggregate functions
* Vendor-specific extensions

Validate view results after migration.

---

# Sequence Migration

Review:

* Starting value
* Increment value
* Cache size
* Cycle option
* Maximum value
* Minimum value

Ensure application code references the new sequence correctly.

---

# Naming Conventions

Review:

* Maximum identifier length
* Reserved keywords
* Case sensitivity
* Quoted identifiers
* Special characters

Rename objects if required to meet target database rules.

---

# Dependency Analysis

Before deployment, identify dependencies between:

* Tables
* Views
* Foreign keys
* Stored procedures
* Functions
* Triggers
* Synonyms

Deploy objects in dependency order.

---

# Common Migration Issues

Examples include:

* Unsupported data types
* Reserved keywords
* Identifier length limitations
* Missing schemas
* Invalid default expressions
* Incompatible identity implementation
* Unsupported index features
* Invalid view definitions

Each issue should be documented and resolved before production deployment.

---

# Validation Checklist

After DDL migration, verify:

* All schemas created successfully.
* Table count matches the source.
* Column definitions match.
* Data types are correct.
* Constraints are present.
* Indexes are created.
* Views compile successfully.
* Sequences function correctly.
* Object ownership is correct.

---

# Best Practices

* Review generated DDL before execution.
* Create objects in dependency order.
* Separate schema creation from data loading.
* Keep migration scripts under version control.
* Automate schema validation where possible.
* Test DDL scripts in a non-production environment before deployment.

---

# Related Documents

* Database Compatibility Guide
* Data Type Mapping Guide
* DML Migration Guide
* Constraint Migration Guide
* Index Migration Guide
* Stored Procedure Migration Guide
* Validation Checklist
