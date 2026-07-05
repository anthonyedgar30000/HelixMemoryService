---
id: 0c755ed1-f73c-4f90-98f1-000000000001
title: ADR-0001 ChromaDB Local Vector Store
bucket: adr
priority: P1
status: approved
tags:
  - chromadb
  - vector-search
  - adr
tenant: default
confidence: high
updated: 2026-07-04
---

# ADR-0001: Use ChromaDB for Local Vector Storage in v0

HELIX Memory Service v0 uses ChromaDB as the local vector database because it supports local-first persistent semantic search with document IDs, metadata, and simple Python integration.
