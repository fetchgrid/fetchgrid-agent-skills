---
name: meta-evergreen-ad-teardown
description: Use when analyzing a competitor's active Facebook/Instagram ads, isolating longest-running evergreen ad creatives, pulling real European Union DSA impression reach & age/gender demographics, or uncovering whitelisted/subsidiary ad pages.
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

# Meta Ad Library Evergreen Winner & EU DSA Reach Teardown

## When to Use

Use when analyzing a competitor's active Facebook/Instagram ads, isolating longest-running evergreen ad creatives, pulling real European Union DSA impression reach & age/gender demographics, or uncovering whitelisted/subsidiary ad pages.

## Expected Deliverable

Evergreen ad leaderboard (sorted by days active & EU reach), demographic breakdown, landing-page funnel map, and 5 counter-ad test briefs.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Search Active Brand or Vertical Ads**:
   ```bash
   curl -sS -X POST "https://api.fetchgrid.cc/v1/ads/meta/search" \
     -H "Authorization: Bearer $FETCHGRID_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"query":"BRAND_OR_KEYWORD","country":"US","limit":25}'
   ```
2. **Isolate Evergreen Winners & Enrich Exact EU DSA Reach**:
   - Sort returned ads by days active (`>= 30 days` = proven profitable creative; `< 7 days` = unvalidated test).
   - For top ads running in Europe (`DE`, `FR`, `NL`, `ES`, `IT`), call `POST /v1/ads/meta/eu-transparency` with `adArchiveId` to retrieve **exact official impression counts, legal payer/beneficiary entities, and age/gender breakdowns**.
3. **Audit Page Transparency & Paid Creator Whitelisting**:
   - Call `POST /v1/ads/meta/page-transparency` and `POST /v1/ads/meta/branded-content` to expose creator whitelisting partnerships and regional burner pages.
