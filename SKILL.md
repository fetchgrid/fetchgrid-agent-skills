---
name: fetchgrid
description: |
  FetchGrid gives AI agents and developers real-time structured JSON access to 58 live
  endpoints across Instagram (profiles, Reels save/share counts, Stories, Highlights, followers,
  account country transparency), LinkedIn (companies, people, jobs, competitor graphs, LinkedIn Ads),
  Facebook (pages, videos, Marketplace, spoken transcripts), and Meta Ad Library (search, EU DSA reach,
  branded content, landing-page recon). One API key, pay-as-you-go, zero charges on failed lookups.
---

# FetchGrid — Social, LinkedIn & Meta Ad Intelligence API Skill

- **Base URL**: `https://api.fetchgrid.cc`
- **Auth Header**: `Authorization: Bearer $FETCHGRID_API_KEY` (or `X-API-Key: $FETCHGRID_API_KEY`)
- **Quota Check (Free)**: `GET /v1/usage`
- **Endpoint Discovery (Free)**: `GET /v1/catalog`
- **OpenAPI 3.1**: `https://api.fetchgrid.cc/openapi.json`
- **Full LLM Docs**: `https://api.fetchgrid.cc/llms-full.txt`
- **Direct Support & Volume Contact**: `social@fetchgrid.cc`

## One-Line Install (Claude Code / Codex / Cursor)

```bash
mkdir -p ~/.claude/skills/fetchgrid && curl -fsSL https://api.fetchgrid.cc/skill.md -o ~/.claude/skills/fetchgrid/SKILL.md
# For Codex: mkdir -p ~/.codex/skills/fetchgrid && curl -fsSL https://api.fetchgrid.cc/skill.md -o ~/.codex/skills/fetchgrid/SKILL.md
```

## Quickstart cURL Examples

```bash
# 1. Instagram Reels with exact save_count & share_count
curl -sS -X POST "https://api.fetchgrid.cc/v1/instagram/reels" \
  -H "Authorization: Bearer $FETCHGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"nike","includeSaves":true,"includeShares":true}'

# 2. Instagram verified account region & transparency
curl -sS -X POST "https://api.fetchgrid.cc/v1/instagram/about" \
  -H "Authorization: Bearer $FETCHGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"nike","includeDetails":true}'

# 3. LinkedIn company firmographics (Proxycurl alternative)
curl -sS -X POST "https://api.fetchgrid.cc/v1/linkedin/company" \
  -H "Authorization: Bearer $FETCHGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companySlug":"openai"}'

# 4. Meta Ad Library search + EU DSA reach
curl -sS -X POST "https://api.fetchgrid.cc/v1/ads/meta/search" \
  -H "Authorization: Bearer $FETCHGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"Halara","country":"US","limit":20}'
```

## All 58 Production Endpoints

### Instagram Data API
- `POST /v1/instagram/profile` — Fetch a single public Instagram creator or brand profile including follower count, biography, external URLs, verification status, and optional full business metadata. | Example: `{"username": "nike", "includeFull": false}`
- `POST /v1/instagram/posts` — Retrieve paginated recent feed posts for any public Instagram account with optional captions, save_count, share_count, and repost_count metrics. | Example: `{"username": "nike", "includeCaptions": true, "includeSaves": true, "includeShares": true, "paginationToken": ""}`
- `POST /v1/instagram/reels` — Paginate an Instagram creator's Reels tab with exact play counts, likes, comments, captions, and optional save_count and share_count signals. | Example: `{"username": "nike", "includeSaves": true, "includeShares": true, "paginationToken": ""}`
- `POST /v1/instagram/post` — Look up core engagement metrics and media URLs for a single Instagram post or Reel by shortcode or URL, with optional save and share counts. | Example: `{"shortcode": "DRSqrqfEo1W", "includeSaves": true, "includeShares": true}`
- `POST /v1/instagram/post-detail` — Retrieve full single-post structured metadata including carousel children, tagged accounts, audio metadata, dimensions, and engagement counts. | Example: `{"shortcode": "DRSqrqfEo1W", "includeSaves": false, "includeShares": false}`
- `POST /v1/instagram/post-comments` — Extract paginated top-level comments on any public Instagram post or Reel, sorted by popularity or recency. | Example: `{"shortcode": "DRSqrqfEo1W", "cursor": "", "first": 24, "sortBy": "popular"}`
- `POST /v1/instagram/search-posts` — Search public Instagram posts by keyword with optional engagement hydration for niche discovery and trend research. | Example: `{"query": "skincare", "mediaCount": 50, "includeEngagement": true}`
- `POST /v1/instagram/hashtag` — Retrieve public posts and tag-level volume stats for a single Instagram hashtag. | Example: `{"hashtag": "skincare", "mediaCount": 50}`
- `POST /v1/instagram/search-reels` — Search public Instagram Reels by keyword with minimum-views and recency window filters to surface breakout short-form videos fast. | Example: `{"query": "skincare", "minViews": 10000, "postedWithinDays": 30, "limit": 30}`
- `POST /v1/instagram/related-keywords` — Expand one seed keyword into ranked Instagram search suggestions and co-occurring niche terms. | Example: `{"query": "skincare", "count": 50}`
- `POST /v1/instagram/trending` — Retrieve current trending discovery topics on Instagram in clean structured JSON. | Example: `{"count": 30}`
- `POST /v1/instagram/similar-creators` — Return lookalike Instagram accounts recommended alongside any seed creator handle. | Example: `{"username": "nike", "limit": 15}`
- `POST /v1/instagram/similar-discovery` — Discover similar Instagram creators and optionally enrich top matches with full profile and recent Reels metrics in one atomic workflow call. | Example: `{"username": "nike", "limit": 10, "enrichTop": 5}`
- `POST /v1/instagram/about` — Fetch official Instagram 'About This Account' transparency metadata including primary account country/region, date joined, and former username count. | Example: `{"username": "nike", "includeDetails": true, "countryOnly": false}`
- `POST /v1/instagram/deep/profile` — Retrieve extended creator profile fields including exact media count, total Reels clips count, business address, category, and contact options. | Example: `{"username": "nike"}`
- `POST /v1/instagram/following` — Paginate the list of accounts followed by a public Instagram user, with optional keyword filter. | Example: `{"username": "nike", "count": 50, "paginationToken": "", "query": ""}`
- `POST /v1/instagram/followers` — Paginate public follower accounts of any open Instagram profile with cursor-based pagination. | Example: `{"username": "nike", "count": 50, "paginationToken": "", "query": ""}`
- `POST /v1/instagram/tagged-posts` — Retrieve paginated public posts where a brand or creator account has been tagged by other users. | Example: `{"username": "nike", "count": 12, "paginationToken": ""}`
- `POST /v1/instagram/stories` — Capture live 24-hour Instagram Stories for any public account including media URLs, link stickers, mentions, and timestamps. | Example: `{"username": "sephora"}`
- `POST /v1/instagram/highlights` — List all public Story Highlight reels (IDs, titles, cover URLs, item counts) pinned on a creator or brand profile. | Example: `{"username": "nike", "count": 24}`
- `POST /v1/instagram/highlight-items` — Retrieve every photo, video, sticker link, and timestamp stored inside a specific Instagram Story Highlight. | Example: `{"highlightId": "17975319242920589"}`
- `POST /v1/instagram/comment-replies` — Paginate nested second-level replies under a specific Instagram comment ID. | Example: `{"shortcode": "DU_OrEBjRPv", "commentId": "18000000000000000", "paginationToken": ""}`
- `POST /v1/instagram/post-likes` — Fetch accounts that liked a specific public Instagram post or Reel. | Example: `{"shortcode": "DU_OrEBjRPv"}`
- `POST /v1/instagram/search-users` — Search public Instagram accounts by name, handle, or niche keyword with verified status and follower signals. | Example: `{"query": "nike"}`
- `POST /v1/instagram/search-locations` — Search Instagram geotagged places and venues returning location IDs, addresses, and GPS coordinates. | Example: `{"query": "New York"}`
- `POST /v1/instagram/location-posts` — Paginate top ranked or recent public posts tagged at a specific Instagram location ID. | Example: `{"locationId": "212988663", "tab": "ranked", "count": 12, "paginationToken": ""}`
- `POST /v1/instagram/deep/reels-plays` — Fetch extended Reels play counts, saves, shares, and repost metrics across placements for a creator. | Example: `{"id": "13460080", "username": "nike"}`
- `POST /v1/instagram/deep/timeline-posts` — Paginate deep historical timeline posts for a public Instagram profile with rich engagement metadata. | Example: `{"username": "nike", "after": ""}`
- `POST /v1/instagram/deep/post-detail` — Retrieve exact historical engagement metrics (including saves and shares) and full media renditions for one Instagram post. | Example: `{"shortcode": "DRSqrqfEo1W"}`
- `POST /v1/instagram/deep/comments` — Paginate deep top-level comments with thread reply indicators for high-volume posts and Reels. | Example: `{"shortcode": "DRSqrqfEo1W", "cursor": ""}`
- `POST /v1/instagram/deep/search-posts` — Run extended keyword search across public Instagram posts with deep pagination support. | Example: `{"query": "matcha", "paginationToken": ""}`
- `POST /v1/instagram/deep/search-reels` — Run extended keyword search across public Instagram Reels with rich play and engagement fields. | Example: `{"query": "matcha", "paginationToken": ""}`
- `POST /v1/instagram/deep/hashtag` — Paginate deep public posts for any Instagram hashtag with cursor-based continuation. | Example: `{"hashtag": "matcha", "paginationToken": ""}`

### LinkedIn Data API
- `POST /v1/linkedin/company` — Extract structured public LinkedIn company data including exact employee count, headquarters, industry, specialties, website, and follower count. | Example: `{"companySlug": "openai"}`
- `POST /v1/linkedin/company-posts` — Retrieve recent official updates, announcements, timestamps, and engagement counts from any public LinkedIn company page. | Example: `{"companySlug": "openai", "limit": 10}`
- `POST /v1/linkedin/company-graph` — Discover a company's headquarters, similar competitor pages, and affiliated product/subsidiary pages on LinkedIn. | Example: `{"companySlug": "openai"}`
- `POST /v1/linkedin/profile` — Retrieve structured public professional profile information including headline, current role, work history, education, and location. | Example: `{"username": "satyanadella"}`
- `POST /v1/linkedin/post` — Extract full text, author metadata, media attachments, and engagement counts from any public LinkedIn post URL. | Example: `{"url": "https://www.linkedin.com/posts/openai_example"}`
- `POST /v1/linkedin/post-metrics` — Fetch lightweight real-time likes, comments, and repost metrics for a LinkedIn post activity ID. | Example: `{"activityId": "7541216593708515328"}`
- `POST /v1/linkedin/typeahead` — Resolve company names, geographic regions, job titles, or schools into canonical LinkedIn numeric IDs for precise job and ad filtering. | Example: `{"query": "openai", "typeaheadType": "COMPANY"}`
- `POST /v1/linkedin/jobs-search` — Search live public LinkedIn job listings by keyword, location, company ID, remote work type, and recency window. | Example: `{"keywords": "ai engineer", "location": "United States", "companyId": "11130470", "workType": "2", "timeRange": "r86400"}`
- `POST /v1/linkedin/job-detail` — Extract the full structured job description, seniority, salary range (when listed), skills, and applicant signals for a LinkedIn job ID. | Example: `{"jobId": "4100000000"}`
- `POST /v1/linkedin/people-search` — Discover public LinkedIn professional profiles filtered by job title, target company, and keyword. | Example: `{"title": "VP Marketing", "company": "Stripe", "limit": 15}`
- `POST /v1/linkedin/posts-search` — Search public LinkedIn posts and articles by keyword to monitor B2B buying intent, product launches, and industry commentary. | Example: `{"query": "product launch", "limit": 15}`
- `POST /v1/linkedin/ads-search` — Search active LinkedIn Ad Library campaigns by advertiser company name or copy keyword, including Thought Leader creator ads and EU impression transparency. | Example: `{"accountOwner": "Notion", "limit": 20, "enrichDetails": true}`

### Facebook Data API
- `POST /v1/facebook/page` — Extract structured public Facebook Page details including followers, likes, category, website, address, and exposed business email. | Example: `{"page": "brooklinen"}`
- `POST /v1/facebook/videos` — Paginate public Facebook Page videos and Reels with exact play counts, reactions, comments, and publish timestamps. | Example: `{"page": "gordonramsay", "limit": 12, "maxPages": 1}`
- `POST /v1/facebook/post` — Retrieve full structured metadata, caption text, media URLs, and engagement counts for a single Facebook post or Watch video URL. | Example: `{"url": "https://www.facebook.com/watch/?v=10153231379946729"}`
- `POST /v1/facebook/video-metrics` — Pull lightweight play, reaction, and comment summary metrics for a single Facebook video URL. | Example: `{"url": "https://www.facebook.com/watch/?v=10153231379946729"}`
- `POST /v1/facebook/reviews` — Extract public customer recommendations, overall recommendation percentage, tags, and review text from a Facebook Business Page. | Example: `{"page": "pikeplacechowder", "limit": 20}`
- `POST /v1/facebook/events` — Retrieve upcoming and public event schedules, venues, cities, and attendee interest counts from a Facebook Page. | Example: `{"page": "spaceneedle", "limit": 20}`
- `POST /v1/facebook/marketplace` — Search public Facebook Marketplace listings by product keyword and city with prices, titles, images, and seller locations. | Example: `{"query": "bicycle", "city": "seattle"}`
- `POST /v1/facebook/transcript` — Extract timestamped spoken transcripts from public Facebook videos and Reels for instant AI hook analysis and copywriting. | Example: `{"url": "https://www.facebook.com/watch/?v=10153231379946729"}`

### Meta Ad Library & Ad Intelligence API
- `POST /v1/ads/meta/search` — Search active and historical Meta Ad Library ads across Facebook and Instagram by brand keyword, page, and country with creative formats, CTAs, and start dates. | Example: `{"query": "Halara", "country": "US", "limit": 20}`
- `POST /v1/ads/meta/page-transparency` — Inspect public Facebook Page transparency records including creation date, primary admin countries, name changes, and active ad status. | Example: `{"pageId": "104958162837"}`
- `POST /v1/ads/meta/eu-transparency` — Retrieve EU Digital Services Act ad transparency metrics including exact reach impressions, payer/beneficiary legal entities, and country/age/gender audience breakdowns. | Example: `{"adId": "1234567890123456", "country": "DE"}`
- `POST /v1/ads/meta/branded-content` — Search paid partnership & branded content posts across Instagram and Facebook by brand keyword and lookback window. | Example: `{"query": "Halara", "platform": "instagram", "days": 30}`
- `POST /v1/ads/meta/landing-page` — Analyze an advertiser landing page URL to extract redirect chains, storefront platform, analytics/ad pixels, and offer structure. | Example: `{"url": "https://halara.com"}`

## Agent Operating Rules
- Always inspect `X-Quota-Remaining` response headers before launching large pagination loops.
- Prefer atomic endpoints (e.g. set `countryOnly: true` on `/v1/instagram/about` when only region is needed).
- Only target public overseas accounts and sites; never attempt to access private accounts or bypass login screens.
- Need a test or volume API key? Apply at `https://api.fetchgrid.cc/get-api-key` or email `social@fetchgrid.cc`.
