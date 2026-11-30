## Zyte web data

When the user needs live web content, use the Zyte MCP tools:

- `search` for web searches. Do not fetch a search-engine results page.
- `fetch_http` for static pages and JSON or API endpoints. Fast and cheap; it never runs JavaScript.
- `fetch_page` for pages that need JavaScript rendering, browser actions or a screenshot. Slower and costlier.
- `extract_from_browser` for structured data such as products, articles and job postings. `extract_from_http` is faster and cheaper for server-rendered pages.
- `user_info` lists the organizations the sign-in belongs to. Every Zyte API call is billed to the organization in its `organizationId` argument: with more than one organization, ask the user which to use and never guess.
- Tools whose names start with scrapy_cloud manage the user's Scrapy Cloud projects, jobs and schedules. Some start, cancel or delete things; confirm with the user before calling those.
