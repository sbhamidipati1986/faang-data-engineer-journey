# Post-Migration Validation

**Version:** 1.0

---

# Purpose

This document defines the validation activities required after database migration. The goal is to confirm that the target database is complete, accurate, consistent, performant, and ready for production use.

---

# Validation Objectives

* Confirm all planned objects are migrated.
* Confirm all data is migrated correctly.
* Verify application compatibility.
* Validate performance against baseline.
* Confirm security and access controls.
* Identify and resolve post-migration issues.

---

# Validation Categories

Post-migration validation should include:

1. Schema validation
2. Data validation
3. Constraint validation
4. Index validation
5. Stored procedure validation
6. Application validation
7. Performance validation
8. Security validation
9. Business validation

---

# Schema Validation

Verify:

* All schemas exist.
* All tables exist.
* All columns exist.
* Column data types match approved mappings.
* Column lengths, precision, and scale are correct.
* NULLability matches the source.
* Default values are migrated.
* Views are created and valid.

---

# Data Validation

Verify:

* Row counts match between source and target.
* Column counts match.
* NULL counts match.
* Duplicate counts are acceptable.
* Min and max values match for numeric and date columns.
* Aggregate values match for key numeric fields.
* Checksums match where applicable.
* Sample records match business expectations.

---

# Constraint Validation

Verify:

* Primary keys exist.
* Foreign keys exist and are enabled.
* Unique constraints are enforced.
* Check constraints are valid.
* Default constraints are working.
* NOT NULL constraints are enforced.
* No orphan child records exist.

---

# Index Validation

Verify:

* Required indexes exist.
* Unique indexes enforce uniqueness.
* Composite index column order is correct.
* Statistics are updated.
* Execution plans use expected indexes.
* No critical missing indexes remain.

---

# Stored Procedure and Function Validation

Verify:

* Procedures compile successfully.
* Functions compile successfully.
* Input and output parameters are correct.
* Business logic produces expected results.
* Error handling works correctly.
* Transaction behavior is correct.
* Performance is acceptable.

---

# Application Validation

Verify:

* Application connects to target database.
* Login and authentication work.
* Critical screens load successfully.
* Create, read, update, and delete operations work.
* Reports run successfully.
* Batch jobs run successfully.
* API integrations work.
* Scheduled jobs complete successfully.

---

# Performance Validation

Compare target performance against source baseline:

* Query response time
* Batch job duration
* CPU usage
* Memory usage
* Disk I/O
* Locking/blocking
* Connection count
* Index usage
* Execution plans

---

# Security Validation

Verify:

* Users are migrated or recreated.
* Roles are configured.
* Privileges are correct.
* Sensitive data access is restricted.
* Audit logging is enabled if required.
* Encryption requirements are met.

---

# Business Validation

Business users should validate:

* Critical reports
* Dashboards
* Financial totals
* Customer records
* Order records
* Regulatory outputs
* Application workflows

Business sign-off is required before migration closure.

---

# Validation SQL Examples

## Row Count

```sql
-- Source and target should return the same count
SELECT COUNT(*) FROM schema_name.table_name;
```

## NULL Count

```sql
SELECT COUNT(*) 
FROM schema_name.table_name
WHERE column_name IS NULL;
```

## Duplicate Check

```sql
SELECT business_key, COUNT(*)
FROM schema_name.table_name
GROUP BY business_key
HAVING COUNT(*) > 1;
```

## Aggregate Check

```sql
SELECT 
    COUNT(*) AS row_count,
    MIN(created_date) AS min_created_date,
    MAX(created_date) AS max_created_date,
    SUM(amount) AS total_amount
FROM schema_name.table_name;
```

---

# Defect Handling

For each validation issue, record:

* Issue ID
* Table or object name
* Issue description
* Severity
* Root cause
* Owner
* Resolution
* Retest result
* Closure status

---

# Exit Criteria

Post-migration validation is complete when:

* Schema validation passes.
* Data validation passes.
* Critical procedures and functions pass.
* Application smoke testing passes.
* Performance is acceptable.
* Security checks pass.
* Business users provide sign-off.
* No critical or high-severity defects remain open.

---

# Deliverables

* Validation report
* Data reconciliation report
* Performance comparison report
* Defect log
* Business sign-off
* Production readiness approval

---

# Related Documents

* Migration Runbook
* Migration Checklist
* Row Count Validation
* Checksum Validation
* Data Reconciliation
* Data Quality Checks
* Performance Tuning Guide
* Cutover Guide
* Rollback Strategy
