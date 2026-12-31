---
name: fetchgrid-api
description: Use whenever an AI agent needs direct structured JSON from Instagram (33 endpoints + 25 GET/POST compatibility aliases), LinkedIn (12 endpoints), Facebook (8 endpoints), or Meta Ad Library (5 endpoints), or needs to check live quota.
allowed-tools: Bash, Read, Write, WebFetch
version: 1.0.0
author: FetchGrid Team
license: MIT
homepage: https://api.fetchgrid.cc
repository: https://github.com/fetchgrid/fetchgrid-agent-skills
metadata:
  openclaw:
    requires:
      env:
        - FETCHGRID_API_KEY
    primaryEnv: FETCHGRID_API_KEY
    homepage: https://api.fetchgrid.cc
    tags:
      - social-media
      - instagram
      - linkedin
      - meta-ad-library
      - research
---

# FetchGrid & SocialGrid 58-Endpoint Core API Router

## When to Use

Use whenever an AI agent needs direct structured JSON from Instagram (33 endpoints + 25 GET/POST compatibility aliases), LinkedIn (12 endpoints), Facebook (8 endpoints), or Meta Ad Library (5 endpoints), or needs to check live quota.

## Expected Deliverable

Normalized JSON data with X-Quota-Remaining tracking and zero charges on transient errors.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Quick Setup & Free Instant API Key

- **Base URL**: `https://api.fetchgrid.cc` (or `https://api.socialgridapi.social`)
- **Claim Instant Free Key (30s Email OTP)**: `https://api.fetchgrid.cc/get-api-key` or `https://socialgridapi.social/`
- **Prepaid Credit Packs (From $10, Never Expire)**: `https://api.fetchgrid.cc/prepaid`
- **Direct Engineering & Volume Support**: `social@fetchgrid.cc` · `api@socialgridapi.social`
- **Machine-Readable Specs**: `https://api.fetchgrid.cc/openapi.json` · `https://api.fetchgrid.cc/llms-full.txt`

```bash
# Free zero-cost live balance & QPS check
curl -sS "https://api.fetchgrid.cc/v1/usage" -H "Authorization: Bearer $FETCHGRID_API_KEY"

# Free zero-cost full endpoint catalog
curl -sS "https://api.fetchgrid.cc/v1/catalog" -H "Authorization: Bearer $FETCHGRID_API_KEY"
```
