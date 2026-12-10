# Template categories and tags

The panel shows every tag in `meta.json` as a filter, so the catalogue uses a
fixed vocabulary: 23 categories and 37 further tags. `scripts/check-tags.py`
reads the two tables below and fails on anything else, so to add a category or
a tag, add a row here in the same change.

## Rules

- `tags` starts with exactly one category, from the first table.
- After it come at most three tags from the second table, or none. Pick the
  ones someone browsing the catalogue would filter by; leave the rest out.
- No category appears twice, no tag appears twice, and a category is never used
  as a further tag.
- Everything is lowercase kebab-case.
- Not allowed, and why they are not in the tables: tags that fit nearly every
  template (`self-hosted`, `open-source`, `docker`), comparisons with other
  products (`<product>-alternative`), the template's own name, the language or
  framework it is written in, and the database it happens to use.

## Categories

| Category | What belongs here |
| --- | --- |
| `ai` | AI chat interfaces, LLM gateways and platforms, AI agents, MCP servers and other tools built around AI models. |
| `analytics` | Web and product analytics, business intelligence and data visualisation. |
| `automation` | Workflow automation and orchestration: connecting apps, scheduled jobs, chatbot and form builders. |
| `business` | CRM, ERP, HR, help desks, e-commerce, marketing, scheduling, e-signatures, events and other tools for running a business. |
| `cms` | Content management systems, blogs, website builders and comment systems. |
| `communication` | Team chat, Matrix servers, video and voice calls, messaging APIs and bots, push notifications. |
| `database` | Databases and their tools: SQL and NoSQL servers, search engines, vector stores, admin UIs, database backups and data pipelines. |
| `developer-tools` | Git hosting, CI, backend platforms, low-code builders, API tools, registries, feature flags and other tools for building software. |
| `documentation` | Wikis, knowledge bases and documentation sites for teams. |
| `education` | Learning management systems, courses and academic publishing. |
| `email` | Mail servers, webmail, newsletters, transactional email and email testing. |
| `file-storage` | File sync and sharing, file managers, object storage and file backups. |
| `finance` | Personal budgeting, bookkeeping, accounting, invoicing and trading. |
| `gaming` | Game servers and game server panels. |
| `home-automation` | Smart home, IoT platforms, MQTT brokers and cameras. |
| `infrastructure` | Start pages for your services, container management, web servers and homelab tools. |
| `media` | Media servers, photo libraries, music, video, books, podcasts, feed readers, downloaders and media trackers. |
| `monitoring` | Uptime checks, status pages, metrics, logs, tracing, error tracking and alerting. |
| `networking` | DNS, ad blocking, VPNs, tunnels, reverse proxies, routers and speed tests. |
| `productivity` | Notes, tasks, project management, bookmarks, office documents, diagrams, spreadsheets and personal organisers. |
| `security` | Identity and single sign-on, password and secret managers, certificates, intrusion detection and security testing. |
| `social` | Forums, Q&A sites and federated social networks. |
| `utilities` | General-purpose web tools: browsers and desktops in a container, file and PDF converters, URL shorteners, search. |

## Tags

| Tag | Use it for |
| --- | --- |
| `agents` | AI agents and agent platforms. |
| `chatbot` | Chat interfaces for AI models and chatbot builders. |
| `llm` | LLM gateways, LLM app platforms and LLM observability. |
| `mcp` | Apps that serve or manage Model Context Protocol endpoints. |
| `notes` | Note-taking and personal knowledge apps. |
| `tasks` | To-do lists, kanban boards and project management. |
| `bookmarks` | Bookmark managers, read-it-later apps and web archives. |
| `git` | Git hosting and Git tooling. |
| `api` | Apps whose main interface is an HTTP API. |
| `low-code` | Low-code and no-code builders, including spreadsheet-style databases. |
| `backend` | Backend platforms that give apps a database, auth and APIs. |
| `video` | Video streaming, hosting, recording and editing. |
| `music` | Music servers, radio and audio streaming. |
| `photos` | Photo libraries and image hosting. |
| `books` | E-books, comics and audiobooks. |
| `downloaders` | Torrent clients, video downloaders and media request managers. |
| `rss` | Feed readers and feed generators. |
| `crm` | Customer relationship management. |
| `erp` | Enterprise resource planning suites. |
| `e-commerce` | Online shops and point of sale. |
| `marketing` | Marketing automation, social media scheduling and SEO. |
| `support` | Help desks, ticketing and customer support inboxes. |
| `backup` | Backups of files, databases or photos. |
| `file-sharing` | Sharing files with other people. |
| `object-storage` | S3-compatible object storage. |
| `uptime` | Uptime checks, heartbeats and status pages. |
| `logs` | Log collection, search and tracing. |
| `metrics` | Metrics collection, dashboards and server monitoring. |
| `chat` | Text and voice chat for teams and communities. |
| `whatsapp` | WhatsApp APIs, gateways and bots. |
| `video-calls` | Video meetings and real-time audio and video. |
| `authentication` | Identity providers, single sign-on and two-factor authentication. |
| `passwords` | Password managers. |
| `newsletter` | Newsletters and mailing lists. |
| `budgeting` | Personal budgets, expense sharing and subscription tracking. |
| `accounting` | Bookkeeping, accounting and invoicing. |
| `blog` | Blogging platforms. |
