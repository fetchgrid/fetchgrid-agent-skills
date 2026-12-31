# Social Media, LinkedIn B2B & Ad Library Research Skills for AI Agents

Practical, outcome-driven AI agent skills for **social media growth, creator vetting, B2B hiring-intent GTM, and Meta Ad Library teardowns**, powered by [FetchGrid](https://api.fetchgrid.cc/?ref=skills_readme) & [SocialGrid API](https://socialgridapi.social/?ref=skills_readme).

This is not just raw endpoint routing — each skill equips your AI coding or research agent (**Claude Code, OpenAI Codex, Cursor, Windsurf, Gemini CLI, GitHub Copilot, OpenClaw**) with a complete business research workflow turning live **Instagram, LinkedIn, Facebook, and Meta Ad Library** signals into decision-ready tables and creative briefs.

- **Instant Free Evaluation Key (30s Email Verification)**: [https://api.fetchgrid.cc/get-api-key?ref=skills_readme](https://api.fetchgrid.cc/get-api-key?ref=skills_readme) · [https://socialgridapi.social/?ref=skills_readme](https://socialgridapi.social/?ref=skills_readme)
- **Non-Expiring Prepaid Packs (From $10)**: [https://api.fetchgrid.cc/prepaid?ref=skills_readme](https://api.fetchgrid.cc/prepaid?ref=skills_readme)
- **Direct Engineering & Volume Support**: [social@fetchgrid.cc](mailto:social@fetchgrid.cc) · [api@socialgridapi.social](mailto:api@socialgridapi.social)

---

## 1-Command Install

```bash
# Install all 8 research skills via Agent Skills CLI (Claude Code, Codex, Cursor, Windsurf, Gemini CLI)
npx skills add fetchgrid/fetchgrid-agent-skills
```

Or install inside **Claude Code Plugin Marketplace**:
```text
/plugin marketplace add fetchgrid/fetchgrid-agent-skills
/plugin install fetchgrid-agent-skills@fetchgrid-agent-skills
```

Or install the MCP server directly via `npx`:
```bash
claude mcp add fetchgrid -e FETCHGRID_API_KEY=YOUR_API_KEY -- npx -y fetchgrid-mcp
```

---

## Setup

```bash
export FETCHGRID_API_KEY="your_api_key_here"
```
Claim a free evaluation key in 30 seconds at **[api.fetchgrid.cc/get-api-key](https://api.fetchgrid.cc/get-api-key?ref=skills_setup)** (credits never expire; `$0` billed on failed calls).

---

## Available Research & GTM Workflow Skills (8 Skills)

| Skill | Use it when you want to... | Deliverable Output |
| :--- | :--- | :--- |
| [`outlier-reels-save-rate`](skills/outlier-reels-save-rate/) | the user wants to find viral outlier Instagram Reels that outperform a creator or brand baseline, rank hooks by save_count and share_count purchase intent, or extract repeatable short-form video patterns | Ranked outlier table (views vs median, save-to-view %, share-to-view %), top hook patterns, and 5 script angles to test. |
| [`creator-country-fraud-vetting`](skills/creator-country-fraud-vetting/) | vetting influencers or creators before sponsorship deals, verifying official Account Based-In country, checking former username history, and detecting bio-location spoofing or engagement anomalies | Creator vetting scorecard with verified Account Based-In country, former handle count, median Reel views, save-rate health, and Pass/Review/Reject verdict. |
| [`meta-evergreen-ad-teardown`](skills/meta-evergreen-ad-teardown/) | analyzing a competitor's active Facebook/Instagram ads, isolating longest-running evergreen ad creatives, pulling real European Union DSA impression reach & age/gender demographics, or uncovering whitelisted/subsidiary ad pages | Evergreen ad leaderboard (sorted by days active & EU reach), demographic breakdown, landing-page funnel map, and 5 counter-ad test briefs. |
| [`linkedin-hiring-intent-gtm`](skills/linkedin-hiring-intent-gtm/) | building B2B lead enrichment, replacing discontinued Proxycurl LinkedIn endpoints, tracking 24-hour hiring-intent job triggers, mapping competitor company graphs, or auditing a prospect's active LinkedIn Ads | Enriched B2B account brief with exact headcount, hiring-trigger roles, competitor graph, active LinkedIn Thought Leader ads, and tailored outreach angle. |
| [`comment-voc-pain-mining`](skills/comment-voc-pain-mining/) | mining Instagram post or Reel comments to uncover buyer objections, unanswered product questions, competitor complaints, feature requests, and verbatim customer copy for landing pages | Categorized VOC report with frequency counts, verbatim customer quotes, top purchase objections, and landing-page FAQ rewrites. |
| [`video-transcript-hook-extractor`](skills/video-transcript-hook-extractor/) | extracting spoken transcripts from public Facebook/social videos, dissecting 3-second and 15-second spoken hooks, or repurposing high-performing video scripts into new ad variations | Timestamped transcript breakdown (0-3s hook, 3-15s mechanism, body proof, CTA) plus 3 rewritten bilingual/English shooting briefs. |
| [`influencer-discovery-shortlist`](skills/influencer-discovery-shortlist/) | building an influencer shortlist in a niche, expanding 1-3 seed Instagram creators into dozens of lookalike accounts, searching Reels by keyword/hashtag, and extracting public bio emails | Deduplicated creator shortlist CSV/table with follower count, verified country, median Reel plays, save rate, and public contact email/links. |
| [`fetchgrid-api`](skills/fetchgrid-api/) | Use whenever an AI agent needs direct structured JSON from Instagram (33 endpoints + 25 GET/POST compatibility aliases), LinkedIn (12 endpoints), Facebook (8 endpoints), or Meta Ad Library (5 endpoints), or needs to check live quota | Normalized JSON data with X-Quota-Remaining tracking and zero charges on transient errors. |

---

## Why Teams Pair These Skills With FetchGrid / SocialGrid

1. **Exclusive High-Intent Signals**: Pull Instagram Reels `save_count` & `share_count`, official `Account Based-In` creator country (`/v1/instagram/about`), 24h Stories/Highlights, LinkedIn Ad Library & Company Competitor Graphs, and Meta Ad Library **EU DSA exact impression reach & demographics**.
2. **Synchronous JSON (~650ms, Zero Actor Cold Starts)**: No async container queues, no cookie maintenance, and no monthly seat lock-in.
3. **Zero Failed-Call Billing**: Transient upstream errors or rate limits deduct `$0` and `0` credits.

## Support & Custom Enterprise Sub-Keys

- **Email**: [`social@fetchgrid.cc`](mailto:social@fetchgrid.cc) · [`api@socialgridapi.social`](mailto:api@socialgridapi.social)
- **OpenAPI 3.1 & Full LLM Index**: [`https://api.fetchgrid.cc/openapi.json`](https://api.fetchgrid.cc/openapi.json) · [`https://api.fetchgrid.cc/llms-full.txt`](https://api.fetchgrid.cc/llms-full.txt)
