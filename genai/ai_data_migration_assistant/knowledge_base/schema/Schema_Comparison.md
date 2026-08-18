# Schema Comparison Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for comparing database schemas before, during, and after migration. Schema comparison identifies structural differences between source and target databases to ensure migration completeness and consistency.

---

# Scope

This guide covers comparison of:

* Schemas
* Tables
* Columns
* Data types
* NULL constraints
* Default values
* Primary keys
* Foreign keys
* Unique constraints
* Check constraints
* Indexes
* Views
* Triggers
* Sequences
* Identity columns
* Stored procedures
* Functions
* Synonyms
* Materialized views

---

# Objectives

Schema comparison helps to:

* Detect missing objects.
* Detect structural differences.
* Validate migration completeness.
* Identify compatibility issues.
* Produce migration reports.
* Reduce production defects.

---

# Comparison Workflow

```text
Extract Source Metadata
          ↓
Extract Target Metadata
          ↓
Normalize Metadata
          ↓
Compare Objects
          ↓
Generate Difference Report
          ↓
Review Differences
          ↓
Approve Migration
```

---

# Metadata Collection

Collect from both source and target:

* Database name
* Version
* Schemas
* Tables
* Columns
* Constraints
* Indexes
* Views
* Triggers
* Sequences
* Stored procedures
* Functions

Metadata should be collected using system catalog views or information schema.

---

# Schema-Level Comparison

Verify:

* Schema names
* Schema owners
* Number of schemas
* Missing schemas
* Additional schemas

---

# Table Comparison

Compare:

* Table names
* Table count
* Missing tables
* Extra tables
* Table ownership

---

# Column Comparison

Verify:

* Column names
* Column order
* Data types
* Length
* Precision
* Scale
* NULLability
* Default values
* Generated columns

---

# Data Type Comparison

Identify:

* Exact matches
* Compatible conversions
* Manual review required
* Unsupported data types

Reference the Data Type Mapping Guide for approved conversions.

---

# Constraint Comparison

Compare:

* Primary keys
* Foreign keys
* Unique constraints
* Check constraints
* Default constraints
* NOT NULL constraints

Report:

* Missing constraints
* Disabled constraints
* Invalid constraints

---

# Index Comparison

Verify:

* Index names
* Indexed columns
* Column order
* Unique indexes
* Clustered indexes
* Expression indexes
* Partial indexes

---

# View Comparison

Compare:

* View names
* View definitions
* Dependencies
* Materialized views

---

# Trigger Comparison

Verify:

* Trigger names
* Trigger timing
* Trigger events
* Trigger body
* Enabled status

---

# Sequence and Identity Comparison

Compare:

* Sequence names
* Current values
* Start values
* Increment values
* Identity columns
* AUTO_INCREMENT columns

---

# Procedure and Function Comparison

Verify:

* Procedure names
* Function names
* Parameters
* Return types
* Compilation status
* Dependencies

---

# Security Comparison

Compare:

* Users
* Roles
* Permissions
* Object ownership
* Grants

---

# Difference Classification

Each difference should be classified as:

### Critical

Migration cannot proceed.

Examples:

* Missing table
* Missing primary key
* Missing foreign key

---

### Warning

Migration may proceed after review.

Examples:

* Data type difference
* Index difference
* Default value mismatch

---

### Informational

No immediate action required.

Examples:

* Object comments
* Naming convention differences

---

# Comparison Report

Each report should include:

* Object type
* Object name
* Source value
* Target value
* Difference
* Severity
* Recommended action
* Status

---

# Validation Checklist

Verify:

* All schemas compared.
* All tables compared.
* All columns compared.
* Data types validated.
* Constraints validated.
* Indexes validated.
* Views validated.
* Triggers validated.
* Sequences validated.
* Procedures validated.
* Security reviewed.

---

# Automation Opportunities

Schema comparison can be automated using:

* INFORMATION_SCHEMA
* System catalog views
* Database metadata APIs
* Migration tools
* AI-assisted comparison engines

The AI Migration Assistant can use metadata extraction tools and RAG knowledge to automatically generate schema comparison reports.

---

# Common Issues

Examples include:

* Missing tables
* Missing columns
* Incorrect data types
* Different precision and scale
* Missing constraints
* Missing indexes
* Identity value mismatches
* Trigger differences
* Procedure compilation failures

---

# Best Practices

* Perform schema comparison before migration.
* Repeat comparison after schema deployment.
* Run a final comparison before production cutover.
* Automate metadata extraction.
* Document every approved difference.
* Store comparison reports with migration documentation.
* Review critical differences before sign-off.

---

# Deliverables

* Schema Comparison Report
* Difference Matrix
* Compatibility Report
* Gap Analysis Report
* Migration Readiness Report

---

# Related Documents

* Database Compatibility Guide
* Data Type Mapping Guide
* DDL Migration Guide
* Constraint Migration Guide
* Index Migration Guide
* View Migration Guide
* Trigger Migration Guide
* Sequence Migration Guide
* Identity Columns Guide
* Validation Checklist
