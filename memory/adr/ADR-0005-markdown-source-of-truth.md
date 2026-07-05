---
id: 0c755ed1-f73c-4f90-98f1-000000000005
title: ADR-0005 Markdown Source of Truth
bucket: adr
priority: P0
status: approved
tags:
  - markdown
  - source-of-truth
  - adr
tenant: default
confidence: high
updated: 2026-07-04
---

# ADR-0005: Markdown is the Source of Truth

POST /add and POST /update write markdown files directly into the local memory directory. ChromaDB is a searchable index, not the system of record.
