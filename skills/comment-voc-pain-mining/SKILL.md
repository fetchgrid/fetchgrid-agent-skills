---
name: comment-voc-pain-mining
description: Use when mining Instagram post or Reel comments to uncover buyer objections, unanswered product questions, competitor complaints, feature requests, and verbatim customer copy for landing pages.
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

# Social Comment Voice-of-Customer (VOC) & Objection Mining

## When to Use

Use when mining Instagram post or Reel comments to uncover buyer objections, unanswered product questions, competitor complaints, feature requests, and verbatim customer copy for landing pages.

## Expected Deliverable

Categorized VOC report with frequency counts, verbatim customer quotes, top purchase objections, and landing-page FAQ rewrites.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Pull High-Comment Posts/Reels & Paginate Comment Threads**:
   ```bash
   curl -sS -X POST "https://api.fetchgrid.cc/v1/instagram/post-comments" \
     -H "Authorization: Bearer $FETCHGRID_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"code":"POST_SHORTCODE"}'
   ```
2. **Cluster Verbatim Comments Into 4 Actionable Buckets**:
   - **Pre-Purchase Questions** ("Does this ship to...", "How much is...", "Does it work with...")
   - **Skepticism & Objections** (price, durability, trust, comparison mentions)
   - **Praise & Desired Outcomes** (exact words buyers use to describe the win)
   - **Product / Content Gaps** (what commenters wish existed next)
