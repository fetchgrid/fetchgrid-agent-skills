---
name: creator-country-fraud-vetting
description: Use when vetting influencers or creators before sponsorship deals, verifying official Account Based-In country, checking former username history, and detecting bio-location spoofing or engagement anomalies.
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

# Instagram Creator Country & Authenticity Vetting

## When to Use

Use when vetting influencers or creators before sponsorship deals, verifying official Account Based-In country, checking former username history, and detecting bio-location spoofing or engagement anomalies.

## Expected Deliverable

Creator vetting scorecard with verified Account Based-In country, former handle count, median Reel views, save-rate health, and Pass/Review/Reject verdict.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Check Official Account Transparency (`Account Based-In` Country & Former Handles)**:
   ```bash
   curl -sS -X POST "https://api.fetchgrid.cc/v1/instagram/about" \
     -H "Authorization: Bearer $FETCHGRID_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"username":"CREATOR_HANDLE","includeDetails":true,"countryOnly":false}'
   ```
2. **Pull Profile Bio, Public Email & Reels Save/View Consistency**:
   - Call `POST /v1/instagram/profile` for `follower_count`, `biography`, `public_email`, `bio_links[]`.
   - Call `POST /v1/instagram/reels` (`includeSaves: true`) to compare median views against follower count and inspect view variance.
3. **Fraud & Geo-Mismatch Rules**:
   - Flag **Geo Mismatch** if the bio claims US/UK/CA/AU while `/v1/instagram/about` returns a different shipping market.
   - Flag **Purchased/ repurposed Account Risk** if `former_usernames_count >= 4`.
   - Flag **Dead/Inflated Audience** if median Reel views are `< 1.5%` of follower count AND save rate is `< 0.2%`.
