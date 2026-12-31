---
name: outlier-reels-save-rate
description: Use when the user wants to find viral outlier Instagram Reels that outperform a creator or brand baseline, rank hooks by save_count and share_count purchase intent, or extract repeatable short-form video patterns.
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

# Outlier Instagram Reels & Save-Rate Finder

## When to Use

Use when the user wants to find viral outlier Instagram Reels that outperform a creator or brand baseline, rank hooks by save_count and share_count purchase intent, or extract repeatable short-form video patterns.

## Expected Deliverable

Ranked outlier table (views vs median, save-to-view %, share-to-view %), top hook patterns, and 5 script angles to test.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Fetch Creator Baseline & Recent Reels (With Saves & Shares)**:
   ```bash
   curl -sS -X POST "https://api.fetchgrid.cc/v1/instagram/reels" \
     -H "Authorization: Bearer $FETCHGRID_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"username":"TARGET_HANDLE","includeSaves":true,"includeShares":true}'
   ```
2. **Compute Baseline & Outlier Multipliers**:
   - Calculate the **median `play_count`** across the returned Reels (never use mean alone, which skews on one viral hit).
   - Flag any Reel with `play_count >= 2.5 * median_play_count` OR `save_rate = save_count / play_count >= 0.02` (2%+ save rate signals high commercial/educational intent).
   - Compute `share_rate = share_count / play_count` to isolate algorithmic distribution triggers.
3. **Deliverable Format**:
   - Output a Markdown table: `Shortcode | Posted UTC | Plays | Outlier Multiple (x Median) | Saves (Save %) | Shares (Share %) | Hook / Caption Opening`.
   - Synthesize 3 repeatable content mechanics and 5 ready-to-shoot hook adaptations.
