<div align="center">

<img src="assets/logo.svg" alt="The Best Claude Skills logo" width="520">

**Practical, readable skills that help Claude do real work, from code review to SEO, design, video, security, cloud, HR, and CRM.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1.svg)](https://agentskills.io/specification)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Quick start](#quick-start) · [Skills](#skills) · [Best on GitHub](#best-on-github) · [Contribute](#contribute)

</div>

---

## Why this collection

- **Ready to use.** Install one skill or a whole category.
- **Same structure everywhere.** When to use it, steps, example, output format, mistakes, limits.
- **Honest.** Each skill says what it cannot do.
- **Checked automatically.** Frontmatter, names, links, and indexes are validated in CI.

## Quick start

Inside Claude Code:

```text
/plugin marketplace add zidniryi/the-best-claude-skills
/plugin install programming@the-best-claude-skills
```

Or copy single skills from a clone (Python 3.9+):

```bash
python scripts/install.py pull-request-review technical-seo-audit
```

Do not install everything: with all 20 categories installed, the smaller model loaded the expected skill in only 22 of 40 test requests ([details](docs/evaluation.md#seventh-round-every-category-installed)). Start with a small pack, or search for what you need:

```bash
python scripts/install.py --pack web-agency     # also: developer, marketing, small-business, hr
python scripts/install.py --search wordpress slow
```

You can also browse the [searchable catalog](https://zidniryi.space/the-best-claude-skills/) online, or open [`docs/index.html`](docs/index.html) from a clone.

Then just ask:

```text
Review my branch before I merge it.
Audit why these pages are not indexed.
Turn this meeting transcript into action items.
```

More options and troubleshooting: [Getting started](docs/getting-started.md).

> [!IMPORTANT]
> Skills are instructions your assistant follows. Read a skill before installing it, from this repository or any other.

## Skills

<!-- catalog:start -->
| Category | Skills |
|---|---|
| 🎨 [Creative & Design](skills/design/README.md) | 23 |
| 🎬 [Video, Audio & Media](skills/video-audio/README.md) | 18 |
| 💻 [Programming & Software Engineering](skills/programming/README.md) | 55 |
| 🤖 [AI & Agent Development](skills/ai-agents/README.md) | 18 |
| 📈 [SEO & Digital Marketing](skills/seo-marketing/README.md) | 23 |
| 🔐 [Cybersecurity & Privacy](skills/cybersecurity/README.md) | 14 |
| ☁️ [Cloud & Infrastructure](skills/cloud-infrastructure/README.md) | 22 |
| 🤝 [CRM, Sales & Business](skills/crm-business/README.md) | 25 |
| 👥 [HR & Recruitment](skills/human-resources/README.md) | 16 |
| 📊 [Data, Analytics & ML](skills/data-analytics/README.md) | 13 |
| 📝 [Product, Docs & Open Source](skills/product-docs/README.md) | 9 |
| ⚖️ [Finance & Legal](skills/finance-legal/README.md) | 6 |
| 🧩 [Platforms: CMS, E-commerce, Web3, Games, No-Code](skills/platforms/README.md) | 28 |
| 🎓 [Productivity, Education & Research](skills/productivity-education/README.md) | 11 |
| 📦 [Supply Chain, Logistics & Manufacturing](skills/supply-chain/README.md) | 4 |
| 🏗️ [Real Estate & Construction](skills/real-estate-construction/README.md) | 4 |
| ✈️ [Travel, Hospitality & Events](skills/travel-events/README.md) | 4 |
| 🌱 [Nonprofit & Public Sector](skills/nonprofit-public/README.md) | 4 |
| 🏥 [Healthcare Administration](skills/healthcare-admin/README.md) | 4 |
| 🌐 [Networking & IT Administration](skills/networking-it/README.md) | 12 |

<details>
<summary><b>🎨 Creative & Design</b> (23)</summary>

| Skill | What it does |
|---|---|
| [3D Design and Scene Planning](skills/design/3d-scene-planning/SKILL.md) | Plan 3D models, scenes, and renders (Blender, Three.js) with references, topology, lighting, and performance budgets. |
| [Accessibility Audit](skills/design/accessibility-audit/SKILL.md) | Audit a web interface against WCAG 2.2 AA with keyboard, screen reader, and contrast checks. |
| [After Effects Animation](skills/design/adobe-after-effects/SKILL.md) | Build After Effects compositions with easing, expressions, and render settings. |
| [Branding and Identity](skills/design/brand-identity/SKILL.md) | Develop brand positioning, voice, colour, and typography guidelines. |
| [Canva Brand Kit and Templates](skills/design/canva-brand-kit/SKILL.md) | Set up brand colours, fonts, logos, and locked templates in Canva for a team. |
| [Canva Design](skills/design/canva-design/SKILL.md) | Plan and produce Canva designs with layout, brand styles, sizes, and export settings. |
| [Color and Typography Systems](skills/design/color-and-typography/SKILL.md) | Build an accessible palette and type scale with tested contrast. |
| [Design Systems and Tokens](skills/design/design-system-tokens/SKILL.md) | Create or audit a design system with primitive and semantic tokens, component specs, and states. |
| [HTML Email Design](skills/design/email-template-design/SKILL.md) | Build responsive HTML email templates that render across mail clients. |
| [Figma Component Library](skills/design/figma-component-library/SKILL.md) | Organize Figma components, variants, properties, and variables into a maintainable library. |
| [Figma to Code Handoff](skills/design/figma-handoff/SKILL.md) | Turn Figma designs into accurate implementation specs or code using auto layout, variables, and component mapping. |
| [Graphic Design](skills/design/graphic-design/SKILL.md) | Compose posters, social graphics, and marketing visuals with hierarchy, grid, and export specs. |
| [Illustrator Vector Work](skills/design/illustrator-vector-work/SKILL.md) | Create logos, icons, and print artwork with clean vector construction. |
| [Web and Landing Page Design](skills/design/landing-page-design/SKILL.md) | Plan and build conversion-focused landing pages with clear message hierarchy and responsive layout. |
| [Photoshop Photo Editing](skills/design/photoshop-editing/SKILL.md) | Plan non-destructive retouching, masking, and export workflows in Photoshop. |
| [Presentation Design](skills/design/presentation-design/SKILL.md) | Structure and design slide decks with a clear narrative and one idea per slide. |
| [SVG Illustration and Icons](skills/design/svg-illustration/SKILL.md) | Create clean, accessible SVG illustrations and icon sets with a consistent style. |
| [UI Design](skills/design/ui-design/SKILL.md) | Design application screens with layout, hierarchy, components, and states. |
| [UI/UX Review](skills/design/ui-ux-review/SKILL.md) | Critique an interface for usability, accessibility, and visual hierarchy with prioritized fixes. |
| [User Research](skills/design/user-research/SKILL.md) | Plan interviews and usability tests, then synthesize findings into evidence-backed insights. |
| [UX Writing](skills/design/ux-writing/SKILL.md) | Write interface text such as buttons, errors, empty states, and confirmations. |
| [Website Design](skills/design/web-design/SKILL.md) | Plan multi-page website structure, navigation, visual style, and responsive behaviour. |
| [Wireframing and Prototyping](skills/design/wireframing/SKILL.md) | Turn ideas into low-fidelity wireframes and clickable flows for quick testing. |

</details>

<details>
<summary><b>🎬 Video, Audio & Media</b> (18)</summary>

| Skill | What it does |
|---|---|
| [AI Video Generation](skills/video-audio/ai-video-prompting/SKILL.md) | Write consistent prompts and shot plans for AI video generators. |
| [Audio Editing and Cleanup](skills/video-audio/audio-cleanup/SKILL.md) | Clean and master spoken audio with noise reduction, EQ, compression, and loudness targets. |
| [CapCut Editing](skills/video-audio/capcut-short-video/SKILL.md) | Edit short videos in CapCut with cuts, captions, pacing, and safe audio. |
| [Color Correction and Grading](skills/video-audio/color-grading/SKILL.md) | Correct exposure and white balance, match shots, and apply a consistent look. |
| [DaVinci Resolve Workflow](skills/video-audio/davinci-resolve-workflow/SKILL.md) | Edit, grade, mix, and deliver in DaVinci Resolve. |
| [FFmpeg Media Automation](skills/video-audio/ffmpeg-automation/SKILL.md) | Write safe FFmpeg and ffprobe commands to convert, trim, resize, and batch process media. |
| [Livestream Production](skills/video-audio/livestream-production/SKILL.md) | Set up a live stream with scenes, audio, bitrate, moderation, and failure plans. |
| [Motion Graphics](skills/video-audio/motion-graphics/SKILL.md) | Plan animated titles, lower thirds, and explainers with timing, easing, and export settings. |
| [Podcast Production](skills/video-audio/podcast-production/SKILL.md) | Plan and produce podcast episodes with outlines, interview questions, show notes, and publishing checklist. |
| [Premiere Pro Editing](skills/video-audio/premiere-pro-editing/SKILL.md) | Organize and edit projects in Premiere Pro with proxies, sequences, audio, and export. |
| [Scriptwriting and Storyboarding](skills/video-audio/script-storyboard/SKILL.md) | Write video scripts and storyboards with scenes, shots, dialogue, and timing. |
| [Short-form Video](skills/video-audio/short-form-video/SKILL.md) | Write vertical video scripts for Reels, Shorts, and TikTok with hook, beats, captions, and loop. |
| [Subtitles and Captions](skills/video-audio/subtitles-captions/SKILL.md) | Create and fix SRT or VTT captions with readable timing and line breaks. |
| [Thumbnail Design](skills/video-audio/thumbnail-design/SKILL.md) | Design video thumbnails that are clear at small size and honest about content. |
| [Video Editing and Production](skills/video-audio/video-editing-plan/SKILL.md) | Plan shoots and edits with shot lists, cut structure, pacing, audio, and export settings, including FFmpeg commands. |
| [Video Production Planning](skills/video-audio/video-production-planning/SKILL.md) | Organize a shoot with schedule, crew, equipment, locations, and releases. |
| [Voiceover Production](skills/video-audio/voiceover-production/SKILL.md) | Prepare voiceover scripts, direction, recording checks, and file delivery. |
| [YouTube Content Creation](skills/video-audio/youtube-packaging/SKILL.md) | Plan YouTube videos with title, thumbnail concept, hook, structure, description, and chapters. |

</details>

<details>
<summary><b>💻 Programming & Software Engineering</b> (55)</summary>

| Skill | What it does |
|---|---|
| [Angular Development](skills/programming/angular-development/SKILL.md) | Build Angular applications with standalone components, signals or RxJS, and typed forms. |
| [API Design](skills/programming/api-design/SKILL.md) | Design consistent REST or GraphQL APIs with contracts, errors, pagination, auth, and versioning. |
| [Architecture and System Design](skills/programming/architecture-decision/SKILL.md) | Compare system design options and record the decision as an ADR. |
| [Astro Site Development](skills/programming/astro-site-development/SKILL.md) | Build fast content and marketing sites with Astro, content collections, and islands. |
| [Authentication and Authorization](skills/programming/authentication-authorization/SKILL.md) | Implement login, sessions, OAuth or OIDC, and role or object permissions using proven libraries. |
| [Background Jobs and Scheduling](skills/programming/background-jobs/SKILL.md) | Move slow or scheduled work into queues and cron jobs that are idempotent and observable. |
| [Caching Strategy](skills/programming/caching-strategy/SKILL.md) | Choose what to cache, where, and how to invalidate it across browser, CDN, and server. |
| [Codebase Onboarding](skills/programming/codebase-onboarding/SKILL.md) | Map an unfamiliar repository and explain how to run it, where things live, and how a request flows. |
| [Commit Messages and PR Descriptions](skills/programming/commit-and-pr-writing/SKILL.md) | Write clear commit messages and pull request descriptions that explain why a change was made. |
| [Core Web Vitals](skills/programming/core-web-vitals/SKILL.md) | Improve LCP, INP, and CLS on any website with measurement-led fixes to images, fonts, scripts, and layout. |
| [Database Schema Design](skills/programming/database-schema-design/SKILL.md) | Design relational schemas, indexes, and safe migrations. |
| [Dates and Time Zones](skills/programming/date-time-handling/SKILL.md) | Handle dates, time zones, and daylight saving correctly in storage, queries, and display. |
| [Dependency Upgrades](skills/programming/dependency-upgrade/SKILL.md) | Upgrade libraries and frameworks safely using changelogs, small steps, and tests. |
| [Django Development](skills/programming/django-development/SKILL.md) | Build Django apps with models, forms or serializers, permissions, and efficient ORM queries. |
| [.NET Development](skills/programming/dotnet-development/SKILL.md) | Build ASP.NET Core APIs with dependency injection, async, and Entity Framework practices. |
| [FastAPI Development](skills/programming/fastapi-development/SKILL.md) | Build FastAPI services with Pydantic models, dependencies, and correct async use. |
| [Filament Admin Panels](skills/programming/filament-admin-panel/SKILL.md) | Build Laravel admin panels with Filament resources, forms, tables, and policies. |
| [Secure File Uploads](skills/programming/file-upload-handling/SKILL.md) | Accept user files safely with type and size checks, safe storage, and access control. |
| [Flutter Development](skills/programming/flutter-development/SKILL.md) | Build Flutter apps with composable widgets, state management, and efficient rebuilds. |
| [Full-stack Feature Delivery](skills/programming/full-stack-feature/SKILL.md) | Deliver a feature across database, API, and UI in thin verifiable slices. |
| [Git Workflow](skills/programming/git-workflow/SKILL.md) | Manage branches, commits, rebases, conflicts, and recovery without losing work. |
| [Go Services](skills/programming/go-service/SKILL.md) | Write idiomatic Go services with context, error wrapping, and safe concurrency. |
| [GraphQL Development](skills/programming/graphql-development/SKILL.md) | Design GraphQL schemas and resolvers with batching, pagination, and authorization. |
| [Implementation Planning](skills/programming/implementation-planning/SKILL.md) | Turn a feature or change request into a step-by-step plan grounded in the actual code, with risks and checks. |
| [Internationalization and Localization](skills/programming/internationalization/SKILL.md) | Prepare apps and sites for multiple languages and regions with message catalogs and locale formatting. |
| [Java and Spring Boot](skills/programming/java-spring/SKILL.md) | Build Spring Boot services with layered design, validation, transactions, and tests. |
| [Laravel Deployment](skills/programming/laravel-deployment/SKILL.md) | Deploy Laravel safely with environment config, caching, migrations, queues, and rollback. |
| [PHP and Laravel Development](skills/programming/laravel-development/SKILL.md) | Build secure, maintainable Laravel features with validation, authorization, Eloquent, queues, and tests. |
| [Laravel Livewire](skills/programming/laravel-livewire/SKILL.md) | Build reactive Laravel interfaces with Livewire components, validation, and efficient updates. |
| [Laravel Testing](skills/programming/laravel-testing/SKILL.md) | Write Laravel feature and unit tests with factories, fakes, and database isolation. |
| [Legacy Code Modernization](skills/programming/legacy-modernization/SKILL.md) | Understand and migrate old codebases incrementally with a strangler approach. |
| [Mobile App Development](skills/programming/mobile-app-development/SKILL.md) | Plan and build mobile apps (React Native, Flutter, SwiftUI, Kotlin) with offline handling, permissions, and store readiness. |
| [Money and Currency Handling](skills/programming/money-handling/SKILL.md) | Calculate prices, taxes, discounts, and currency conversion without rounding errors. |
| [MongoDB Data Modeling](skills/programming/mongodb-data-modeling/SKILL.md) | Model MongoDB documents and indexes around access patterns. |
| [Node.js Service Development](skills/programming/nodejs-service/SKILL.md) | Build production-ready Node.js services with validation, error handling, logging, and graceful shutdown. |
| [Playwright End-to-End Testing](skills/programming/playwright-e2e-testing/SKILL.md) | Write stable Playwright tests with role-based locators, isolated data, and traces. |
| [Pull Request Review](skills/programming/pull-request-review/SKILL.md) | Checklist for reviewing code changes and ranking bugs by severity. |
| [Python Project Engineering](skills/programming/python-project/SKILL.md) | Set up and maintain clean Python projects with pyproject.toml, typing, tests, and linting. |
| [React Native Development](skills/programming/react-native-development/SKILL.md) | Build React Native and Expo apps with smooth lists, navigation, and native permissions. |
| [React and Next.js Performance](skills/programming/react-nextjs-performance/SKILL.md) | Diagnose and fix slow React or Next.js pages (rendering, data fetching, bundle size, Core Web Vitals). |
| [Realtime and WebSockets](skills/programming/realtime-features/SKILL.md) | Implement chat, notifications, or live updates with WebSockets or server-sent events, handling reconnects and scale. |
| [Redis Patterns](skills/programming/redis-usage/SKILL.md) | Use Redis for caching, rate limiting, queues, and locks with expiry and failure handling. |
| [Safe Refactoring](skills/programming/refactoring/SKILL.md) | Improve code structure in small behaviour-preserving steps guarded by tests. |
| [Responsible Web Scraping](skills/programming/responsible-web-scraping/SKILL.md) | Collect public web data politely and legally with rate limits, caching, and checks of terms. |
| [Rust Development](skills/programming/rust-development/SKILL.md) | Write Rust with clear ownership, error types, and tests, and resolve borrow checker errors. |
| [Bash and PowerShell Scripting](skills/programming/shell-scripting/SKILL.md) | Write safe, portable automation scripts with error handling and dry runs. |
| [SQL Query Optimization](skills/programming/sql-optimization/SKILL.md) | Method for making database queries faster without changing their results. |
| [Svelte and SvelteKit](skills/programming/svelte-development/SKILL.md) | Build Svelte and SvelteKit apps with load functions, form actions, and correct reactivity. |
| [Systematic Debugging](skills/programming/systematic-debugging/SKILL.md) | Find the root cause of a bug, failing test, or crash through reproduction and hypothesis testing before changing code. |
| [Tailwind CSS](skills/programming/tailwind-css/SKILL.md) | Build consistent responsive interfaces with Tailwind utilities, theme tokens, and reusable components. |
| [Test Strategy and QA](skills/programming/test-strategy/SKILL.md) | Plan and write tests that catch real regressions (unit, integration, end-to-end) and fix flaky ones. |
| [TypeScript Typing](skills/programming/typescript-typing/SKILL.md) | Model data with strict TypeScript types, narrowing, and generics without escaping to any. |
| [Verify Before Done](skills/programming/verify-before-done/SKILL.md) | Prove a change works before reporting it finished, by running it and checking the actual behaviour. |
| [Vue and Nuxt Development](skills/programming/vue-nuxt-development/SKILL.md) | Build and refactor Vue 3 and Nuxt applications with Composition API, SSR-safe data fetching, and typed components. |
| [Webhook Integration](skills/programming/webhook-integration/SKILL.md) | Receive and send webhooks with signature checks, idempotency, retries, and monitoring. |

</details>

<details>
<summary><b>🤖 AI & Agent Development</b> (18)</summary>

| Skill | What it does |
|---|---|
| [AI Agent Design](skills/ai-agents/agent-design/SKILL.md) | Design a tool-using LLM agent with clear goals, tools, stop conditions, and safety boundaries. |
| [Agent Memory](skills/ai-agents/agent-memory/SKILL.md) | Design what an agent remembers across sessions, with expiry, correction, and privacy. |
| [Agent Skill Authoring](skills/ai-agents/agent-skill-authoring/SKILL.md) | Write and test SKILL.md files that trigger at the right time and improve results. |
| [Agent Tool Design](skills/ai-agents/agent-tool-design/SKILL.md) | Design function and tool schemas that models call correctly. |
| [AI Application Development](skills/ai-agents/ai-app-architecture/SKILL.md) | Architect an AI product from prototype to production with model access, data, evaluation, and monitoring. |
| [AI Safety Guardrails](skills/ai-agents/ai-guardrails/SKILL.md) | Add input and output checks, fallbacks, and escalation to AI products. |
| [Chatbot Conversation Design](skills/ai-agents/chatbot-conversation-design/SKILL.md) | Design chatbot flows, tone, fallbacks, and human handoff. |
| [Context Engineering](skills/ai-agents/context-engineering/SKILL.md) | Decide what information an agent sees, when, and how much, to keep long tasks accurate. |
| [Fine-tuning Data Preparation](skills/ai-agents/fine-tuning-dataset/SKILL.md) | Decide whether fine-tuning is needed and prepare clean, split training data. |
| [LLM and Agent Evaluation](skills/ai-agents/llm-evaluation/SKILL.md) | Build evaluation sets and graders to measure LLM or agent quality and catch regressions. |
| [LLM Integration](skills/ai-agents/llm-integration/SKILL.md) | Integrate a language model API into an application with streaming, structured output, retries, caching, and cost control. |
| [Local AI with Ollama](skills/ai-agents/local-llm-ollama/SKILL.md) | Run language models locally with Ollama, choosing model size and quantization for the hardware. |
| [MCP Server Development](skills/ai-agents/mcp-server-development/SKILL.md) | Design and build Model Context Protocol servers with well-shaped tools, resources, validation, and auth. |
| [Multi-Agent Orchestration](skills/ai-agents/multi-agent-orchestration/SKILL.md) | Split work across multiple agents with clear contracts, isolation, and verification. |
| [Prompt Engineering](skills/ai-agents/prompt-engineering/SKILL.md) | Write and improve prompts and system prompts, testing changes against examples. |
| [Prompt Injection Defense](skills/ai-agents/prompt-injection-defense/SKILL.md) | Protect LLM apps from instructions hidden in untrusted content by limiting privileges and requiring approval. |
| [RAG System Design](skills/ai-agents/rag-system-design/SKILL.md) | Design retrieval-augmented generation over documents with chunking, hybrid search, citations, and evaluation. |
| [Vector Database Selection](skills/ai-agents/vector-database-selection/SKILL.md) | Choose and configure vector storage by corpus size, filtering, updates, and operations. |

</details>

<details>
<summary><b>📈 SEO & Digital Marketing</b> (23)</summary>

| Skill | What it does |
|---|---|
| [AI Search Visibility](skills/seo-marketing/ai-search-optimization/SKILL.md) | Make content easy for AI answer engines to understand and cite through clear facts and structure. |
| [GA4, GTM, and Search Console Measurement](skills/seo-marketing/analytics-tracking-plan/SKILL.md) | Design an event tracking plan for Google Analytics 4 and Tag Manager and verify it. |
| [Content Audit](skills/seo-marketing/content-audit/SKILL.md) | Decide which pages to keep, improve, merge, or remove using performance data. |
| [Conversion Rate Optimization](skills/seo-marketing/conversion-rate-optimization/SKILL.md) | Diagnose funnel drop-off and design A/B tests with hypotheses and sample size. |
| [Marketing Copywriting](skills/seo-marketing/copywriting/SKILL.md) | Write headlines, landing page, and ad copy grounded in customer language. |
| [Email Deliverability](skills/seo-marketing/email-deliverability/SKILL.md) | Diagnose email landing in spam by checking authentication, reputation, list quality, and content. |
| [Email Marketing](skills/seo-marketing/email-marketing/SKILL.md) | Plan email campaigns and lifecycle sequences with segmentation, copy, and deliverability checks. |
| [Google Business Profile Management](skills/seo-marketing/google-business-profile/SKILL.md) | Keep a business profile accurate with categories, services, photos, posts, and review replies. |
| [Google Search Console Analysis](skills/seo-marketing/google-search-console/SKILL.md) | Read Search Console performance and indexing reports to find opportunities and problems. |
| [Google Tag Manager Implementation](skills/seo-marketing/google-tag-manager/SKILL.md) | Configure GTM containers with data layer, triggers, variables, and safe publishing. |
| [Internal Linking](skills/seo-marketing/internal-linking/SKILL.md) | Plan hubs and contextual links so important pages are discoverable. |
| [Keyword Research and Content Strategy](skills/seo-marketing/keyword-research/SKILL.md) | Group keywords by intent into topic clusters and a prioritized content plan. |
| [Off-page SEO and Link Building](skills/seo-marketing/link-building/SKILL.md) | Plan ethical link earning with linkable assets, prospecting, and personalized outreach. |
| [Local SEO](skills/seo-marketing/local-seo/SKILL.md) | Improve local visibility through business profile, NAP consistency, reviews, and location pages. |
| [Marketing Performance Reporting](skills/seo-marketing/marketing-reporting/SKILL.md) | Build monthly marketing reports that connect channels to outcomes and next actions. |
| [On-page SEO](skills/seo-marketing/on-page-seo/SKILL.md) | Optimize a page's title, description, headings, content, and internal links for search intent. |
| [Paid Search Campaigns](skills/seo-marketing/paid-search-campaign/SKILL.md) | Structure search ad campaigns with keywords, negatives, copy, landing pages, and budget guardrails. |
| [Programmatic SEO](skills/seo-marketing/programmatic-seo/SKILL.md) | Design template-driven pages at scale with unique value, data quality gates, and controlled indexing. |
| [Schema Markup](skills/seo-marketing/schema-markup/SKILL.md) | Write and validate JSON-LD structured data (Organization, Product, Article, LocalBusiness, Breadcrumb). |
| [SEO Content Brief](skills/seo-marketing/seo-content-brief/SKILL.md) | Create a writer brief with intent, outline, sources, and internal links. |
| [SEO Site Migration](skills/seo-marketing/seo-site-migration/SKILL.md) | Plan redirects, checks, and monitoring so a redesign or domain move keeps search traffic. |
| [Social Media Marketing](skills/seo-marketing/social-media-calendar/SKILL.md) | Build a social content calendar with pillars, platform-specific posts, and metrics. |
| [Technical SEO Audit](skills/seo-marketing/technical-seo-audit/SKILL.md) | Checklist for diagnosing why a website is missing from search. |

</details>

<details>
<summary><b>🔐 Cybersecurity & Privacy</b> (14)</summary>

| Skill | What it does |
|---|---|
| [API Security Review](skills/cybersecurity/api-security-review/SKILL.md) | Check APIs against common risks such as broken object authorization, excessive data, and missing limits. |
| [Authorized Penetration Test Planning](skills/cybersecurity/authorized-pentest-planning/SKILL.md) | Plan scoped, authorized penetration tests with rules of engagement and reporting. |
| [Cloud Security Review](skills/cybersecurity/cloud-security-review/SKILL.md) | Review cloud identity, network exposure, storage, and logging with read-only checks. |
| [Compliance Readiness](skills/cybersecurity/compliance-readiness/SKILL.md) | Prepare for SOC 2 or ISO 27001 by mapping controls, evidence, and gaps. |
| [Incident Response](skills/cybersecurity/incident-response/SKILL.md) | Guide containment, investigation, recovery, and post-incident review for security or production incidents. |
| [Infrastructure Security Review](skills/cybersecurity/infrastructure-security/SKILL.md) | Review servers, networks, and remote access for exposed services, weak authentication, and missing patches. |
| [OWASP Top 10 Review](skills/cybersecurity/owasp-top-ten-review/SKILL.md) | Check a web application category by category against the OWASP Top 10 and record evidence. |
| [Privacy and Compliance Data Mapping](skills/cybersecurity/privacy-data-mapping/SKILL.md) | Inventory personal data flows and check GDPR-style obligations such as purpose, retention, and subject rights. |
| [Secrets Management](skills/cybersecurity/secrets-management/SKILL.md) | Find exposed secrets and move to vaults, rotation, and least privilege. |
| [Secure Coding Review](skills/cybersecurity/secure-code-review/SKILL.md) | Checklist for finding exploitable weaknesses in code, with attack paths and fixes. |
| [Security Awareness Training](skills/cybersecurity/security-awareness-training/SKILL.md) | Create short staff training on phishing, passwords, devices, and reporting. |
| [Software Supply Chain Security](skills/cybersecurity/supply-chain-security/SKILL.md) | Reduce risk from dependencies, CI actions, and build artefacts. |
| [Threat Modeling](skills/cybersecurity/threat-modeling/SKILL.md) | Model threats to a system with data flow diagrams and STRIDE, producing prioritized mitigations. |
| [Vulnerability Assessment and Triage](skills/cybersecurity/vulnerability-triage/SKILL.md) | Triage scanner findings and CVEs by real exposure and plan remediation. |

</details>

<details>
<summary><b>☁️ Cloud & Infrastructure</b> (22)</summary>

| Skill | What it does |
|---|---|
| [Ansible Automation](skills/cloud-infrastructure/ansible-automation/SKILL.md) | Write idempotent Ansible playbooks and roles with check mode and vaulted secrets. |
| [AWS Architecture](skills/cloud-infrastructure/aws-architecture/SKILL.md) | Design AWS workloads with networking, compute, data, identity, and cost trade-offs. |
| [Azure Architecture](skills/cloud-infrastructure/azure-architecture/SKILL.md) | Design Azure solutions with resource groups, identity, networking, and managed services. |
| [Backup and Disaster Recovery](skills/cloud-infrastructure/backup-disaster-recovery/SKILL.md) | Design backups with RPO and RTO targets and tested restores. |
| [CI/CD Pipelines](skills/cloud-infrastructure/cicd-pipeline/SKILL.md) | Design secure, fast CI/CD pipelines with caching, tests, deploy gates, and rollback. |
| [AWS, Google Cloud, and Azure Cost Review](skills/cloud-infrastructure/cloud-cost-review/SKILL.md) | Review cloud architecture and billing for waste and risk on AWS, Google Cloud, or Azure. |
| [Cloudflare Workers and Edge](skills/cloud-infrastructure/cloudflare-workers/SKILL.md) | Build and configure Cloudflare Workers, caching, and DNS with Wrangler. |
| [DevOps Engineering Practices](skills/cloud-infrastructure/devops-practices/SKILL.md) | Assess how software moves from commit to production and plan improvements using delivery metrics. |
| [DNS and SSL Setup](skills/cloud-infrastructure/dns-ssl-setup/SKILL.md) | Configure DNS records, TLS certificates, and email authentication, and debug resolution. |
| [Docker Compose Stacks](skills/cloud-infrastructure/docker-compose-stack/SKILL.md) | Run multi-service apps with Compose using healthchecks, volumes, and networks. |
| [Docker Images](skills/cloud-infrastructure/dockerfile-optimization/SKILL.md) | Write small, secure, cache-friendly Dockerfiles and Compose files. |
| [Google Cloud Architecture](skills/cloud-infrastructure/gcp-architecture/SKILL.md) | Design Google Cloud workloads using projects, IAM, Cloud Run, and data services. |
| [GitHub Actions](skills/cloud-infrastructure/github-actions/SKILL.md) | Write and debug GitHub Actions workflows with matrices, caching, and least permissions. |
| [Kubernetes Troubleshooting](skills/cloud-infrastructure/kubernetes-troubleshooting/SKILL.md) | Diagnose pods that crash, stay pending, or cannot be reached, using read-only kubectl first. |
| [Linux and VPS Administration](skills/cloud-infrastructure/linux-vps-hardening/SKILL.md) | Set up and harden a Linux VPS with SSH keys, firewall, updates, and backups without locking yourself out. |
| [Load and Performance Testing](skills/cloud-infrastructure/load-testing/SKILL.md) | Design load tests with realistic traffic, pass criteria, and safe targets. |
| [Log Analysis](skills/cloud-infrastructure/log-analysis/SKILL.md) | Investigate server and application logs to find error patterns and timelines. |
| [Server Monitoring and Alerting](skills/cloud-infrastructure/monitoring-alerting/SKILL.md) | Set up metrics, logs, uptime checks, and actionable alerts based on user impact. |
| [Nginx Configuration](skills/cloud-infrastructure/nginx-configuration/SKILL.md) | Configure Nginx reverse proxy, TLS, redirects, caching, and headers, and debug 502 errors. |
| [Release and Deployment Strategy](skills/cloud-infrastructure/release-deployment/SKILL.md) | Choose rolling, blue-green, or canary releases with health gates and rollback. |
| [Reliability and SLOs](skills/cloud-infrastructure/sre-slo/SKILL.md) | Define service level objectives, error budgets, and on-call practice. |
| [Infrastructure as Code](skills/cloud-infrastructure/terraform-iac/SKILL.md) | Write and review Terraform or OpenTofu with modules, remote state, and safe plan review. |

</details>

<details>
<summary><b>🤝 CRM, Sales & Business</b> (25)</summary>

| Skill | What it does |
|---|---|
| [Business Development Proposals](skills/crm-business/business-proposal/SKILL.md) | Write proposals with client problem, scope, pricing assumptions, and terms. |
| [CRM Data Management](skills/crm-business/crm-data-hygiene/SKILL.md) | Clean and govern CRM data in HubSpot, Salesforce, Odoo, or spreadsheets with deduplication and field rules. |
| [Customer Relationship Management Strategy](skills/crm-business/crm-strategy/SKILL.md) | Design customer lifecycle, segments, touchpoints, and ownership. |
| [Customer Success](skills/crm-business/customer-success/SKILL.md) | Plan onboarding, health scores, renewals, and churn follow-up. |
| [Customer Support](skills/crm-business/customer-support-triage/SKILL.md) | Classify tickets by urgency and draft accurate, empathetic replies with escalation rules. |
| [ERP Selection and Rollout](skills/crm-business/erp-selection/SKILL.md) | Compare ERP options and plan phased implementation and data migration. |
| [Help Center Articles](skills/crm-business/help-center-articles/SKILL.md) | Write support articles that solve one customer problem with tested steps. |
| [HubSpot Setup](skills/crm-business/hubspot-setup/SKILL.md) | Set up HubSpot properties, pipelines, lists, and workflows with clean data rules. |
| [Incident Postmortems](skills/crm-business/incident-postmortem/SKILL.md) | Write blameless postmortems with timeline, contributing factors, and owned actions. |
| [Jira Project Setup](skills/crm-business/jira-project-setup/SKILL.md) | Configure Jira issue types, workflows, boards, and reports that match how a team works. |
| [Lead Generation and Qualification](skills/crm-business/lead-qualification/SKILL.md) | Define ideal customer profile, lead scoring, and compliant outreach. |
| [Meeting Facilitation](skills/crm-business/meeting-facilitation/SKILL.md) | Design agendas with outcomes, timing, roles, and decision rules. |
| [n8n Workflows](skills/crm-business/n8n-workflows/SKILL.md) | Build n8n workflows with triggers, error handling, credentials, and self-hosting care. |
| [Negotiation Preparation](skills/crm-business/negotiation-preparation/SKILL.md) | Prepare interests, alternatives, limits, and concessions before a negotiation. |
| [Odoo Business Configuration](skills/crm-business/odoo-accounting-setup/SKILL.md) | Configure Odoo apps, chart of accounts, taxes, and workflows before customizing. |
| [Odoo and ERP Development](skills/crm-business/odoo-module-development/SKILL.md) | Build and upgrade Odoo modules with models, views, access rights, and tests. |
| [OKR and Goal Planning](skills/crm-business/okr-planning/SKILL.md) | Write objectives and measurable key results with check-ins. |
| [Process Mapping and Improvement](skills/crm-business/process-mapping/SKILL.md) | Map a workflow, find bottlenecks, and propose measurable improvements. |
| [Project Management](skills/crm-business/project-planning/SKILL.md) | Break goals into milestones, tasks, dependencies, risks, and status reports. |
| [Business Analysis](skills/crm-business/requirements-analysis/SKILL.md) | Elicit requirements, map current and future processes, and write testable user stories. |
| [Sales Call Preparation](skills/crm-business/sales-call-preparation/SKILL.md) | Research an account and prepare discovery questions and objection handling. |
| [Sales Automation](skills/crm-business/sales-pipeline-automation/SKILL.md) | Define pipeline stages with exit criteria and automate follow-ups and handoffs. |
| [Salesforce Administration](skills/crm-business/salesforce-administration/SKILL.md) | Configure Salesforce objects, permissions, flows, and reports safely in a sandbox. |
| [Operations Documentation](skills/crm-business/standard-operating-procedures/SKILL.md) | Write standard operating procedures and process documentation that a newcomer can follow. |
| [Zendesk and Help Desk Setup](skills/crm-business/zendesk-setup/SKILL.md) | Set up ticket fields, routing, macros, and service levels in Zendesk or similar. |

</details>

<details>
<summary><b>👥 HR & Recruitment</b> (16)</summary>

| Skill | What it does |
|---|---|
| [Recruitment and Sourcing](skills/human-resources/candidate-sourcing/SKILL.md) | Plan hiring channels, search strings, and respectful candidate outreach. |
| [Compensation Bands](skills/human-resources/compensation-bands/SKILL.md) | Structure pay bands and review equity using market data with sources. |
| [Cover Letter Writing](skills/human-resources/cover-letter-writing/SKILL.md) | Draft a short cover letter linking real experience to a specific role. |
| [Difficult Workplace Conversations](skills/human-resources/difficult-conversations/SKILL.md) | Prepare respectful, factual conversations about performance, conflict, or bad news. |
| [Employee Onboarding](skills/human-resources/employee-onboarding/SKILL.md) | Create 30-60-90 day onboarding plans with access, training, owners, and check-ins. |
| [Engagement and Talent Management](skills/human-resources/engagement-survey/SKILL.md) | Design engagement surveys, analyze results, and plan actions while protecting anonymity. |
| [Exit Interviews](skills/human-resources/exit-interview/SKILL.md) | Run exit interviews and summarize retention themes confidentially. |
| [HR Policies and Documentation](skills/human-resources/hr-policy-writing/SKILL.md) | Write clear HR policies such as leave, remote work, and conduct. |
| [Job Description Writing](skills/human-resources/job-description/SKILL.md) | Write clear, inclusive job descriptions with outcomes, must-have criteria, and process. |
| [Offer Letters](skills/human-resources/offer-and-contract-letters/SKILL.md) | Draft offer letters with role, pay, conditions, and acceptance steps for legal review. |
| [Performance Reviews](skills/human-resources/performance-review/SKILL.md) | Draft fair, evidence-based performance reviews and growth plans. |
| [Resume Screening](skills/human-resources/resume-screening/SKILL.md) | Fair, evidence-based method for comparing job applicants against requirements. |
| [Resume Writing](skills/human-resources/resume-writing/SKILL.md) | Improve a resume with truthful, outcome-focused bullets tailored to a role. |
| [Interview Preparation](skills/human-resources/structured-interview/SKILL.md) | Build structured interview plans with behavioural questions and scoring anchors, or coach a candidate with practice questions. |
| [Talent Management and Succession](skills/human-resources/succession-planning/SKILL.md) | Identify critical roles, successors, and development plans. |
| [Training Needs Analysis](skills/human-resources/training-needs-analysis/SKILL.md) | Identify skill gaps and plan learning linked to work goals. |

</details>

<details>
<summary><b>📊 Data, Analytics & ML</b> (13)</summary>

| Skill | What it does |
|---|---|
| [A/B Test Analysis](skills/data-analytics/ab-test-analysis/SKILL.md) | Check experiment validity and report effect size with uncertainty. |
| [Computer Vision Projects](skills/data-analytics/computer-vision-project/SKILL.md) | Plan image classification or detection work with data collection, labelling, and evaluation. |
| [Data Visualization and Dashboards](skills/data-analytics/dashboard-design/SKILL.md) | Design dashboards and charts that answer specific questions with defined metrics. |
| [Data Analysis](skills/data-analytics/data-analysis/SKILL.md) | Method for getting correct numbers from data files. |
| [Data Cleaning](skills/data-analytics/data-cleaning/SKILL.md) | Clean messy tables with documented, repeatable rules that keep the original intact. |
| [Data Pipeline Engineering](skills/data-analytics/data-pipeline/SKILL.md) | Build reliable ETL or ELT with idempotent loads, tests, and alerts. |
| [Data Extraction from Documents](skills/data-analytics/document-data-extraction/SKILL.md) | Extract structured fields from PDFs, scans, and forms with validation and confidence flags. |
| [Forecasting](skills/data-analytics/forecasting/SKILL.md) | Forecast demand or revenue with baselines, backtests, and ranges. |
| [Google Sheets and Apps Script](skills/data-analytics/google-apps-script/SKILL.md) | Automate Google Sheets with formulas and Apps Script within quotas. |
| [Looker Studio Reporting](skills/data-analytics/looker-studio-reporting/SKILL.md) | Build Looker Studio dashboards with data sources, blends, and calculated fields. |
| [Machine Learning Experiments](skills/data-analytics/ml-experiment/SKILL.md) | Plan and run ML experiments with baselines, leakage checks, and suitable metrics. |
| [Spreadsheet Modeling](skills/data-analytics/spreadsheet-modeling/SKILL.md) | Build clear spreadsheets with inputs, calculations, checks, and formulas that survive edits. |
| [SQL Data Analysis](skills/data-analytics/sql-analysis/SKILL.md) | Answer business questions with correct, readable SQL using CTEs and window functions. |

</details>

<details>
<summary><b>📝 Product, Docs & Open Source</b> (9)</summary>

| Skill | What it does |
|---|---|
| [API Reference Writing](skills/product-docs/api-reference-writing/SKILL.md) | Document endpoints with parameters, examples, errors, and authentication from the source. |
| [DevRel and Open Source](skills/product-docs/open-source-maintenance/SKILL.md) | Prepare and grow an open-source project with contribution docs, issue triage, releases, and honest promotion. |
| [Plain Language Editing](skills/product-docs/plain-language-editing/SKILL.md) | Edit writing so it is short, clear, and natural while keeping meaning and the author's voice. |
| [Product Management](skills/product-docs/product-requirements/SKILL.md) | Write product requirement documents with problem, users, scope, and success metrics. |
| [Release Notes and Changelogs](skills/product-docs/release-notes/SKILL.md) | Turn commits and tickets into user-facing release notes. |
| [Roadmap Prioritization](skills/product-docs/roadmap-prioritization/SKILL.md) | Rank initiatives using impact, effort, confidence, and strategy. |
| [Developer Relations and Technical Blogging](skills/product-docs/technical-blog-writing/SKILL.md) | Write accurate technical articles and tutorials with working code and honest trade-offs. |
| [Technical Writing](skills/product-docs/technical-documentation/SKILL.md) | Write READMEs, tutorials, how-to guides, and API reference that match the code. |
| [User Story Mapping](skills/product-docs/user-story-mapping/SKILL.md) | Arrange user activities into a map and slice releases. |

</details>

<details>
<summary><b>⚖️ Finance & Legal</b> (6)</summary>

| Skill | What it does |
|---|---|
| [Bookkeeping Reconciliation](skills/finance-legal/bookkeeping-reconciliation/SKILL.md) | Match bank transactions to records and list differences. |
| [Legal Contract Review](skills/finance-legal/contract-review/SKILL.md) | Summarize contracts and flag risky or missing clauses for a lawyer to review. |
| [Finance and Accounting Model Review](skills/finance-legal/financial-model-review/SKILL.md) | Build or check budgets, cash-flow forecasts, and unit economics with explicit assumptions. |
| [Invoice Processing](skills/finance-legal/invoice-processing/SKILL.md) | Extract and validate invoice data and flag duplicates or fraud signs. |
| [Pricing Strategy](skills/finance-legal/pricing-strategy/SKILL.md) | Compare pricing models and tiers using costs, value, and alternatives. |
| [Privacy Policy Drafting](skills/finance-legal/privacy-policy-drafting/SKILL.md) | Draft a privacy notice from actual data practices for legal review. |

</details>

<details>
<summary><b>🧩 Platforms: CMS, E-commerce, Web3, Games, No-Code</b> (28)</summary>

| Skill | What it does |
|---|---|
| [Airtable and Notion Systems](skills/platforms/airtable-notion-systems/SKILL.md) | Design lightweight databases, views, and automations in Airtable or Notion. |
| [Amazon Seller Listings](skills/platforms/amazon-seller-listings/SKILL.md) | Write and diagnose Amazon product listings and seller account issues. |
| [E-commerce](skills/platforms/ecommerce-product-listing/SKILL.md) | Write accurate product listings and improve store structure, feeds, and checkout. |
| [Elementor Site Building](skills/platforms/elementor-site-building/SKILL.md) | Build and tidy Elementor pages with global styles, templates, and performance care. |
| [Firebase Development](skills/platforms/firebase-development/SKILL.md) | Build with Firebase auth, Firestore, and functions with secure rules and cost control. |
| [Game Development](skills/platforms/game-design-document/SKILL.md) | Define an original game's core loop, mechanics, scope, and prototype plan. |
| [Godot Development](skills/platforms/godot-game-development/SKILL.md) | Build Godot games with scenes, signals, and typed GDScript. |
| [Magento and Adobe Commerce](skills/platforms/magento-development/SKILL.md) | Extend Magento with modules, plugins, and performance care. |
| [No-Code and Workflow Automation](skills/platforms/no-code-automation/SKILL.md) | Design reliable automations in n8n, Zapier, Make, or similar with error handling and idempotency. |
| [Prisma ORM](skills/platforms/prisma-orm/SKILL.md) | Model data, run migrations, and write efficient queries with Prisma. |
| [Shopee and Tokopedia Selling](skills/platforms/shopee-tokopedia-seller/SKILL.md) | Improve marketplace listings, chat replies, and campaigns for Southeast Asian sellers. |
| [Shopify App Development](skills/platforms/shopify-app-development/SKILL.md) | Build Shopify apps with OAuth, the Admin GraphQL API, webhooks, and extensions. |
| [Shopify Store Setup](skills/platforms/shopify-store-setup/SKILL.md) | Set up a Shopify store with products, collections, shipping, taxes, payments, and launch checks. |
| [Shopify Theme Development](skills/platforms/shopify-theme/SKILL.md) | Customize Shopify themes with Liquid, sections, and performance care. |
| [Blockchain and Web3](skills/platforms/smart-contract-review/SKILL.md) | Review Solidity smart contracts for common vulnerabilities and test coverage before audit. |
| [Headless CMS with Strapi](skills/platforms/strapi-cms/SKILL.md) | Model content, permissions, and APIs in Strapi for frontend consumption. |
| [Stripe Payment Integration](skills/platforms/stripe-payments/SKILL.md) | Integrate Stripe checkout, subscriptions, and webhooks with idempotency and test mode. |
| [Supabase Development](skills/platforms/supabase-development/SKILL.md) | Build with Supabase Postgres, auth, storage, and row level security. |
| [Unity Development](skills/platforms/unity-game-development/SKILL.md) | Build Unity gameplay with components, data assets, and profiling. |
| [Web3 dApp Frontend](skills/platforms/web3-dapp-frontend/SKILL.md) | Build wallet connection and transaction UI with clear states and testnet testing. |
| [Webflow Sites](skills/platforms/webflow-site-building/SKILL.md) | Build maintainable Webflow sites with class structure, CMS collections, and launch checks. |
| [WhatsApp Business Messaging](skills/platforms/whatsapp-business/SKILL.md) | Design WhatsApp Business flows, templates, and replies with consent. |
| [WooCommerce](skills/platforms/woocommerce-store/SKILL.md) | Extend WooCommerce with hooks, safe checkout changes, and performance fixes. |
| [WordPress Block Development](skills/platforms/wordpress-block-development/SKILL.md) | Build custom Gutenberg blocks with block.json, editor controls, and safe rendering. |
| [WordPress and CMS](skills/platforms/wordpress-development/SKILL.md) | Develop and maintain WordPress themes and plugins with escaping, nonces, and capability checks, or plan headless CMS content models. |
| [WordPress Performance](skills/platforms/wordpress-performance/SKILL.md) | Speed up slow WordPress sites by profiling plugins, queries, caching, and images. |
| [WordPress Security Hardening](skills/platforms/wordpress-security-hardening/SKILL.md) | Harden a WordPress site and investigate signs of compromise. |
| [WordPress SEO Setup](skills/platforms/wordpress-seo/SKILL.md) | Configure WordPress for search: permalinks, titles, sitemaps, schema, and indexing settings. |

</details>

<details>
<summary><b>🎓 Productivity, Education & Research</b> (11)</summary>

| Skill | What it does |
|---|---|
| [Decision Support](skills/productivity-education/decision-making/SKILL.md) | Structure a hard choice with options, criteria, risks, and reversibility. |
| [Fact Checking](skills/productivity-education/fact-checking/SKILL.md) | Verify claims in a draft against primary sources and mark what is confirmed, wrong, or unverified. |
| [Email Inbox Triage](skills/productivity-education/inbox-triage/SKILL.md) | Sort email by action needed and draft replies without sending. |
| [Job Interview Practice](skills/productivity-education/interview-practice/SKILL.md) | Run mock interviews for a candidate with feedback on structure and evidence. |
| [Personal Knowledge Base](skills/productivity-education/knowledge-base/SKILL.md) | Organize notes with atomic entries, links, and retrieval habits. |
| [Lesson and Course Planning](skills/productivity-education/lesson-planning/SKILL.md) | Design lessons and courses with learning objectives, activities, and assessment. |
| [Meeting Notes and Actions](skills/productivity-education/meeting-notes-actions/SKILL.md) | Turn transcripts or rough notes into decisions, action items with owners, and follow-up drafts. |
| [Public Speaking Practice](skills/productivity-education/public-speaking-coaching/SKILL.md) | Prepare and rehearse talks with structure, timing, and likely questions. |
| [Education and Research Synthesis](skills/productivity-education/research-synthesis/SKILL.md) | Research a question from multiple sources and report findings with citations and confidence. |
| [Study Guides and Flashcards](skills/productivity-education/study-guide/SKILL.md) | Turn material into summaries, practice questions, and spaced review. |
| [Weekly Review and Planning](skills/productivity-education/weekly-review/SKILL.md) | Review commitments and plan a realistic week. |

</details>

<details>
<summary><b>📦 Supply Chain, Logistics & Manufacturing</b> (4)</summary>

| Skill | What it does |
|---|---|
| [Inventory Planning](skills/supply-chain/inventory-planning/SKILL.md) | Set reorder points and safety stock from demand and lead time data. |
| [Production Quality Control](skills/supply-chain/production-quality-control/SKILL.md) | Plan inspections, record defects, and find root causes in manufacturing. |
| [Shipping and Logistics Coordination](skills/supply-chain/shipping-logistics/SKILL.md) | Compare shipping options, prepare documents checklists, and track exceptions. |
| [Supplier Evaluation](skills/supply-chain/supplier-evaluation/SKILL.md) | Compare suppliers on quality, cost, delivery, and risk with a weighted scorecard. |

</details>

<details>
<summary><b>🏗️ Real Estate & Construction</b> (4)</summary>

| Skill | What it does |
|---|---|
| [Construction Cost Estimating](skills/real-estate-construction/construction-estimating/SKILL.md) | Build quantity takeoffs and estimates with assumptions, waste, and contingency. |
| [Property Listings](skills/real-estate-construction/property-listing/SKILL.md) | Write accurate, fair property listings from verified details. |
| [Rental Property Management](skills/real-estate-construction/rental-property-management/SKILL.md) | Organize tenant communication, maintenance requests, and payment tracking. |
| [Site Safety Planning](skills/real-estate-construction/site-safety-planning/SKILL.md) | Draft task risk assessments and controls for review by a competent person. |

</details>

<details>
<summary><b>✈️ Travel, Hospitality & Events</b> (4)</summary>

| Skill | What it does |
|---|---|
| [Event Planning](skills/travel-events/event-planning/SKILL.md) | Plan events with budget, timeline, vendors, run sheet, and risks. |
| [Hospitality Guest Communication](skills/travel-events/guest-communication/SKILL.md) | Draft replies to booking questions, complaints, and reviews. |
| [Restaurant Menu Engineering](skills/travel-events/restaurant-menu-engineering/SKILL.md) | Analyze dish margin and popularity to improve a menu. |
| [Trip Planning](skills/travel-events/trip-planning/SKILL.md) | Build realistic itineraries with transport, timing, budget, and backups. |

</details>

<details>
<summary><b>🌱 Nonprofit & Public Sector</b> (4)</summary>

| Skill | What it does |
|---|---|
| [Fundraising Campaigns](skills/nonprofit-public/fundraising-campaign/SKILL.md) | Plan donor segments, story, appeals, and follow-up ethically. |
| [Grant Writing](skills/nonprofit-public/grant-writing/SKILL.md) | Draft grant applications matched to funder criteria with budget and measurable outcomes. |
| [Policy Briefs](skills/nonprofit-public/policy-briefs/SKILL.md) | Write short briefs comparing policy options with evidence and trade-offs. |
| [Volunteer Management](skills/nonprofit-public/volunteer-management/SKILL.md) | Recruit, onboard, schedule, and retain volunteers. |

</details>

<details>
<summary><b>🏥 Healthcare Administration</b> (4)</summary>

| Skill | What it does |
|---|---|
| [Clinic Appointment Scheduling](skills/healthcare-admin/clinic-appointment-scheduling/SKILL.md) | Design booking rules, reminders, and waitlists to reduce missed appointments. |
| [Health Data Privacy](skills/healthcare-admin/health-data-privacy/SKILL.md) | Review how health information is collected, shared, and protected. |
| [Medical Billing Checks](skills/healthcare-admin/medical-billing-checks/SKILL.md) | Check claims for missing fields, inconsistencies, and denial patterns. |
| [Patient Information Materials](skills/healthcare-admin/patient-information-materials/SKILL.md) | Rewrite approved clinical information into plain language for patients. |

</details>

<details>
<summary><b>🌐 Networking & IT Administration</b> (12)</summary>

| Skill | What it does |
|---|---|
| [Cisco IOS Configuration](skills/networking-it/cisco-ios-configuration/SKILL.md) | Plan and review Cisco IOS and IOS XE switch and router configuration with verification and rollback. |
| [Firewall Rule Review](skills/networking-it/firewall-rule-review/SKILL.md) | Audit firewall rules on Fortinet, pfSense, cloud, or other firewalls for exposure and dead entries. |
| [Google Workspace Administration](skills/networking-it/google-workspace-administration/SKILL.md) | Administer Google Workspace users, groups, Drive sharing, and mail authentication. |
| [Microsoft 365 Administration](skills/networking-it/microsoft-365-administration/SKILL.md) | Manage users, licenses, mail, sharing, and security settings in Microsoft 365. |
| [MikroTik RouterOS](skills/networking-it/mikrotik-routeros/SKILL.md) | Configure MikroTik routers for NAT, firewall, DHCP, queues, and VPN. |
| [Network Troubleshooting](skills/networking-it/network-troubleshooting/SKILL.md) | Diagnose connectivity, DNS, DHCP, latency, and packet loss layer by layer. |
| [OSPF and BGP Routing](skills/networking-it/routing-protocols/SKILL.md) | Plan and troubleshoot OSPF and BGP neighbors, advertisements, and route selection. |
| [Virtualization with Proxmox and VMware](skills/networking-it/virtualization-proxmox-vmware/SKILL.md) | Plan virtual machines, storage, networking, snapshots, and backups on hypervisors. |
| [VLAN and IP Network Design](skills/networking-it/vlan-network-design/SKILL.md) | Design subnets, VLANs, and access rules between segments. |
| [VPN and Remote Access](skills/networking-it/vpn-setup/SKILL.md) | Set up site-to-site and remote-access VPNs with WireGuard or IPsec. |
| [Wi-Fi Network Planning](skills/networking-it/wifi-planning/SKILL.md) | Plan access point placement, channels, security, and guest access. |
| [Windows Server and Active Directory](skills/networking-it/windows-server-active-directory/SKILL.md) | Manage users, groups, Group Policy, and domain health safely with PowerShell. |

</details>
<!-- catalog:end -->

## Best on GitHub

Well-known skill projects worth knowing. Star badges are live. These are separate projects: we have **not audited** them, and each has its own licence.

### Official and vendor

| Project | Focus | Stars |
|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's public Agent Skills repository | ![stars](https://img.shields.io/github/stars/anthropics/skills?style=flat) |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Vercel's collection | ![stars](https://img.shields.io/github/stars/vercel-labs/agent-skills?style=flat) |
| [huggingface/skills](https://github.com/huggingface/skills) | Hugging Face ecosystem | ![stars](https://img.shields.io/github/stars/huggingface/skills?style=flat) |
| [cloudflare/skills](https://github.com/cloudflare/skills) | Building on Cloudflare | ![stars](https://img.shields.io/github/stars/cloudflare/skills?style=flat) |
| [microsoft/skills](https://github.com/microsoft/skills) | Microsoft SDKs | ![stars](https://img.shields.io/github/stars/microsoft/skills?style=flat) |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | Supabase | ![stars](https://img.shields.io/github/stars/supabase/agent-skills?style=flat) |
| [stripe/ai](https://github.com/stripe/ai) | Building with Stripe | ![stars](https://img.shields.io/github/stars/stripe/ai?style=flat) |
| [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) | HashiCorp products | ![stars](https://img.shields.io/github/stars/hashicorp/agent-skills?style=flat) |

### Community, by area

| Area | Project | Stars |
|---|---|---|
| Engineering workflow | [obra/superpowers](https://github.com/obra/superpowers) | ![stars](https://img.shields.io/github/stars/obra/superpowers?style=flat) |
| Engineering | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | ![stars](https://img.shields.io/github/stars/addyosmani/agent-skills?style=flat) |
| Ship and QA | [garrytan/gstack](https://github.com/garrytan/gstack) | ![stars](https://img.shields.io/github/stars/garrytan/gstack?style=flat) |
| UI/UX | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ![stars](https://img.shields.io/github/stars/nextlevelbuilder/ui-ux-pro-max-skill?style=flat) |
| Design | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | ![stars](https://img.shields.io/github/stars/pbakaus/impeccable?style=flat) |
| Diagrams | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | ![stars](https://img.shields.io/github/stars/cathrynlavery/diagram-design?style=flat) |
| Blender explainer video | [sunxiayi/make-blender-education-video-skill](https://github.com/sunxiayi/make-blender-education-video-skill) | ![stars](https://img.shields.io/github/stars/sunxiayi/make-blender-education-video-skill?style=flat) |
| Video | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | ![stars](https://img.shields.io/github/stars/heygen-com/hyperframes?style=flat) |
| Marketing and SEO | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | ![stars](https://img.shields.io/github/stars/coreyhaines31/marketingskills?style=flat) |
| Writing | [blader/humanizer](https://github.com/blader/humanizer) | ![stars](https://img.shields.io/github/stars/blader/humanizer?style=flat) |
| Science | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | ![stars](https://img.shields.io/github/stars/K-Dense-AI/scientific-agent-skills?style=flat) |
| Security | [trailofbits/skills](https://github.com/trailofbits/skills) | ![stars](https://img.shields.io/github/stars/trailofbits/skills?style=flat) |
| Game development | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | ![stars](https://img.shields.io/github/stars/gamedev-skills/awesome-gamedev-agent-skills?style=flat) |

### Installable from this marketplace

The Blender video skill above is by [Sun Xiayi](https://github.com/sunxiayi) (MIT). This marketplace installs it from the author's repository at a commit we read; nothing is copied here. It needs Blender, FFmpeg, and Kokoro-82M.

```text
/plugin install blender-education-video@the-best-claude-skills
```

### More directories

- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)
- [BehiSecc/awesome-claude-skills](https://github.com/BehiSecc/awesome-claude-skills)
- [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills)

## Contribute

One good skill is worth more than ten thin ones.

1. Copy the [skill template](docs/skill-template.md).
2. Run `python scripts/build_index.py` and `python scripts/validate.py`.
3. Open a pull request.

See [Contributing](CONTRIBUTING.md), [Skill development](docs/skill-development.md), [Code of Conduct](CODE_OF_CONDUCT.md), and [Security](SECURITY.md).

## Roadmap

- [x] Core skills in 20 categories, plugin marketplace, validation
- [x] Tests that show where a skill changes results ([results so far](docs/evaluation.md))
- [x] More references and examples for popular skills
- [x] Dedicated skills for Figma libraries, motion graphics, full-stack, Salesforce, HubSpot, Tag Manager, AWS, Azure, Google Cloud
- [x] [Searchable catalog page](docs/index.html)
- [x] Publish the catalog with GitHub Pages
- [x] Test triggering with every category installed ([results](docs/evaluation.md#seventh-round-every-category-installed))

The current skills are a first version. If one gives weak advice, [tell us](CONTRIBUTING.md) or fix it.

## Acknowledgments

Built on the open [Agent Skills specification](https://agentskills.io/specification) and the [Claude Code documentation](https://code.claude.com/docs/en/skills). Thanks to the maintainers of the projects listed above and to every contributor.

This is a community project, not affiliated with or endorsed by Anthropic.

## License

[MIT](LICENSE). Linked projects keep their own licences.

---

<div align="center">

**If a skill saved you time, a star helps others find it.**

</div>
