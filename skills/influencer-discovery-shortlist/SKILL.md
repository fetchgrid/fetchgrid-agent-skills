---
name: influencer-discovery-shortlist
description: Use when building an influencer shortlist in a niche, expanding 1-3 seed Instagram creators into dozens of lookalike accounts, searching Reels by keyword/hashtag, and extracting public bio emails.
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

# Influencer Discovery, Similar-Creator Expansion & Contact Shortlist

## When to Use

Use when building an influencer shortlist in a niche, expanding 1-3 seed Instagram creators into dozens of lookalike accounts, searching Reels by keyword/hashtag, and extracting public bio emails.

## Expected Deliverable

Deduplicated creator shortlist CSV/table with follower count, verified country, median Reel plays, save rate, and public contact email/links.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Discover Candidates via Keyword/Hashtag & Similar Creators**:
   - Call `POST /v1/instagram/search-reels` or `POST /v1/instagram/hashtag` for niche discovery.
   - Expand winning seed handles with `POST /v1/instagram/similar-creators`.
2. **Hydrate Contact Emails, Country & Engagement**:
   - Call `POST /v1/instagram/profile` for `public_email` and `bio_links[]`.
   - Call `POST /v1/instagram/about` (`countryOnly: true`) to filter strictly to target shipping markets.
   - Rank qualified creators by median Reel views and `save_count` ratio.
