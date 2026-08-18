# Index Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating database indexes between supported relational database management systems (RDBMS). It explains index types, migration strategies, platform differences, deployment order, and validation practices to ensure query performance after migration.

---

# Scope

This guide covers:

* Clustered indexes
* Non-clustered indexes
* Unique indexes
* Composite indexes
* Function-based indexes
* Bitmap indexes
* Full-text indexes
* Filtered/Partial indexes
* Index storage options
* Index maintenance
* Index validation

---

# Objectives

The objectives of index migration are to:

* Preserve query performance.
* Maintain uniqueness where required.
* Support application workloads.
* Minimize migration time.
* Reduce post-migration tuning effort.

---

# Index Migration Workflow

```text
Extract Index Definitions
          ↓
Analyze Query Workloads
          ↓
Review Target Database Features
          ↓
Convert Index Definitions
          ↓
Load Data
          ↓
Create Indexes
          ↓
Collect Statistics
          ↓
Validate Query Performance
```

---

# Index Types

## Clustered Index

### Purpose

Determines the physical ordering of table data.

### Migration Considerations

* SQL Server supports clustered indexes.
* PostgreSQL uses heap tables but supports CLUSTER operations.
* Oracle stores data independently of indexes.
* MySQL behavior depends on the storage engine (for example, InnoDB clusters data by the primary key).

Review application assumptions about physical row ordering.

---

## Non-Clustered Index

### Purpose

Provides additional access paths for queries.

### Migration Considerations

* Preserve indexed columns.
* Preserve column order.
* Review included columns if the target database does not support them.

---

## Unique Index

### Purpose

Ensures indexed values remain unique.

### Migration Considerations

* Remove duplicate data before migration.
* Verify NULL handling differences across databases.
* Validate uniqueness after deployment.

---

## Composite Index

### Purpose

Indexes multiple columns together.

### Migration Considerations

* Preserve column order.
* Review query patterns.
* Validate selectivity.

---

## Function-Based Index

### Purpose

Indexes expressions or functions.

### Migration Considerations

* Verify that equivalent functionality exists in the target database.
* Rewrite expressions where necessary.
* Test query execution plans.

---

## Bitmap Index

### Purpose

Optimized for low-cardinality columns in analytical workloads.

### Migration Considerations

* Oracle supports bitmap indexes.
* Most OLTP databases do not support bitmap indexes in the same way.
* Replace with B-tree indexes where appropriate.

---

## Full-Text Index

### Purpose

Supports efficient text searching.

### Migration Considerations

Review:

* Supported search engine
* Language configuration
* Stop words
* Stemming behavior
* Ranking algorithms

---

## Filtered / Partial Index

### Purpose

Indexes only rows matching a condition.

### Migration Considerations

* SQL Server supports filtered indexes.
* PostgreSQL supports partial indexes.
* Oracle alternatives may require function-based indexes or materialized views.

Review query patterns before migration.

---

# Index Deployment Strategy

Recommended sequence:

1. Create tables.
2. Load data.
3. Create primary key indexes.
4. Create unique indexes.
5. Create secondary indexes.
6. Collect optimizer statistics.
7. Validate execution plans.

Avoid creating all indexes before bulk loading unless required by business rules.

---

# Statistics Collection

After index creation:

* Gather optimizer statistics.
* Update table statistics.
* Update index statistics.
* Verify query optimizer usage.

Statistics are essential for accurate execution plans.

---

# Performance Validation

Validate:

* Query response times.
* Execution plans.
* Index usage.
* Scan vs seek operations.
* Join performance.
* Sort performance.

Compare representative workloads before and after migration.

---

# Common Migration Issues

Examples include:

* Missing indexes.
* Duplicate indexes.
* Incorrect column order.
* Unsupported index types.
* Poor execution plans.
* Increased table scans.
* Outdated statistics.
* Excessive index maintenance overhead.

Investigate and resolve these issues before production cutover.

---

# Validation Checklist

Verify:

* Expected number of indexes created.
* Primary key indexes present.
* Unique indexes enforced.
* Composite indexes preserve column order.
* Statistics collected.
* Query execution plans reviewed.
* Performance targets achieved.

---

# Best Practices

* Create indexes after bulk data loads whenever practical.
* Remove redundant indexes before migration.
* Validate index usage with production-like workloads.
* Monitor index fragmentation after migration.
* Rebuild or reorganize indexes if required.
* Document all manual index changes.

---

# Related Documents

* DDL Migration Guide
* Constraint Migration Guide
* Performance Tuning Guide
* Validation Checklist
* Database Compatibility Guide
* Rollback Strategy
