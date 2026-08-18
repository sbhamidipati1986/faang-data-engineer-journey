# Trigger Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating database triggers between supported relational database management systems (RDBMS). It covers trigger types, compatibility assessment, conversion strategies, validation, performance considerations, and best practices.

---

# Scope

This guide covers:

* BEFORE Triggers
* AFTER Triggers
* INSTEAD OF Triggers
* Row-level Triggers
* Statement-level Triggers
* DML Triggers
* DDL Triggers
* Database Event Triggers
* Audit Triggers

---

# Migration Objectives

The objectives of trigger migration are to:

* Preserve business rules.
* Maintain data integrity.
* Ensure application compatibility.
* Preserve auditing behavior.
* Minimize performance impact.

---

# Trigger Migration Workflow

```text
Inventory Triggers
        ↓
Analyze Dependencies
        ↓
Classify Trigger Type
        ↓
Convert Syntax
        ↓
Deploy Trigger
        ↓
Compile
        ↓
Functional Testing
        ↓
Performance Testing
```

---

# Trigger Inventory

Collect:

* Trigger name
* Schema
* Parent table
* Trigger type
* Trigger timing
* Trigger events
* Trigger body
* Dependencies
* Enabled/Disabled status

---

# Trigger Types

## BEFORE Trigger

Executes before the triggering event.

Typical uses:

* Data validation
* Default values
* Business rule enforcement

---

## AFTER Trigger

Executes after the triggering event.

Typical uses:

* Auditing
* Logging
* Notifications
* Synchronization

---

## INSTEAD OF Trigger

Executes instead of the triggering operation.

Commonly used on:

* Views
* Complex update logic

Not all databases support INSTEAD OF triggers in the same way.

---

## Row-Level Trigger

Executes once for each affected row.

Review:

* Performance
* Large batch operations
* Locking

---

## Statement-Level Trigger

Executes once for the SQL statement.

Typically used for:

* Logging
* Auditing
* Security

---

# Database-Specific Considerations

## SQL Server

Supports:

* AFTER triggers
* INSTEAD OF triggers
* DDL triggers
* Database triggers

Uses:

* inserted table
* deleted table

---

## Oracle

Supports:

* BEFORE triggers
* AFTER triggers
* INSTEAD OF triggers
* Compound triggers
* Database event triggers

Uses:

* :NEW
* :OLD

---

## PostgreSQL

Supports:

* BEFORE triggers
* AFTER triggers
* INSTEAD OF triggers (views)
* Row-level triggers
* Statement-level triggers

Uses:

* NEW
* OLD

Trigger logic is typically implemented using PL/pgSQL functions.

---

## MySQL

Supports:

* BEFORE triggers
* AFTER triggers

Does not support:

* INSTEAD OF triggers
* Statement-level triggers

Uses:

* NEW
* OLD

---

# Dependency Analysis

Identify dependencies on:

* Tables
* Views
* Stored procedures
* Functions
* Sequences
* Other triggers

Deploy dependent objects before creating triggers.

---

# Trigger Logic Review

Review:

* Business rules
* Data validation
* Auditing logic
* Dynamic SQL
* Exception handling
* Transactions
* Recursive trigger behavior

---

# Performance Considerations

Review:

* Trigger execution frequency
* Batch processing impact
* Locking
* Deadlocks
* Recursive execution
* Long-running logic

Avoid heavy business processing inside triggers whenever possible.

---

# Validation Checklist

Verify:

* Trigger created successfully.
* Trigger compiles.
* Trigger fires correctly.
* INSERT operations behave correctly.
* UPDATE operations behave correctly.
* DELETE operations behave correctly.
* Auditing works.
* No unexpected recursion occurs.
* Performance is acceptable.

---

# Common Migration Issues

Examples include:

* Unsupported trigger type.
* Different timing semantics.
* NEW/OLD syntax differences.
* inserted/deleted table differences.
* Recursive trigger behavior.
* Transaction handling differences.
* Performance degradation.
* Permission issues.

Document all migration issues before production deployment.

---

# Best Practices

* Inventory all triggers before migration.
* Minimize business logic inside triggers.
* Convert and test triggers individually.
* Validate audit data after migration.
* Monitor trigger execution time.
* Disable unnecessary triggers during bulk loading if business rules permit.
* Keep trigger definitions under version control.

---

# Related Documents

* DDL Migration Guide
* Stored Procedure Migration Guide
* Constraint Migration Guide
* Function Mapping Guide
* Validation Checklist
* Performance Tuning Guide
* Rollback Strategy
