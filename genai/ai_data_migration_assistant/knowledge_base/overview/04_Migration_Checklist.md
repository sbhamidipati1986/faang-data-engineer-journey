# Migration Checklist

**Version:** 1.0

---

# Purpose

This document provides a comprehensive checklist for planning, executing, validating, and completing a database migration. It serves as an operational reference for migration teams to ensure that no critical activities are overlooked.

---

# Checklist Overview

The migration process is divided into the following phases:

1. Pre-Migration
2. Schema Migration
3. Data Migration
4. Validation
5. Performance Testing
6. Cutover
7. Post-Migration
8. Rollback Readiness

---

# Phase 1 – Pre-Migration Checklist

## Project Planning

* [ ] Migration scope approved.
* [ ] Source and target databases identified.
* [ ] Stakeholders identified.
* [ ] Project timeline approved.
* [ ] Roles and responsibilities assigned.

## Environment Readiness

* [ ] Target environment provisioned.
* [ ] Network connectivity verified.
* [ ] Required software installed.
* [ ] Database versions validated.
* [ ] Storage capacity confirmed.

## Backup

* [ ] Full source database backup completed.
* [ ] Backup verified.
* [ ] Restore process tested.

## Assessment

* [ ] Database inventory completed.
* [ ] Object inventory completed.
* [ ] Compatibility assessment completed.
* [ ] Risk assessment approved.
* [ ] Migration strategy finalized.

---

# Phase 2 – Schema Migration Checklist

* [ ] Schemas created.
* [ ] Tables created.
* [ ] Data types verified.
* [ ] Primary keys created.
* [ ] Unique constraints created.
* [ ] Default constraints created.
* [ ] Views created.
* [ ] Sequences created.
* [ ] Synonyms migrated.
* [ ] DDL scripts reviewed.

---

# Phase 3 – Data Migration Checklist

* [ ] Initial load completed.
* [ ] Bulk load completed.
* [ ] Rejected records reviewed.
* [ ] Failed records corrected.
* [ ] Incremental load completed (if applicable).
* [ ] Migration logs archived.

---

# Phase 4 – Validation Checklist

## Data Validation

* [ ] Row counts match.
* [ ] Column counts match.
* [ ] NULL counts verified.
* [ ] Duplicate records checked.
* [ ] Aggregate values compared.
* [ ] Checksums verified.
* [ ] Sample data validated.

## Object Validation

* [ ] All tables exist.
* [ ] All indexes exist.
* [ ] Constraints enabled.
* [ ] Views validated.
* [ ] Stored procedures compiled.

---

# Phase 5 – Performance Checklist

* [ ] Statistics updated.
* [ ] Execution plans reviewed.
* [ ] Indexes rebuilt if required.
* [ ] Query response times measured.
* [ ] Performance baseline compared.
* [ ] Resource utilization monitored.

---

# Phase 6 – Cutover Checklist

* [ ] Business approval received.
* [ ] Downtime window started.
* [ ] Source writes stopped.
* [ ] Final incremental load completed.
* [ ] Connection strings updated.
* [ ] Applications redirected.
* [ ] Smoke testing completed.
* [ ] Business validation completed.

---

# Phase 7 – Post-Migration Checklist

* [ ] Production monitoring enabled.
* [ ] Scheduled jobs verified.
* [ ] Backup schedule configured.
* [ ] Alerts configured.
* [ ] User access verified.
* [ ] Documentation updated.
* [ ] Knowledge transfer completed.

---

# Phase 8 – Rollback Readiness Checklist

* [ ] Rollback procedure documented.
* [ ] Source backups available.
* [ ] Restore tested.
* [ ] Rollback team identified.
* [ ] Decision criteria documented.
* [ ] Communication plan prepared.

---

# Success Criteria

Migration is considered complete when:

* All planned objects are migrated.
* Data validation passes.
* Performance meets agreed targets.
* Business users approve functionality.
* Monitoring shows no critical issues.
* Rollback window expires without incidents.

---

# Deliverables

* Migration execution report
* Validation report
* Performance report
* Issue log
* Sign-off document
* Updated operational documentation

---

# Related Documents

* Project Overview
* Migration Runbook
* Pre-Migration Assessment
* Post-Migration Validation
* Rollback Strategy
* Cutover Guide
* Performance Tuning Guide
* Validation Checklist

