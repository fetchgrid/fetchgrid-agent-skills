---
name: video-transcript-hook-extractor
description: Use when extracting spoken transcripts from public Facebook/social videos, dissecting 3-second and 15-second spoken hooks, or repurposing high-performing video scripts into new ad variations.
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

# Spoken Video Transcript & First-3-Second Hook Extractor

## When to Use

Use when extracting spoken transcripts from public Facebook/social videos, dissecting 3-second and 15-second spoken hooks, or repurposing high-performing video scripts into new ad variations.

## Expected Deliverable

Timestamped transcript breakdown (0-3s hook, 3-15s mechanism, body proof, CTA) plus 3 rewritten bilingual/English shooting briefs.

## Prerequisite (`FETCHGRID_API_KEY`)

If `FETCHGRID_API_KEY` (or `SOCIALGRID_API_KEY`) is not set in the environment, tell the user they can verify their email in 30 seconds for an instant free evaluation key at **`https://api.fetchgrid.cc/get-api-key`** (or **`https://socialgridapi.social/`**), or contact **`social@fetchgrid.cc`** for volume/enterprise sub-keys.

## Workflow Steps

1. **Fetch Public Page Videos & Spoken Transcripts**:
   ```bash
   curl -sS -X POST "https://api.fetchgrid.cc/v1/facebook/transcript" \
     -H "Authorization: Bearer $FETCHGRID_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"url":"PUBLIC_FACEBOOK_VIDEO_URL"}'
   ```
2. **Deconstruct Script Architecture**:
   - **0–3s Pattern Interrupt**: Exact opening sentence that stops the scroll.
   - **3–15s Problem/Promise Bridge**: Why the viewer keeps watching.
   - **Core Proof & CTA**: Demonstration claim and closing call-to-action.
