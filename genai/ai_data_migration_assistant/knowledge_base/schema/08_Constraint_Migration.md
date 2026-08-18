# Constraint Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating database constraints between supported relational database management systems (RDBMS). Constraints enforce data integrity and must be carefully reviewed to ensure consistent application behavior after migration.

---

# Scope

This guide covers:

* Primary Keys
* Foreign Keys
* Unique Constraints
* Check Constraints
* Default Constraints
* NOT NULL Constraints
* Constraint naming
* Constraint validation
* Constraint deployment order

---

# Constraint Migration Workflow

```text
Extract Constraint Definitions
            ↓
Analyze Dependencies
            ↓
Convert Syntax
            ↓
Deploy Constraints
            ↓
Validate Constraint Behavior
            ↓
Resolve Migration Issues
```

---

# Constraint Types

## Primary Key (PRIMARY KEY)

### Purpose

Ensures each row is uniquely identifiable.

### Migration Considerations

* Preserve uniqueness.
* Preserve column order for composite keys.
* Review clustered vs non-clustered implementation.
* Verify referenced foreign keys.

### Validation

* Primary key exists.
* Duplicate values are not present.
* Index created successfully.

---

## Foreign Key (FOREIGN KEY)

### Purpose

Maintains referential integrity between parent and child tables.

### Migration Considerations

* Create parent tables first.
* Load parent data before child data.
* Review ON DELETE and ON UPDATE actions.
* Verify referenced columns.

### Validation

* No orphan records.
* Foreign key enabled.
* Referential integrity maintained.

---

## Unique Constraint (UNIQUE)

### Purpose

Prevents duplicate values.

### Migration Considerations

* Verify duplicate data before migration.
* Review NULL handling, which differs across databases.
* Preserve business rules.

### Validation

* Duplicate values rejected.
* Existing data satisfies uniqueness.

---

## Check Constraint (CHECK)

### Purpose

Restricts values using logical expressions.

### Migration Considerations

Review:

* Supported functions.
* Expression syntax.
* Vendor-specific features.
* Boolean evaluation differences.

### Validation

* Constraint compiles.
* Invalid values rejected.
* Existing data satisfies conditions.

---

## Default Constraint (DEFAULT)

### Purpose

Provides default values when none are supplied.

### Migration Considerations

Review:

* Default expressions.
* Date/time functions.
* Sequence references.
* Vendor-specific functions.

### Validation

* Default value applied correctly.
* Application behavior unchanged.

---

## NOT NULL Constraint

### Purpose

Prevents NULL values.

### Migration Considerations

* Verify existing data.
* Ensure application compatibility.
* Review optional columns before enforcement.

### Validation

* NULL inserts rejected.
* Existing records comply.

---

# Constraint Deployment Order

Recommended order:

1. Create tables.
2. Apply PRIMARY KEY constraints.
3. Apply UNIQUE constraints.
4. Load data.
5. Apply FOREIGN KEY constraints.
6. Apply CHECK constraints.
7. Apply remaining DEFAULT constraints if deferred.

This sequence minimizes load failures and dependency issues.

---

# Constraint Naming

Review:

* Maximum identifier length.
* Reserved keywords.
* Naming conventions.
* Duplicate names.
* Case sensitivity.

Use consistent naming across environments.

---

# Dependency Analysis

Before migration, identify:

* Parent-child relationships.
* Circular dependencies.
* Self-referencing tables.
* Composite keys.
* Cascading operations.

Document dependencies before deployment.

---

# Common Migration Issues

Examples include:

* Duplicate primary keys.
* Orphan child records.
* Invalid CHECK expressions.
* Unsupported constraint syntax.
* Constraint name conflicts.
* NULL values violating NOT NULL constraints.
* Failed foreign key creation due to load order.

Each issue should be documented and resolved before production deployment.

---

# Validation Checklist

Verify:

* Primary keys created.
* Foreign keys created.
* Unique constraints enforced.
* Check constraints validated.
* Default values applied.
* NOT NULL constraints enforced.
* Constraint names match standards.
* No invalid or orphan data remains.

---

# Best Practices

* Validate source data before applying constraints.
* Load parent tables before child tables.
* Delay foreign key creation during large bulk loads when appropriate.
* Use automated validation scripts.
* Keep constraint definitions under version control.
* Test constraint behavior with representative business scenarios.

---

# Related Documents

* DDL Migration Guide
* Data Type Mapping Guide
* DML Migration Guide
* Index Migration Guide
* Validation Checklist
* Rollback Strategy
