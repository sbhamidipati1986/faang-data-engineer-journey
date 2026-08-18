# Exception Handling Migration Guide

**Version:** 1.0

---

# Purpose

This document provides guidance for migrating exception handling logic between Microsoft SQL Server, Oracle, PostgreSQL, and MySQL. It explains error handling patterns, syntax differences, transaction behavior, logging, validation, and best practices.

---

# Scope

This guide covers:

- TRY/CATCH blocks
- PL/SQL exception blocks
- PL/pgSQL exception blocks
- MySQL handlers
- Error codes
- Error messages
- Transaction rollback behavior
- Custom errors
- Logging and auditing

---

# Objectives

The objectives of exception handling migration are to:

- Preserve error handling behavior.
- Maintain transaction safety.
- Capture meaningful error details.
- Avoid silent failures.
- Ensure application compatibility.
- Improve observability after migration.

---

# Migration Workflow

```text
Inventory Procedures and Functions
        ↓
Identify Error Handling Logic
        ↓
Map Source Error Pattern
        ↓
Convert to Target Syntax
        ↓
Validate Rollback Behavior
        ↓
Test Failure Scenarios
        ↓
Review Logging
```

---

# Database Implementations

## SQL Server

Common pattern:

```sql
BEGIN TRY
    -- SQL logic
END TRY
BEGIN CATCH
    SELECT 
        ERROR_NUMBER() AS error_number,
        ERROR_MESSAGE() AS error_message;
END CATCH;
```

Common functions:

- ERROR_NUMBER()
- ERROR_MESSAGE()
- ERROR_LINE()
- ERROR_PROCEDURE()
- ERROR_SEVERITY()
- ERROR_STATE()

---

## Oracle

Common pattern:

```sql
BEGIN
    -- SQL logic
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        -- handle error
    WHEN TOO_MANY_ROWS THEN
        -- handle error
    WHEN OTHERS THEN
        -- handle generic error
END;
```

Common functions:

- SQLCODE
- SQLERRM

---

## PostgreSQL

Common pattern:

```sql
BEGIN
    -- SQL logic
EXCEPTION
    WHEN no_data_found THEN
        -- handle error
    WHEN others THEN
        -- handle generic error
END;
```

Common diagnostics:

```sql
GET STACKED DIAGNOSTICS
```

---

## MySQL

Common pattern:

```sql
DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
BEGIN
    -- handle error
END;
```

Handler types:

- CONTINUE
- EXIT

---

# Error Pattern Mapping

| Source Pattern | Target Consideration |
|---|---|
| SQL Server TRY...CATCH | Convert to Oracle/PostgreSQL exception block or MySQL handler. |
| Oracle EXCEPTION block | Convert to TRY...CATCH, PL/pgSQL EXCEPTION, or MySQL handler. |
| PostgreSQL EXCEPTION block | Convert to target database-specific error handler. |
| MySQL HANDLER | Convert to target database-specific exception pattern. |

---

# Custom Errors

Review custom error mechanisms:

| Database | Custom Error Mechanism |
|---|---|
| SQL Server | THROW / RAISERROR |
| Oracle | RAISE_APPLICATION_ERROR |
| PostgreSQL | RAISE EXCEPTION |
| MySQL | SIGNAL SQLSTATE |

Preserve custom business error messages wherever possible.

---

# Transaction Behavior

Exception handling must be reviewed with transactions.

Validate:

- Commit behavior
- Rollback behavior
- Savepoints
- Nested transaction behavior
- Autocommit behavior
- Partial failures

Different databases may roll back different scopes after errors.

---

# Logging Requirements

Capture:

- Error code
- Error message
- Procedure/function name
- Line number where available
- Input parameters
- Timestamp
- User/session information
- Failed SQL operation

---

# Validation Checklist

Verify:

- Exceptions are caught correctly.
- Custom errors are raised correctly.
- Transactions roll back as expected.
- Error messages are meaningful.
- Logs are written correctly.
- Application receives expected error response.
- No failures are silently swallowed.

---

# Common Migration Issues

Examples include:

- TRY...CATCH not directly supported.
- Different rollback behavior.
- Missing error codes.
- Generic error handling hiding root cause.
- Silent continuation after failure.
- Custom error messages not preserved.
- Line number differences.
- Logging table missing or incompatible.

---

# Best Practices

- Do not ignore exceptions.
- Avoid catching all errors without logging.
- Preserve original error details where possible.
- Test failure paths, not only success paths.
- Validate rollback behavior using test transactions.
- Standardize error logging across migrated procedures.
- Document all manual exception handling conversions.

---

# Related Documents

- Stored Procedure Migration Guide
- Dynamic SQL Guide
- Cursor Migration Guide
- Transaction Management Guide
- Function Mapping Guide
- Validation Checklist
- Rollback Strategy
