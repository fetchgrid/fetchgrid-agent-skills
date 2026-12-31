---
name: linkedin-hiring-intent-gtm
description: Use when building B2B lead enrichment, replacing discontinued Proxycurl LinkedIn endpoints, tracking 24-hour hiring-intent job triggers, mapping competitor company graphs, or auditing a prospect's active LinkedIn Ads.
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

# LinkedIn Hiring-Intent & Proxycurl-Replacement B2B Pipeline

## When to Use

Use when building B2B lead enrichment, replacing discontinued Proxycurl LinkedIn endpoints, tracking 24-hour hiring-intent job triggers, mapping competitor company graphs, or auditing a prospect's active LinkedIn Ads.

## Expected Deliverable

Enriched B2B account brief with exact headcount, hiring-trigger roles, competitor graph, active LinkedIn Thought Leader ads, and tailored outreach angle.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Detect Fresh Hiring-Intent Signals**:
   ```bash
   curl -sS -X POST "https://api.fetchgrid.cc/v1/linkedin/jobs-search" \
     -H "Authorization: Bearer $FETCHGRID_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"keywords":"data engineer OR growth engineer","location":"United States","timeRange":"r86400"}'
   ```
2. **Enrich Company Headcount, Recent Updates & Competitor Graph**:
   - Call `POST /v1/linkedin/company` (`{"companySlug":"COMPANY_SLUG"}`) for exact employee count, headquarters, industry, and website.
   - Call `POST /v1/linkedin/company-posts` and `POST /v1/linkedin/ads-search` to inspect what executive narratives and paid B2B campaigns the company is actively funding right now.
