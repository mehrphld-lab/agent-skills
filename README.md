# Agent Skills

This repository contains a curated, domain-organized collection of agent skills.
Each skill is a folder or submodule containing a `SKILL.md` entry point plus any
scripts, references, or assets required by that skill.

## Repository structure

```text
skills/
├── dev/  (185 skills)
├── ai/  (23 skills)
├── design/  (55 skills)
├── docs/  (29 skills)
├── data/  (4 skills)
├── research/  (19 skills)
├── productivity/  (15 skills)
├── meta/  (22 skills)
├── security/  (9 skills)
├── operations/  (10 skills)
```

## Skills index

### dev

| Skill | Description | Path |
|---|---|---|
| algorithmic-art | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic... | `dev/algorithmic-art/SKILL.md` |
| android-clean-architecture | Clean Architecture patterns for Android and Kotlin Multiplatform projects — module structure, dependency rules, UseCases, Repositories, and data layer patterns. Use when structuri... | `dev/android-clean-architecture/SKILL.md` |
| angular-developer | Generates Angular code and provides architectural guidance. Trigger when creating projects, components, or services, or for best practices on reactivity (signals, linkedSignal, re... | `dev/angular-developer/SKILL.md` |
| frontend-design | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't re... | `dev/anthropic-frontend-design/SKILL.md` |
| antislop | "Anti Slop: Rules for AI Coding Agents. Use when a task generates, edits, or reviews UI, web pages, user-facing copy, or code comments. Not for backend, data, infrastructure, or t... | `dev/antislop/SKILL.md` |
| antislop-ui | "UI and visual skill for antislop. Use when building or editing any interface: color, layout, components, motion, and page performance. Load with the core." | `dev/antislop-ui/SKILL.md` |
| api-connector-builder | Build a new API connector or provider by matching the target repo's existing integration pattern exactly. Use when adding one more integration without inventing a second architect... | `dev/api-connector-builder/SKILL.md` |
| api-design | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. Use when designing or... | `dev/api-design/SKILL.md` |
| backend-patterns | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. Use when building or reviewing Node.... | `dev/backend-patterns/SKILL.md` |
| benchmark | Use this skill to measure performance baselines, detect regressions before/after PRs, and compare stack alternatives. | `dev/benchmark/SKILL.md` |
| benchmark-methodology | Use after competitive-platform-analysis has produced a tiered competitor set. Scores each competitor across nine weighted dimensions (positioning, voice, visual craft, offer packa... | `dev/benchmark-methodology/SKILL.md` |
| benchmark-optimization-loop | Use when the user asks to make something faster, try many variants, run recursive optimization, benchmark latency/throughput/cost, or choose the best implementation by repeated me... | `dev/benchmark-optimization-loop/SKILL.md` |
| blender-motion-state-inspection | Use this skill when inspecting Blender characters, rigs, poses, animation retargeting, ground contact, facing direction, or model-vs-motion alignment where screenshots alone are n... | `dev/blender-motion-state-inspection/SKILL.md` |
| blueprint | >- Turn a one-line objective into a step-by-step construction plan for multi-session, multi-agent engineering projects. Each step has a self-contained context brief so a fresh age... | `dev/blueprint/SKILL.md` |
| brand-discovery | >- Use when a brand needs to discover or articulate its identity through structured multi-session interviews. Covers purpose, positioning, audience, personality, voice, narrative,... | `dev/brand-discovery/SKILL.md` |
| brand-voice | Build a source-derived writing style profile from real posts, essays, launch notes, docs, or site copy, then reuse that profile across content, outreach, and social workflows. Use... | `dev/brand-voice/SKILL.md` |
| browser-qa | Use this skill to automate visual testing and UI interaction verification using browser automation after deploying features. | `dev/browser-qa/SKILL.md` |
| bun-runtime | Bun as runtime, package manager, bundler, and test runner. When to choose Bun vs Node, migration notes, and Vercel support. | `dev/bun-runtime/SKILL.md` |
| buzan-mindmap-creator | \| Create source-faithful, high-quality mind maps from books, chapters, articles, PDFs, transcripts, videos, lectures, webpages, or arbitrary text using the authentic Tony Buzan M... | `dev/buzan-mindmap-creator/SKILL.md` |
| canary-watch | Use this skill to monitor and verify a deployed URL after releases — checks HTTP endpoints, SSE streams, static assets, console errors, and performance regressions after deploys,... | `dev/canary-watch/SKILL.md` |
| carrier-relationship-management | > Codified expertise for managing carrier portfolios, negotiating freight rates, tracking carrier performance, allocating freight, and maintaining strategic carrier relationships.... | `dev/carrier-relationship-management/SKILL.md` |
| cisco-ios-patterns | Cisco IOS and IOS-XE review patterns for show commands, config hierarchy, wildcard masks, ACL placement, interface hygiene, and safe change-window verification. Use when reading,... | `dev/cisco-ios-patterns/SKILL.md` |
| ck | Persistent per-project memory for Claude Code. Auto-loads project context on session start, tracks sessions with git activity, and writes to native memory. Commands run determinis... | `dev/ck/SKILL.md` |
| claude-devfleet | Orchestrate multi-agent coding tasks via Claude DevFleet — plan projects, dispatch parallel agents in isolated worktrees, monitor progress, and read structured reports. Use when d... | `dev/claude-devfleet/SKILL.md` |
| click-path-audit | "Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong final sta... | `dev/click-path-audit/SKILL.md` |
| code-tour | Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. Use for onboarding tours, architecture walkthroughs, PR tours, RCA tou... | `dev/code-tour/SKILL.md` |
| codehealth-mcp | Real-time structural Code Health via CodeScene MCP — review before edits, verify score deltas after changes, gate commits and PRs. Use when reviewing code quality, refactoring, ch... | `dev/codehealth-mcp/SKILL.md` |
| coding-standards | Baseline cross-project coding conventions for naming, readability, immutability, and code-quality review. Use detailed frontend or backend skills for framework-specific patterns.... | `dev/coding-standards/SKILL.md` |
| compose-multiplatform-patterns | Compose Multiplatform and Jetpack Compose patterns for KMP projects — state management, navigation, theming, performance, and platform-specific UI. Use when building Compose or Je... | `dev/compose-multiplatform-patterns/SKILL.md` |
| content-hash-cache-pattern | Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. Use when repeated file processing is slo... | `dev/content-hash-cache-pattern/SKILL.md` |
| continuous-learning-v2 | Instinct-based learning system that observes sessions via hooks, creates atomic instincts with confidence scoring, and evolves them into skills/commands/agents. v2.1 adds project-... | `dev/continuous-learning-v2/SKILL.md` |
| contract-first | Use when multiple consumers and providers must evolve an API or event schema without field drift, integration surprises, or one side silently redefining the interface. | `dev/contract-first/SKILL.md` |
| cost-aware-llm-pipeline | Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. Use when LLM spend needs to come down, or when r... | `dev/cost-aware-llm-pipeline/SKILL.md` |
| cost-tracking | Track and report Claude Code token usage, spending, and budgets from the local ECC cost-tracker metrics log. Use when the user asks about costs, spending, usage, tokens, budgets,... | `dev/cost-tracking/SKILL.md` |
| council | Convene a four-voice council for ambiguous decisions, tradeoffs, and go/no-go calls. Use when multiple valid paths exist and you need structured disagreement before choosing. | `dev/council/SKILL.md` |
| council-multi-model | Add one optional external Codex critique after the existing council has produced a decision draft. Use when an ambiguous, high-consequence decision would benefit from a separate m... | `dev/council-multi-model/SKILL.md` |
| counterparty-channel-discipline | Per-channel strict prompts, mention gating, silent observation, and a communication autonomy policy for agents that sit in shared channels with external counterparties. Use when a... | `dev/counterparty-channel-discipline/SKILL.md` |
| cpp-coding-standards | C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). Use when writing, reviewing, or refactoring C++ code to enforce modern, safe, and idiomatic practices. | `dev/cpp-coding-standards/SKILL.md` |
| cpp-testing | Use only when writing/updating/fixing C++ tests, configuring GoogleTest/CTest, diagnosing failing or flaky tests, or adding coverage/sanitizers. | `dev/cpp-testing/SKILL.md` |
| crosspost | Multi-platform content distribution across X, LinkedIn, Threads, and Bluesky. Adapts content per platform using content-engine patterns. Never posts identical content cross-platfo... | `dev/crosspost/SKILL.md` |
| csharp-testing | C# and .NET testing patterns with xUnit, FluentAssertions, mocking, integration tests, and test organization best practices. Use when writing or reviewing xUnit tests, mocks, or i... | `dev/csharp-testing/SKILL.md` |
| customer-billing-ops | Operate customer billing workflows such as subscriptions, refunds, churn triage, billing-portal recovery, and plan analysis using connected billing tools like Stripe. Use when the... | `dev/customer-billing-ops/SKILL.md` |
| customs-trade-compliance | > Codified expertise for customs documentation, tariff classification, duty optimization, restricted party screening, and regulatory compliance across multiple jurisdictions. Info... | `dev/customs-trade-compliance/SKILL.md` |
| dart-flutter-patterns | Production-ready Dart and Flutter patterns covering null safety, immutable state, async composition, widget architecture, popular state management frameworks (BLoC, Riverpod, Prov... | `dev/dart-flutter-patterns/SKILL.md` |
| dashboard-builder | Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. Use when turning metrics into a working dashboard instead of a vanity b... | `dev/dashboard-builder/SKILL.md` |
| data-scraper-agent | Build a fully automated AI-powered data collection agent for any public source — job boards, prices, news, GitHub, sports, anything. Runs on a schedule, enriches data with a free... | `dev/data-scraper-agent/SKILL.md` |
| data-throughput-accelerator | Use when large data ingestion, backfill, export, ETL, warehouse loading, manifest catch-up, or table synchronization needs to become much faster while preserving data correctness. | `dev/data-throughput-accelerator/SKILL.md` |
| database-migrations | Database migration best practices for schema changes, data migrations, rollbacks, and zero-downtime deployments across PostgreSQL, MySQL, and common ORMs (Prisma, Drizzle, Kysely,... | `dev/database-migrations/SKILL.md` |
| deep-research | Multi-source deep research using firecrawl and exa MCPs. Searches the web, synthesizes findings, and delivers cited reports with source attribution. Use when the user wants thorou... | `dev/deep-research/SKILL.md` |
| defi-amm-security | Security checklist for Solidity AMM contracts, liquidity pools, and swap flows. Covers reentrancy, CEI ordering, donation or inflation attacks, oracle manipulation, slippage, admi... | `dev/defi-amm-security/SKILL.md` |
| delivery-gate | Stop hook that blocks Claude from finishing until quality checks pass. Detects rationalization patterns (surface text heuristics), stale learning logs (filesystem mtime), and low... | `dev/delivery-gate/SKILL.md` |
| deployment-patterns | Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. Use when sett... | `dev/deployment-patterns/SKILL.md` |
| design-system | Use this skill to generate or audit design systems, check visual consistency, and review PRs that touch styling. Use when generating or auditing a design system, checking visual c... | `dev/design-system/SKILL.md` |
| dev-team | Simulate a collaborative dev team session where multiple role-based personas (PM, Architect, Developer, QA) respond to the same problem together in one session. Use when designing... | `dev/dev-team/SKILL.md` |
| django-celery | Django + Celery async task patterns — configuration, task design, beat scheduling, retries, canvas workflows, monitoring, and testing. Use when adding background jobs, scheduled t... | `dev/django-celery/SKILL.md` |
| django-patterns | Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. Use when building or reviewing Django a... | `dev/django-patterns/SKILL.md` |
| django-security | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. Use when reviewing... | `dev/django-security/SKILL.md` |
| django-tdd | Django testing strategies with pytest-django, TDD methodology, factory_boy, mocking, coverage, and testing Django REST Framework APIs. Use when writing Django or DRF tests with py... | `dev/django-tdd/SKILL.md` |
| django-verification | "Verification loop for Django projects: migrations, linting, tests with coverage, security scans, and deployment readiness checks before release or PR." | `dev/django-verification/SKILL.md` |
| docker-patterns | Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. Use when crea... | `dev/docker-patterns/SKILL.md` |
| dotnet-patterns | Idiomatic C# and .NET patterns, conventions, dependency injection, async/await, and best practices for building robust, maintainable .NET applications. Use when writing or reviewi... | `dev/dotnet-patterns/SKILL.md` |
| dynamic-workflow-mode | "Design task-local harnesses, eval gates, and reusable skill extraction for Claude dynamic workflow mode and other adaptive agent harnesses. Use when building a task-local harness... | `dev/dynamic-workflow-mode/SKILL.md` |
| e2e-testing | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. Use when writing Playwright tests, structurin... | `dev/e2e-testing/SKILL.md` |
| ecc-tools-cost-audit | Evidence-first ECC Tools burn and billing audit workflow. Use when investigating runaway PR creation, quota bypass, premium-model leakage, duplicate jobs, or GitHub App cost spike... | `dev/ecc-tools-cost-audit/SKILL.md` |
| elevenlabs-audio-tags | Direct Eleven v3 / v4 / v4 Turbo TTS performance with Audio Tags — emotions, delivery, pacing, reactions, accents, SFX, dialogue. Use when writing TTS scripts, enhancing narration... | `dev/elevenlabs-audio-tags/SKILL.md` |
| email-ops | Evidence-first mailbox triage, drafting, send verification, and sent-mail-safe follow-up workflow for ECC. Use when the user wants to organize email, draft or send through the rea... | `dev/email-ops/SKILL.md` |
| fastapi-patterns | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service layers, and test... | `dev/fastapi-patterns/SKILL.md` |
| flutter-dart-code-review | Library-agnostic Flutter/Dart code review checklist covering widget best practices, state management patterns (BLoC, Riverpod, Provider, GetX, MobX, Signals), Dart idioms, perform... | `dev/flutter-dart-code-review/SKILL.md` |
| foundation-models-on-device | Apple FoundationModels framework for on-device LLM — text generation, guided generation with @Generable, tool calling, and snapshot streaming in iOS 26+. Use when adding on-device... | `dev/foundation-models-on-device/SKILL.md` |
| frontend-a11y | > Accessibility patterns for React and Next.js — semantic HTML, ARIA attributes, form labeling, keyboard navigation, focus management, and screen reader support. Use when building... | `dev/frontend-a11y/SKILL.md` |
| frontend-design | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't re... | `dev/frontend-design/SKILL.md` |
| frontend-design-direction | Set an ECC-specific frontend design direction for production UI work. Use when building or improving websites, dashboards, applications, components, landing pages, visual tools, o... | `dev/frontend-design-direction/SKILL.md` |
| frontend-patterns | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. Use when building or reviewing React or Next.js components, st... | `dev/frontend-patterns/SKILL.md` |
| frontend-slides | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX to web, or c... | `dev/frontend-slides/SKILL.md` |
| fsharp-testing | F# testing patterns with xUnit, FsUnit, Unquote, FsCheck property-based testing, integration tests, and test organization best practices. Use when writing F# tests with xUnit, FsU... | `dev/fsharp-testing/SKILL.md` |
| gan-style-harness | "GAN-inspired Generator-Evaluator agent harness for building high-quality applications autonomously. Based on Anthropic's March 2026 harness design paper. Use when a feature shoul... | `dev/gan-style-harness/SKILL.md` |
| general-debug | Systematic logic error isolation. | `dev/general-debug/SKILL.md` |
| general-syntax | Basic syntax error resolution. | `dev/general-syntax/SKILL.md` |
| generating-python-installer | "Commercial-grade Python installer expert for Windows: Nuitka extreme compilation, dist slimming, DLL footprint analysis, and Inno Setup packaging to ship the smallest, fastest in... | `dev/generating-python-installer/SKILL.md` |
| git-history-polish | Analyze git commit diffs, rewrite commit messages into standardized English Conventional Commits with conditional author prefixes, verify zero code drift, force-push the rewritten... | `dev/git-history-polish/SKILL.md` |
| git-workflow | Git workflow patterns including branching strategies, commit conventions, merge vs rebase, conflict resolution, and collaborative development best practices for teams of all sizes... | `dev/git-workflow/SKILL.md` |
| github-ops | GitHub repository operations, automation, and management. Issue triage, PR management, CI/CD operations, release management, and security monitoring using the gh CLI. Use when the... | `dev/github-ops/SKILL.md` |
| golang-patterns | Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. Use when writing or reviewing Go code and idiomatic struct... | `dev/golang-patterns/SKILL.md` |
| golang-testing | Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. Use when writing Go tests... | `dev/golang-testing/SKILL.md` |
| google-workspace-ops | Operate across Google Drive, Docs, Sheets, and Slides as one workflow surface for plans, trackers, decks, and shared documents. Use when the user needs to find, summarize, edit, m... | `dev/google-workspace-ops/SKILL.md` |
| growth-log | "Use after a complex task, failure, or when reviewing what was learned. Teaches how to write growth logs that extract reusable patterns — not diary entries." | `dev/growth-log/SKILL.md` |
| healthcare-cdss-patterns | Clinical Decision Support System (CDSS) development patterns. Drug interaction checking, dose validation, clinical scoring (NEWS2, qSOFA), alert severity classification, and integ... | `dev/healthcare-cdss-patterns/SKILL.md` |
| healthcare-emr-patterns | EMR/EHR development patterns for healthcare applications. Clinical safety, encounter workflows, prescription generation, clinical decision support integration, and accessibility-f... | `dev/healthcare-emr-patterns/SKILL.md` |
| healthcare-eval-harness | Patient safety evaluation harness for healthcare application deployments. Automated test suites for CDSS accuracy, PHI exposure, clinical workflow integrity, and integration compl... | `dev/healthcare-eval-harness/SKILL.md` |
| healthcare-phi-compliance | Protected Health Information (PHI) and Personally Identifiable Information (PII) compliance patterns for healthcare applications. Covers data classification, access control, audit... | `dev/healthcare-phi-compliance/SKILL.md` |
| hermes-imports | Convert local Hermes operator workflows into sanitized ECC skills and release-pack artifacts. Use when preparing a Hermes workflow for public ECC reuse without leaking private wor... | `dev/hermes-imports/SKILL.md` |
| hexagonal-architecture | Design, implement, and refactor Ports & Adapters systems with clear domain boundaries, dependency inversion, and testable use-case orchestration across TypeScript, Java, Kotlin, a... | `dev/hexagonal-architecture/SKILL.md` |
| hipaa-compliance | HIPAA-specific entrypoint for healthcare privacy and security work. Use when a task is explicitly framed around HIPAA, PHI handling, covered entities, BAAs, breach posture, or US... | `dev/hipaa-compliance/SKILL.md` |
| homelab-network-readiness | Readiness checklist for homelab VLAN segmentation, local DNS filtering, and WireGuard-style remote access before changing router, firewall, DHCP, or VPN configuration. | `dev/homelab-network-readiness/SKILL.md` |
| homelab-network-setup | Practical home and homelab network planning for gateways, switches, access points, IP ranges, DHCP reservations, DNS, cabling, and common beginner mistakes. Use when planning or f... | `dev/homelab-network-setup/SKILL.md` |
| homelab-pihole-dns | Pi-hole installation, blocklist management, DNS-over-HTTPS setup, DHCP integration, local DNS records, and troubleshooting broken DNS resolution on a home network. Use when the ta... | `dev/homelab-pihole-dns/SKILL.md` |
| homelab-vlan-segmentation | Segmenting home networks into VLANs for IoT, guest, trusted, and server traffic using UniFi, pfSense/OPNsense, and MikroTik — including switch trunk config, firewall rules, and wi... | `dev/homelab-vlan-segmentation/SKILL.md` |
| homelab-wireguard-vpn | WireGuard VPN server setup, peer configuration, key generation, split tunneling vs full tunnel routing, and remote access to a home network from mobile and laptop clients. Use whe... | `dev/homelab-wireguard-vpn/SKILL.md` |
| hookify-rules | This skill should be used when the user asks to create a hookify rule, write a hook rule, configure hookify, add a hookify rule, or needs guidance on hookify rule syntax and patte... | `dev/hookify-rules/SKILL.md` |
| human-writing-editor | Edit English or Persian drafts for natural, credible, audience-appropriate writing while preserving meaning, evidence, and uncertainty. Use for blog posts, technical documentation... | `dev/human-writing-editor/SKILL.md` |
| impeccable | "Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a fronten... | `dev/impeccable/SKILL.md` |
| ios-icon-gen | Generate iOS app icons as PNG imagesets for Xcode asset catalogs from SF Symbols (5000+ Apple-native) or Iconify API (275k+ open source icons from 200+ collections). Use when gene... | `dev/ios-icon-gen/SKILL.md` |
| java-coding-standards | "Java coding standards for Spring Boot and Quarkus services: naming, immutability, Optional usage, streams, exceptions, generics, CDI, reactive patterns, and project layout. Autom... | `dev/java-coding-standards/SKILL.md` |
| jira-integration | Use this skill when retrieving Jira tickets, analyzing requirements, updating ticket status, adding comments, or transitioning issues. Provides Jira API patterns via MCP or direct... | `dev/jira-integration/SKILL.md` |
| jpa-patterns | JPA/Hibernate patterns for entity design, relationships, query optimization, transactions, auditing, indexing, pagination, and pooling in Spring Boot. Use when designing JPA entit... | `dev/jpa-patterns/SKILL.md` |
| knowledge-ops | Knowledge base management, ingestion, sync, and retrieval across multiple storage layers (local files, MCP memory, vector stores, Git repos). Use when the user wants to save, orga... | `dev/knowledge-ops/SKILL.md` |
| kotlin-coroutines-flows | Kotlin Coroutines and Flow patterns for Android and KMP — structured concurrency, Flow operators, StateFlow, error handling, and testing. Use when writing coroutines or Flow code... | `dev/kotlin-coroutines-flows/SKILL.md` |
| kotlin-exposed-patterns | JetBrains Exposed ORM patterns including DSL queries, DAO pattern, transactions, HikariCP connection pooling, Flyway migrations, and repository pattern. Use when working with the... | `dev/kotlin-exposed-patterns/SKILL.md` |
| kotlin-ktor-patterns | Ktor server patterns including routing DSL, plugins, authentication, Koin DI, kotlinx.serialization, WebSockets, and testApplication testing. Use when building a Ktor server — rou... | `dev/kotlin-ktor-patterns/SKILL.md` |
| kotlin-patterns | Idiomatic Kotlin patterns, best practices, and conventions for building robust, efficient, and maintainable Kotlin applications with coroutines, null safety, and DSL builders. Use... | `dev/kotlin-patterns/SKILL.md` |
| kotlin-testing | Kotlin testing patterns with Kotest, MockK, coroutine testing, property-based testing, and Kover coverage. Follows TDD methodology with idiomatic Kotlin practices. Use when writin... | `dev/kotlin-testing/SKILL.md` |
| kubernetes-patterns | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl debugging for production-grade deployments. Use when writing o... | `dev/kubernetes-patterns/SKILL.md` |
| laravel-patterns | Laravel architecture patterns, routing/controllers, Eloquent ORM, service layers, queues, events, caching, and API resources for production apps. Use when building or reviewing La... | `dev/laravel-patterns/SKILL.md` |
| laravel-plugin-discovery | Discover and evaluate Laravel packages via LaraPlugins.io MCP. Use when the user wants to find plugins, check package health, or assess Laravel/PHP compatibility. | `dev/laravel-plugin-discovery/SKILL.md` |
| laravel-security | Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. Use when reviewing Lara... | `dev/laravel-security/SKILL.md` |
| laravel-tdd | Laravel testing strategies with PHPUnit, Pest, model factories, HTTP tests, Sanctum authentication testing, mocking, and coverage. Use when writing Laravel tests with PHPUnit or P... | `dev/laravel-tdd/SKILL.md` |
| laravel-verification | "Verification loop for Laravel projects: env checks, linting, static analysis, tests with coverage, security scans, and deployment readiness. Use when verifying a Laravel project... | `dev/laravel-verification/SKILL.md` |
| latency-critical-systems | Use for latency-sensitive systems such as realtime dashboards, market data, streaming agents, execution gateways, queues, caches, or HFT-like infrastructure where freshness and p9... | `dev/latency-critical-systems/SKILL.md` |
| lint-hunter | Debugging compiler errors and tracing lifetimes. | `dev/lint-hunter/SKILL.md` |
| llm-trading-agent-security | Security patterns for autonomous trading agents with wallet or transaction authority. Covers prompt injection, spend limits, pre-send simulation, circuit breakers, MEV protection,... | `dev/llm-trading-agent-security/SKILL.md` |
| logistics-exception-management | > Codified expertise for handling freight exceptions, shipment delays, damages, losses, and carrier disputes. Informed by logistics professionals with 15+ years operational experi... | `dev/logistics-exception-management/SKILL.md` |
| loop-design-check | "Design a goal-oriented agent loop, and review it for the ways loops go wrong — spinning and burning tokens, Goodhart-gaming the verifier, or running a wrong answer to completion.... | `dev/loop-design-check/SKILL.md` |
| mcp-server-patterns | Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. Use when buildi... | `dev/mcp-server-patterns/SKILL.md` |
| mysql-patterns | MySQL and MariaDB schema, query, indexing, transaction, replication, and connection-pool patterns for production backends. Use when designing MySQL or MariaDB schemas and indexes,... | `dev/mysql-patterns/SKILL.md` |
| nestjs-patterns | NestJS architecture patterns for modules, controllers, providers, DTO validation, guards, interceptors, config, and production-grade TypeScript backends. Use when building or revi... | `dev/nestjs-patterns/SKILL.md` |
| netmiko-ssh-automation | Safe Python Netmiko patterns for read-only collection, bounded batch SSH, TextFSM parsing, guarded config changes, timeouts, and network automation error handling. Use when automa... | `dev/netmiko-ssh-automation/SKILL.md` |
| network-bgp-diagnostics | Diagnostics-only BGP troubleshooting patterns for neighbor state, route exchange, prefix policy, AS path inspection, and safe evidence collection. Use when a BGP neighbor is down,... | `dev/network-bgp-diagnostics/SKILL.md` |
| network-config-validation | Pre-deployment checks for router and switch configuration, including dangerous commands, duplicate addresses, subnet overlaps, stale references, management-plane risk, and IOS-sty... | `dev/network-config-validation/SKILL.md` |
| network-interface-health | Diagnose interface errors, drops, CRCs, duplex mismatches, flapping, speed negotiation issues, and counter trends on routers, switches, and Linux hosts. Use when an interface show... | `dev/network-interface-health/SKILL.md` |
| nextjs-turbopack | Next.js 16+ and Turbopack — incremental bundling, FS caching, dev speed, and when to use Turbopack vs webpack. | `dev/nextjs-turbopack/SKILL.md` |
| nodejs-keccak256 | Prevent Ethereum hashing bugs in JavaScript and TypeScript. Node's sha3-256 is NIST SHA3, not Ethereum Keccak-256, and silently breaks selectors, signatures, storage slots, and ad... | `dev/nodejs-keccak256/SKILL.md` |
| nuxt4-patterns | Nuxt 4 app patterns for hydration safety, performance, route rules, lazy loading, and SSR-safe data fetching with useFetch and useAsyncData. Use when building or reviewing a Nuxt... | `dev/nuxt4-patterns/SKILL.md` |
| opensource-pipeline | "Open-source pipeline: fork, sanitize, and package private projects for safe public release. Chains 3 agents (forker, sanitizer, packager). Triggers: '/opensource', 'open source t... | `dev/opensource-pipeline/SKILL.md` |
| orch-fix-defect | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating each phase to the matching ECC agent. Use when existin... | `dev/orch-fix-defect/SKILL.md` |
| orch-refine-code | Orchestrate a behavior-preserving refactor — confirm tests are green, restructure without changing behavior, keep tests green, review, and gated commit. Use when the structure sho... | `dev/orch-refine-code/SKILL.md` |
| perl-patterns | Modern Perl 5.36+ idioms, best practices, and conventions for building robust, maintainable Perl applications. Use when writing or reviewing modern Perl 5.36+ code. | `dev/perl-patterns/SKILL.md` |
| perl-testing | Perl testing patterns using Test2::V0, Test::More, prove runner, mocking, coverage with Devel::Cover, and TDD methodology. Use when writing Perl tests with Test2::V0 or Test::More... | `dev/perl-testing/SKILL.md` |
| pest-specialist | Generating PEG parsers with pest. | `dev/pest-specialist/SKILL.md` |
| plankton-code-quality | "Write-time code quality enforcement using Plankton — auto-formatting, linting, and Claude-powered fixes on every file edit via hooks. Use when setting up write-time formatting, l... | `dev/plankton-code-quality/SKILL.md` |
| postgres-patterns | PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. Use when designing PostgreSQL schemas, indexes, or RL... | `dev/postgres-patterns/SKILL.md` |
| prediction-market-oracle-research | Research prediction markets as data sources or oracle signals for products, agents, dashboards, and corporate decision intelligence. Use for source-grounded analysis of market-imp... | `dev/prediction-market-oracle-research/SKILL.md` |
| prediction-market-risk-review | Review prediction-market, basket, oracle, and trading-agent workflows for compliance, safety, data-quality, privacy, and execution risk. Use before any workflow handles venue auth... | `dev/prediction-market-risk-review/SKILL.md` |
| prisma-patterns | Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transac... | `dev/prisma-patterns/SKILL.md` |
| product-capability | Translate PRD intent, roadmap asks, or product discussions into an implementation-ready capability plan that exposes constraints, invariants, interfaces, and unresolved decisions... | `dev/product-capability/SKILL.md` |
| product-lens | Use this skill to validate the "why" before building, run product diagnostics, and pressure-test product direction before the request becomes an implementation contract. | `dev/product-lens/SKILL.md` |
| python-patterns | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. Use when writing or reviewing Python code an... | `dev/python-patterns/SKILL.md` |
| python-testing | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use when writing pytest tests — fixtures, mocks, parametriz... | `dev/python-testing/SKILL.md` |
| quarkus-patterns | Quarkus 3.x LTS architecture patterns with Camel for messaging, RESTful API design, CDI services, data access with Panache, and async processing. Use for Java Quarkus backend work... | `dev/quarkus-patterns/SKILL.md` |
| quarkus-tdd | Test-driven development for Quarkus 3.x LTS using JUnit 5, Mockito, REST Assured, Camel testing, and JaCoCo. Use when adding features, fixing bugs, or refactoring event-driven ser... | `dev/quarkus-tdd/SKILL.md` |
| quarkus-verification | "Verification loop for Quarkus projects: build, static analysis, tests with coverage, security scans, native compilation, and diff review before release or PR." | `dev/quarkus-verification/SKILL.md` |
| rails-patterns | Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects, idiomatic Active... | `dev/rails-patterns/SKILL.md` |
| react-native-patterns | React Native and Expo app patterns — Expo Router navigation, state separation (server/client/route/form), TanStack Query data fetching with Zod, performant lists, NativeWind/Style... | `dev/react-native-patterns/SKILL.md` |
| react-patterns | React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision trees, and... | `dev/react-patterns/SKILL.md` |
| react-performance | React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). Organizes 70+ rules acros... | `dev/react-performance/SKILL.md` |
| react-testing | React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and... | `dev/react-testing/SKILL.md` |
| redis-patterns | Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. Use when adding caching, a dis... | `dev/redis-patterns/SKILL.md` |
| ron-specialist | Managing configuration and serialization. | `dev/ron-specialist/SKILL.md` |
| rust-core | Implementing idiomatic, safe, and performant Rust code. | `dev/rust-core/SKILL.md` |
| rust-patterns | Idiomatic Rust patterns, ownership, error handling, traits, concurrency, and best practices for building safe, performant applications. Use when writing or reviewing Rust code and... | `dev/rust-patterns/SKILL.md` |
| rust-testing | Rust testing patterns including unit tests, integration tests, async testing, property-based testing, mocking, and coverage. Follows TDD methodology. Use when writing Rust tests —... | `dev/rust-testing/SKILL.md` |
| safety-guard | Use this skill to prevent destructive operations when working on production systems or running agents autonomously. | `dev/safety-guard/SKILL.md` |
| santa-method | "Multi-agent adversarial verification with convergence loop. Two independent review agents must both pass before output ships. Use when output must clear two independent adversari... | `dev/santa-method/SKILL.md` |
| springboot-patterns | Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. Use when building... | `dev/springboot-patterns/SKILL.md` |
| springboot-tdd | Test-driven development for Spring Boot using JUnit 5, Mockito, MockMvc, Testcontainers, and JaCoCo. Use when adding features, fixing bugs, or refactoring. | `dev/springboot-tdd/SKILL.md` |
| springboot-verification | "Verification loop for Spring Boot projects: build, static analysis, tests with coverage, security scans, and diff review before release or PR." | `dev/springboot-verification/SKILL.md` |
| swift-actor-persistence | Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. Use when persisting data in Swift and a data race... | `dev/swift-actor-persistence/SKILL.md` |
| swift-concurrency-6-2 | Swift 6.2 Approachable Concurrency — single-threaded by default, @concurrent for explicit background offloading, isolated conformances for main actor types. Use when adopting Swif... | `dev/swift-concurrency-6-2/SKILL.md` |
| swift-protocol-di-testing | Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. Use when Swift code needs tes... | `dev/swift-protocol-di-testing/SKILL.md` |
| swiftui-patterns | SwiftUI architecture patterns, state management with @Observable, view composition, navigation, performance optimization, and modern iOS/macOS UI best practices. Use when building... | `dev/swiftui-patterns/SKILL.md` |
| tdd-workflow | Use this skill when writing new features, fixing bugs, or refactoring code. Enforces test-driven development with 80%+ coverage including unit, integration, and E2E tests. | `dev/tdd-workflow/SKILL.md` |
| team-agent-orchestration | "Run team-based orchestration for agent squads using work items, ownership, agent Kanban, merge gates, and control pane handoffs. Use when coordinating an agent squad with work it... | `dev/team-agent-orchestration/SKILL.md` |
| team-builder | Interactive agent picker for composing and dispatching parallel teams. Use when composing and dispatching a parallel team of agents for a task. | `dev/team-builder/SKILL.md` |
| terminal-opener | Open an executable and its argument array in a visible terminal window through a reusable, shell-free launch plan with dry-run, JSON, capability detection, detached fallback, and... | `dev/terminal-opener/SKILL.md` |
| terminal-ops | Evidence-first repo execution workflow for ECC. Use when the user wants a command run, a repo checked, a CI failure debugged, or a narrow fix pushed with exact proof of what was e... | `dev/terminal-ops/SKILL.md` |
| tinystruct-patterns | Expert guidance for developing with the tinystruct Java framework. Use when working on the tinystruct codebase or any project built on tinystruct — including creating Application... | `dev/tinystruct-patterns/SKILL.md` |
| token-budget-advisor | >- Offers the user an informed choice about how much response depth to consume before answering. Use this skill when the user explicitly wants to control response length, depth, o... | `dev/token-budget-advisor/SKILL.md` |
| ui-demo | Record polished UI demo videos using Playwright. Use when the user asks to create a demo, walkthrough, screen recording, or tutorial video of a web application. Produces WebM vide... | `dev/ui-demo/SKILL.md` |
| ui-to-vue | Use when the user has UI screenshots or design exports that need batch conversion into Vue 3 components, especially with Vant, Element Plus, or Ant Design Vue. | `dev/ui-to-vue/SKILL.md` |
| uncloud | Use when managing an Uncloud cluster — deploying services, configuring Caddy ingress, adding static proxy routes for non-cluster devices, publishing ports, scaling, inspecting log... | `dev/uncloud/SKILL.md` |
| unified-memory | Share durable, inspectable context and handoffs between Claude, Codex, Hermes, Cursor, OpenCode, and other agents through the local ECC Memory Vault. Use when an agent must save w... | `dev/unified-memory/SKILL.md` |
| unified-notifications-ops | Operate notifications as one ECC-native workflow across GitHub, Linear, desktop alerts, hooks, and connected communication surfaces. Use when the real problem is alert routing, de... | `dev/unified-notifications-ops/SKILL.md` |
| verification-loop | "A comprehensive verification system for Claude Code sessions. Use when verifying a Claude Code session's work before claiming it is complete." | `dev/verification-loop/SKILL.md` |
| vite-patterns | Vite build tool patterns including config, plugins, HMR, env variables, proxy setup, SSR, library mode, dependency pre-bundling, and build optimization. Activate when working with... | `dev/vite-patterns/SKILL.md` |
| vue-patterns | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. Activates for Vue, Nuxt... | `dev/vue-patterns/SKILL.md` |
| windows-desktop-e2e | E2E testing for Windows native desktop apps (WPF, WinForms, Win32/MFC, Qt) using pywinauto and Windows UI Automation. Use when writing E2E tests for a Windows native desktop app w... | `dev/windows-desktop-e2e/SKILL.md` |

### ai

| Skill | Description | Path |
|---|---|---|
| agent-payment-x402 | Add x402 payment execution to AI agents with per-task budgets, spending controls, and non-custodial wallets. Supports Base through agentwallet-sdk and X Layer through OKX Payments... | `ai/agent-payment-x402/SKILL.md` |
| agentic-engineering | Operate as an agentic engineer using eval-first execution, decomposition, and cost-aware model routing. Use when planning or executing engineering work that agents will carry out... | `ai/agentic-engineering/SKILL.md` |
| ai-first-engineering | Engineering operating model for teams where AI agents generate a large share of implementation output. Use when setting team process, review gates, or ownership rules for a codeba... | `ai/ai-first-engineering/SKILL.md` |
| ai-regression-testing | Regression testing strategies for AI-assisted development. Sandbox-mode API testing without database dependencies, automated bug-check workflows, and patterns to catch AI blind sp... | `ai/ai-regression-testing/SKILL.md` |
| continuous-agent-loop | Patterns for continuous autonomous agent loops with quality gates, evals, and recovery controls. Use when running an agent loop that must self-check, gate on evals, and recover fr... | `ai/continuous-agent-loop/SKILL.md` |
| continuous-learning | "[DEPRECATED - use continuous-learning-v2] Legacy v1 stop-hook skill extractor. v2 is a strict superset with instinct-based, project-scoped, hook-reliable learning. Do not invoke... | `ai/continuous-learning/SKILL.md` |
| energy-procurement | > Codified expertise for electricity and gas procurement, tariff optimization, demand charge management, renewable PPA evaluation, and multi-facility energy cost management. Infor... | `ai/energy-procurement/SKILL.md` |
| enterprise-agent-ops | Operate long-lived agent workloads with observability, security boundaries, and lifecycle management. Use when running long-lived agent workloads that need observability, security... | `ai/enterprise-agent-ops/SKILL.md` |
| eval-harness | Formal evaluation framework for Claude Code sessions implementing eval-driven development (EDD) principles. Use when a Claude Code workflow needs a formal eval before it is truste... | `ai/eval-harness/SKILL.md` |
| inherit-legacy-style | Legacy-project style inheritance skill. Use when the user types /inherit-legacy-style, or when onboarding an AI coding agent onto a hand-written legacy project and you need to pre... | `ai/inherit-legacy-style/SKILL.md` |
| ito-inference | Inspect the availability of model serving on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed serving manifest.... | `ai/ito-inference/SKILL.md` |
| ito-training | Inspect the availability of ML training on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed training manifest. U... | `ai/ito-training/SKILL.md` |
| ml-adoption-playbook | End-to-end methodology for AI agents and software engineers to add machine learning algorithms to existing non-ML codebases. Covers problem framing, data readiness, architectural... | `ai/ml-adoption-playbook/SKILL.md` |
| mle-workflow | Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment, monitoring, and rollback. Use when building, reviewing, o... | `ai/mle-workflow/SKILL.md` |
| nanoclaw-repl | Operate and extend NanoClaw v2, ECC's zero-dependency session-aware REPL built on claude -p. Use when operating or extending the NanoClaw REPL. | `ai/nanoclaw-repl/SKILL.md` |
| openclaw-persona-forge | "为 OpenClaw AI Agent 锻造完整的龙虾灵魂方案。根据用户偏好或随机抽卡， 输出身份定位、灵魂描述(SOUL.md)、角色化底线规则、名字和头像生图提示词。 如当前环境提供已审核的生图 skill，可自动生成统一风格头像图片。 当用户需要创建、设计或定制 OpenClaw 龙虾灵魂时使用。 不适用于：微调已有 SOUL.md、非 OpenC... | `ai/openclaw-persona-forge/SKILL.md` |
| prompt-optimizer | >- Analyze raw prompts, identify intent and gaps, match ECC components (skills/commands/agents/hooks), and output a ready-to-paste optimized prompt. Advisory role only — never exe... | `ai/prompt-optimizer/SKILL.md` |
| pytorch-patterns | PyTorch deep learning patterns and best practices for building robust, efficient, and reproducible training pipelines, model architectures, and data loading. Use when writing or r... | `ai/pytorch-patterns/SKILL.md` |
| ralphinho-rfc-pipeline | RFC-driven multi-agent DAG execution pattern with quality gates, merge queues, and work unit orchestration. Use when running RFC-driven multi-agent execution with quality gates an... | `ai/ralphinho-rfc-pipeline/SKILL.md` |
| recsys-pipeline-architect | Design composable recommendation, ranking, and feed pipelines using the six-stage Source→Hydrator→Filter→Scorer→Selector→SideEffect framework popularized by xAI's open-sourced For... | `ai/recsys-pipeline-architect/SKILL.md` |
| regex-vs-llm-structured-text | Decision framework for choosing between regex and LLM when parsing structured text — start with regex, add LLM only for low-confidence edge cases. | `ai/regex-vs-llm-structured-text/SKILL.md` |
| router | Analyzing user intent and delegating tasks. | `ai/router/SKILL.md` |
| supermind | Generate a premium Persian SuperMind Masterclass (5 phases — masterclass, workbook, mind map, marketing hook, UI guide) from a psychology, neuroscience, or self-help book title or... | `ai/supermind/SKILL.md` |

### design

| Skill | Description | Path |
|---|---|---|
| image-logo-icons | "Generate structured image prompts for brand visuals: logos, UI icons, favicons/PWA icons, featured blog images, and Open Graph social cards. Use when users ask to design or itera... | `design/ai-ui-design-skills/skills/image-logo-icons/SKILL.md` |
| saas-product-ui-system | Canonical SaaS product UI skill for designing, reviewing, or implementing calm, premium, production-ready interfaces across dashboards, settings, admin/runtime screens, editors, b... | `design/ai-ui-design-skills/skills/saas-product-ui-system/SKILL.md` |
| saas-ui-ux-designer-skill-typography-flex | Typography-first SaaS UI/UX workflow for internal product screens and components. Use when designing or refactoring dashboards, settings pages, editors, builders, tables, or modal... | `design/ai-ui-design-skills/skills/saas-ui-ux-designer-skill-typography-flex/SKILL.md` |
| saas-ui-ux-designer-with-flex | Full-system SaaS UI/UX design workflow for product interfaces that should feel premium, calm, structured, responsive, and production-ready. Use when designing or refactoring dashb... | `design/ai-ui-design-skills/skills/saas-ui-ux-designer-with-flex/SKILL.md` |
| ui-ux-design-system | Premium neutral-first UI/UX design system and frontend workflow for product interfaces. Use when designing or reviewing pages, components, dashboards, settings screens, editors, f... | `design/ai-ui-design-skills/skills/ui-ux-design-system/SKILL.md` |
| antislop-code | "Code comment hygiene for AI coding agents: remove generic AI-slop comments, keep the valuable ones, never touch the code. Load with the core." | `design/antislop-code/SKILL.md` |
| antislop-human | "Human and accessibility skill for antislop. Contrast, keyboard, focus, states, and interaction affordances for real people. Includes the contrast checker. Load with the core." | `design/antislop-human/SKILL.md` |
| antislop-layoutmobile | "Mobile layout skill for antislop. Use for layouts that reflow across screen sizes, phone to desktop: grids, overflow, tap targets. Load with the core." | `design/antislop-layoutmobile/SKILL.md` |
| antislop-pixel | "Reproduce a web UI 1:1 (Reference Website) or extract a measured Design System spec (design.md) from Screenshots (single or multi-state), Live Links, or Screen Recordings. Runs S... | `design/antislop-pixel/SKILL.md` |
| autonomous-loops | "Patterns and architectures for autonomous Claude Code loops — from simple sequential pipelines to RFC-driven multi-agent DAG systems. Retained for compatibility only: when new au... | `design/autonomous-loops/SKILL.md` |
| codebase-onboarding | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions, and a starter CLAUDE.md. Use when joining a new pro... | `design/codebase-onboarding/SKILL.md` |
| configure-ecc | Guide ECC installation, update, or reconfiguration from inside Claude Code, Codex, or Kimi while respecting each harness's real plugin, scope, and hook capabilities. | `design/configure-ecc/SKILL.md` |
| dmux-workflows | Multi-agent orchestration using dmux (tmux pane manager for AI agents). Patterns for parallel agent workflows across Claude Code, Codex, OpenCode, and other harnesses. Use when ru... | `design/dmux-workflows/SKILL.md` |
| ecc-recipes | "Map a described workflow to the right ECC command-GROUP with run-order and stop condition, and browse all command-group recipe families. Adds a family-grouping + run-order + when... | `design/ecc-recipes/SKILL.md` |
| animate | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, w... | `design/emilkowalski/skills/animate/SKILL.md` |
| animate-expo | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties... | `design/emilkowalski/skills/animate-expo/SKILL.md` |
| animation-vocabulary | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the iOS rubber-b... | `design/emilkowalski/skills/animation-vocabulary/SKILL.md` |
| apple-design | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet inte... | `design/emilkowalski/skills/apple-design/SKILL.md` |
| ask-sonner | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting toasts, st... | `design/emilkowalski/skills/ask-sonner/SKILL.md` |
| emil-design-eng | This skill encodes Emil Kowalski's philosophy on UI polish, component design, animation decisions, and the invisible details that make software feel great. | `design/emilkowalski/skills/emil-design-eng/SKILL.md` |
| find-animation-opportunities | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. Read-only; it proposes motion with exact values, it does not implement it.... | `design/emilkowalski/skills/find-animation-opportunities/SKILL.md` |
| improve-animations | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper mod... | `design/emilkowalski/skills/improve-animations/SKILL.md` |
| pick-ui-library | Pick the right library for a given frontend task from a curated, opinionated list — numbers, OTP inputs, charts, command menus, virtualization, drag and drop, toasts, state, styli... | `design/emilkowalski/skills/pick-ui-library/SKILL.md` |
| prototype | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. Onl... | `design/emilkowalski/skills/prototype/SKILL.md` |
| review-animations | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. | `design/emilkowalski/skills/review-animations/SKILL.md` |
| write-swift | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protoc... | `design/emilkowalski/skills/write-swift/SKILL.md` |
| fal-ai-media | Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-video (Seedance, Kling, Veo 3), text-to-speech (CSM-1B), and v... | `design/fal-ai-media/SKILL.md` |
| gsap-core | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user... | `design/gsap-core/SKILL.md` |
| gsap-frameworks | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, Sve... | `design/gsap-frameworks/SKILL.md` |
| gsap-performance | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks a... | `design/gsap-performance/SKILL.md` |
| gsap-plugins | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEa... | `design/gsap-plugins/SKILL.md` |
| gsap-react | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or clea... | `design/gsap-react/SKILL.md` |
| gsap-scrolltrigger | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or... | `design/gsap-scrolltrigger/SKILL.md` |
| gsap-core | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user... | `design/gsap-skills/gsap-core/SKILL.md` |
| gsap-frameworks | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, Sve... | `design/gsap-skills/gsap-frameworks/SKILL.md` |
| gsap-performance | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks a... | `design/gsap-skills/gsap-performance/SKILL.md` |
| gsap-plugins | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEa... | `design/gsap-skills/gsap-plugins/SKILL.md` |
| gsap-react | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or clea... | `design/gsap-skills/gsap-react/SKILL.md` |
| gsap-scrolltrigger | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or... | `design/gsap-skills/gsap-scrolltrigger/SKILL.md` |
| gsap-timeline | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about a... | `design/gsap-skills/gsap-timeline/SKILL.md` |
| gsap-utils | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random,... | `design/gsap-skills/gsap-utils/SKILL.md` |
| gsap-timeline | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about a... | `design/gsap-timeline/SKILL.md` |
| gsap-utils | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random,... | `design/gsap-utils/SKILL.md` |
| liquid-glass-design | iOS 26 Liquid Glass design system — dynamic glass material with blur, reflection, and interactive morphing for SwiftUI, UIKit, and WidgetKit. Use when building iOS 26 Liquid Glass... | `design/liquid-glass-design/SKILL.md` |
| manim-video | Build reusable Manim explainers for technical concepts, graphs, system diagrams, and product walkthroughs, then hand off to the wider ECC video stack if needed. Use when the user... | `design/manim-video/SKILL.md` |
| motion-advanced | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API... | `design/motion-advanced/SKILL.md` |
| motion-foundations | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. Foundation layer — all other... | `design/motion-foundations/SKILL.md` |
| motion-patterns | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens... | `design/motion-patterns/SKILL.md` |
| orch-add-feature | Orchestrate building a brand-new feature end to end — research, plan, TDD implementation, review, and gated commit — by delegating each phase to the matching ECC agent. Use when a... | `design/orch-add-feature/SKILL.md` |
| remotion-video-creation | Best practices for Remotion - Video creation in React. 29 domain-specific rules covering 3D, animations, audio, captions, charts, transitions, and more. Use when building video in... | `design/remotion-video-creation/SKILL.md` |
| taste | A creative-direction (taste) layer for music videos and short-form edits in the angelcore / cloud-trance / hyperpop visual family. Distills a named-genre aesthetic vocabulary, a m... | `design/taste/SKILL.md` |
| taste-application | Generate new video against a distilled style pack and cut it into a finished piece - plan takes from the reference's cut rhythm, generate on fal, grade with the pack's measured LU... | `design/taste-application/SKILL.md` |
| taste-distillation | Measure a set of reference videos into a reusable style pack - colour grade as a 3D LUT, cut rhythm as a shot-length distribution, hero stills, screen-blend overlay plates, and a... | `design/taste-distillation/SKILL.md` |
| tasteforge-video | Use for file-driven multimodal image, video, and 3D-asset discovery; taste interviews; distill or apply workflows; style-pack validation; editable EDL/FCPXML export; provenance au... | `design/tasteforge-video/SKILL.md` |
| video-editing | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from raw capture through FFmpeg, Remotion, ElevenLabs, fal.ai,... | `design/video-editing/SKILL.md` |

### docs

| Skill | Description | Path |
|---|---|---|
| Obsidian-Vault-Architect-and-Knowledge-Gardener | Frontmatter missing or incomplete. | `docs/Obsidian-Vault-Architect-and-Knowledge-Gardener/SKILL.md` |
| Persian-Audiobook-Casting-Director | Frontmatter missing or incomplete. | `docs/Persian-Audiobook-Casting-Director/SKILL.md` |
| accessibility | Design, implement, and audit inclusive digital products using WCAG 2.2 Level AA. Use when building or auditing UI that must meet WCAG 2.2 Level AA, or when reviewing a change for... | `docs/accessibility/SKILL.md` |
| ai-systems-architect | Principal AI Systems Architect and up-to-date AI researcher specializing in production RAG architectures, AI agents (state machines, tool calling, MCP), local/on-premises LLM infr... | `docs/ai-systems-architect/SKILL.md` |
| antislop-copywriting | "Copy and text skill for antislop. Use when writing or editing prose: headlines, tone, CTAs, and anti-AI-writing patterns. Load with the core." | `docs/antislop-copywriting/SKILL.md` |
| article-writing | Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. Use when the... | `docs/article-writing/SKILL.md` |
| doc-structure-mindmap | Turn PDFs/docs into structured mind maps (Markdown + self-contained HTML) and restructure messy Markdown files in place. Use when asked to mind-map a book/PDF, extract key command... | `docs/doc-structure-mindmap/SKILL.md` |
| docx | "Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Triggers include: any mention of 'Word d... | `docs/docx/SKILL.md` |
| error-handling | Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit breakers, and user-facing error messages. Use when de... | `docs/error-handling/SKILL.md` |
| esign-field-placement | Deterministic method for placing signature, date, and text fields in a web e-signature composer through a browser automation session, using a fixed signature page, numeric Locatio... | `docs/esign-field-placement/SKILL.md` |
| hallmark | "Anti-AI-slop design skill for greenfield pages, audits, redesigns, and design extraction from URLs or screenshots. Use when the user asks to build a new app or landing page, want... | `docs/hallmark/SKILL.md` |
| investor-materials | Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. Use when the user needs investor-facing documents... | `docs/investor-materials/SKILL.md` |
| living-docs-governance | "Keep a long-lived project's documentation from rotting by assigning existing project docs clear constitution, map, status, and history roles, then wiring the active agent harness... | `docs/living-docs-governance/SKILL.md` |
| make-interfaces-feel-better | Apply concrete design-engineering details that make interfaces feel polished. Use when reviewing or improving UI spacing, typography, borders, shadows, motion, hit areas, icons, t... | `docs/make-interfaces-feel-better/SKILL.md` |
| master-agreement-generator | Generate review drafts of counterparty master agreements from one template plus a JSON spec, with role-selected clauses and a Schedule A workflow limited to the executed agreement... | `docs/master-agreement-generator/SKILL.md` |
| nutrient-document-processing | Process, convert, OCR, extract, redact, sign, and fill documents using the Nutrient DWS API. Works with PDFs, DOCX, XLSX, PPTX, HTML, and images. Use when converting, OCRing, extr... | `docs/nutrient-document-processing/SKILL.md` |
| obsidian-missing-note-builder | Build out the notes a vault links to but never wrote. Use when [[wiki links]] point to non-existent notes, when a MOC or index references unwritten subjects, or when asked to "cre... | `docs/obsidian-missing-note-builder/SKILL.md` |
| obsidian-note-writer | Write, structure, and create Markdown notes that adhere to the user's specific Obsidian vault structure, PARA convention, YAML frontmatter properties, and bi-directional WikiLinki... | `docs/obsidian-note-writer/SKILL.md` |
| obsidian-markdown | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax. Use when working with .md files in Obsidian, or when t... | `docs/obsidian-skills/SKILL.md` |
| defuddle | Extract clean Markdown from HTML pages with Defuddle CLI. | `docs/obsidian-skills/defuddle/SKILL.md` |
| json-canvas | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with .canvas files, creating visual canvases, mind maps, flowcharts, or wh... | `docs/obsidian-skills/json-canvas/SKILL.md` |
| knap | Render Markdown from templates and structured data using Knap CLI. Use when the user asks to apply a Knap template, turn JSON or CSV data into notes, batch-generate Markdown files... | `docs/obsidian-skills/knap/SKILL.md` |
| obsidian-bases | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base files, creating database-like views of notes, or when the us... | `docs/obsidian-skills/obsidian-bases/SKILL.md` |
| obsidian-cli | Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, properties, and more. Also supports plugin and theme development with comman... | `docs/obsidian-skills/obsidian-cli/SKILL.md` |
| obsidian-markdown | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax. Use when working with .md files in Obsidian, or when t... | `docs/obsidian-skills/obsidian-markdown/SKILL.md` |
| pdf | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, split... | `docs/pdf/SKILL.md` |
| persian-docx-standardizer | Standardize Persian RTL .docx files to SuperMind house style (Parastoo 13pt, true RTL, Persian-digit numbering). Use for audit-fix-verify of Persian Word docs with python-docx. | `docs/persian-docx-standardizer/SKILL.md` |
| videodb | See, Understand, Act on video and audio. See- ingest from local files, URLs, RTSP/live feeds, or live record desktop; return realtime context and playable stream links. Understand... | `docs/videodb/SKILL.md` |
| visa-doc-translate | Translate visa application documents (images) to English and create a bilingual PDF with original and translation. Use when visa application document images must be translated to... | `docs/visa-doc-translate/SKILL.md` |

### data

| Skill | Description | Path |
|---|---|---|
| clickhouse-io | ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. Use when writing ClickHouse schemas or... | `data/clickhouse-io/SKILL.md` |
| connections-optimizer | Reorganize the user's X and LinkedIn network with review-first pruning, add/follow recommendations, and channel-specific warm outreach drafted in the user's real voice. Use when t... | `data/connections-optimizer/SKILL.md` |
| gget | gget CLI and Python workflow for quick genomic database queries, sequence lookup, BLAST-style searches, enrichment checks, and reproducible bioinformatics evidence logs. Use when... | `data/scientific-pkg-gget/SKILL.md` |
| social-graph-ranker | Weighted social-graph ranking for warm intro discovery, bridge scoring, and network gap analysis across X and LinkedIn. Use when the user wants the reusable graph-ranking engine i... | `data/social-graph-ranker/SKILL.md` |

### research

| Skill | Description | Path |
|---|---|---|
| competitive-platform-analysis | >- Use when scoping a competitive landscape — identifying, categorising, and score-filtering a competitor set before any benchmarking begins. Decides who counts as a competitor, w... | `research/competitive-platform-analysis/SKILL.md` |
| competitive-report-structure | >- Use after benchmark-methodology has produced scored competitor profile cards. Assembles findings into a decision-grade report: landscape map, competitor profiles, benchmarking... | `research/competitive-report-structure/SKILL.md` |
| documentation-lookup | Use up-to-date library and framework docs via Context7 MCP instead of training data. Activates for setup questions, API references, code examples, or when the user names a framewo... | `research/documentation-lookup/SKILL.md` |
| exa-search | Neural search via Exa MCP for web, code, and company research. Use when the user needs web search, code examples, company intel, people lookup, or AI-powered deep research with Ex... | `research/exa-search/SKILL.md` |
| fact-and-claim-auditor | Audit drafts for factual accuracy risks, unsupported claims, fabricated citations, misleading certainty, and missing attribution before publication. | `research/fact-and-claim-auditor/SKILL.md` |
| investor-outreach | Draft cold emails, warm intro blurbs, follow-ups, update emails, and investor communications for fundraising. Use when the user wants outreach to angels, VCs, strategic investors,... | `research/investor-outreach/SKILL.md` |
| iterative-retrieval | Pattern for progressively refining context retrieval to solve the subagent context problem. Use when a subagent lacks the context it needs and retrieval must be refined across pas... | `research/iterative-retrieval/SKILL.md` |
| lead-intelligence | AI-native lead intelligence and outreach pipeline. Replaces Apollo, Clay, and ZoomInfo with agent-powered signal scoring, mutual ranking, warm path discovery, source-derived voice... | `research/lead-intelligence/SKILL.md` |
| market-research | Conduct market research, competitive analysis, investor due diligence, and industry intelligence with source attribution and decision-oriented summaries. Use when the user wants m... | `research/market-research/SKILL.md` |
| marketing-campaign | End-to-end marketing campaign planning and execution. Covers audience research, positioning, campaign angle definition, landing page copy, email sequences, social posts, ad copy,... | `research/marketing-campaign/SKILL.md` |
| recursive-decision-ledger | Use when the user asks for repeated rollouts, marked decision processes, high-dimensional search, stochastic optimization, local-optima exploration, ensemble comparison, or recurs... | `research/recursive-decision-ledger/SKILL.md` |
| research-ops | Evidence-first current-state research workflow for ECC. Use when the user wants fresh facts, comparisons, enrichment, or a recommendation built from current public evidence and an... | `research/research-ops/SKILL.md` |
| pubmed-database | Direct PubMed and NCBI E-utilities search workflows for biomedical literature, MeSH queries, PMID lookup, citation retrieval, and API-backed literature monitoring. Use when a task... | `research/scientific-db-pubmed-database/SKILL.md` |
| uspto-database | USPTO patent and trademark data workflow for official record lookup, PatentSearch queries, TSDR checks, assignment data, and reproducible IP research logs. Use when a task needs o... | `research/scientific-db-uspto-database/SKILL.md` |
| literature-review | Systematic literature-review workflow for academic, biomedical, technical, and scientific topics, including search planning, source screening, synthesis, citation checks, and evid... | `research/scientific-thinking-literature-review/SKILL.md` |
| scholar-evaluation | Structured scholarly-work evaluation for papers, proposals, literature reviews, methods sections, evidence quality, citation support, and research-writing feedback. Use when evalu... | `research/scientific-thinking-scholar-evaluation/SKILL.md` |
| search-first | Research-before-coding workflow. Search for existing tools, libraries, and patterns before writing custom code. Invokes the researcher agent. | `research/search-first/SKILL.md` |
| seo | Audit, plan, and implement SEO improvements across technical SEO, on-page optimization, structured data, Core Web Vitals, and content strategy. Use when the user wants better sear... | `research/seo/SKILL.md` |
| x-api | X/Twitter API integration for posting tweets, threads, reading timelines, search, and analytics. Covers OAuth auth patterns, rate limits, and platform-native content posting. Use... | `research/x-api/SKILL.md` |

### productivity

| Skill | Description | Path |
|---|---|---|
| content-engine | Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform campaigns. Use when the user wants social posts, threads, scrip... | `productivity/content-engine/SKILL.md` |
| mailtrap-email-integration | Guides agents through integrating transactional email sending via Mailtrap's Email API, including sandbox testing, domain verification, and API authentication. Use when implementi... | `productivity/mailtrap-email-integration/SKILL.md` |
| messages-ops | Evidence-first live messaging workflow for ECC. Use when the user wants to read texts or DMs, recover a recent one-time code, inspect a thread before replying, or prove which mess... | `productivity/messages-ops/SKILL.md` |
| operator-approval-loop | Operator approval contract with internal filing notices for agent-drafted outbound messages, hashed drafts, epoch-keyed decisions, durable delivery claims and receipts, and a pre-... | `productivity/operator-approval-loop/SKILL.md` |
| orch-build-mvp | Orchestrate bootstrapping a working MVP from a design or spec document — ingest the doc, plan thin vertical slices, scaffold the first end-to-end slice, then TDD-implement, review... | `productivity/orch-build-mvp/SKILL.md` |
| orch-change-feature | Orchestrate altering an existing, working feature to new desired behavior — update its tests to the new spec, change the implementation to match, review, and gated commit. Use whe... | `productivity/orch-change-feature/SKILL.md` |
| orch-pipeline | Shared orchestration engine for the orch-* skill family. Defines the gated Research-Plan-TDD-Review-Commit pipeline, the size classifier, the agent map, and the two human gates th... | `productivity/orch-pipeline/SKILL.md` |
| parallel-execution-optimizer | Use when the user wants a task done much faster through parallel work, concurrent agents, batched tool calls, isolated worktrees, or many independent verification lanes without lo... | `productivity/parallel-execution-optimizer/SKILL.md` |
| personal-context | Load the user's personal operating context (context.md) at the start of a session and follow its agent behavior rules and working modes. | `productivity/personal-context/SKILL.md` |
| plan-canvas | Open plans and HTML artifacts in a local browser canvas where the human annotates elements, chats, and approves or requests changes without leaving the page. Use when presenting a... | `productivity/plan-canvas/SKILL.md` |
| plan-orchestrate | Read a plan document, decompose it into steps, design a per-step agent chain from the ECC catalogue, and emit ready-to-paste /orchestrate custom prompts. Generative only — never i... | `productivity/plan-orchestrate/SKILL.md` |
| project-flow-ops | Operate execution flow across GitHub and Linear by triaging issues and pull requests, linking active work, and keeping GitHub public-facing while Linear remains the internal execu... | `productivity/project-flow-ops/SKILL.md` |
| project-telos | Deep "telos" audit of a codebase. Infers what the project truly is and why it exists (philosophical, business, statistical and technical definition) from the docs, the code and th... | `productivity/project-telos/SKILL.md` |
| social-publisher | Agent-driven scheduling and publishing of social media posts across 13 platforms via SocialClaw. Use when the user wants to publish to X, LinkedIn, Instagram, Facebook Pages, TikT... | `productivity/social-publisher/SKILL.md` |
| strategic-compact | Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction. Use when a session is approaching a context... | `productivity/strategic-compact/SKILL.md` |

### meta

| Skill | Description | Path |
|---|---|---|
| agent-architecture-audit | Full-stack diagnostic for agent and LLM applications. Audits the 12-layer agent stack for wrapper regression, memory pollution, tool discipline failures, hidden repair loops, and... | `meta/agent-architecture-audit/SKILL.md` |
| agent-eval | Head-to-head comparison of coding agents (Claude Code, Aider, Codex, etc.) on custom tasks with pass rate, cost, time, and consistency metrics. Use when choosing between coding ag... | `meta/agent-eval/SKILL.md` |
| agent-harness-construction | Design and optimize AI agent action spaces, tool definitions, and observation formatting for higher completion rates. Use when defining or revising an agent's tool set, action spa... | `meta/agent-harness-construction/SKILL.md` |
| agent-introspection-debugging | Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection reports. Use when an agent run fails and you need a reprod... | `meta/agent-introspection-debugging/SKILL.md` |
| agent-self-evaluation | Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability, conciseness — with concrete evidence per cri... | `meta/agent-self-evaluation/SKILL.md` |
| agent-sort | Build an evidence-backed ECC install plan for a specific repo by sorting skills, commands, rules, hooks, and extras into DAILY vs LIBRARY buckets using parallel repo-aware review... | `meta/agent-sort/SKILL.md` |
| agentic-os | Build persistent multi-agent operating systems on Claude Code. Covers kernel architecture, specialist agents, slash commands, file-based memory, scheduled automation, and state ma... | `meta/agentic-os/SKILL.md` |
| architecture-decision-records | Capture architectural decisions made during Claude Code sessions as structured ADRs. Auto-detects decision moments, records context, alternatives considered, and rationale. Mainta... | `meta/architecture-decision-records/SKILL.md` |
| autonomous-agent-harness | Transform Claude Code into a fully autonomous agent system with persistent memory, scheduled operations, computer use, and task queuing. Replaces standalone agent frameworks (Herm... | `meta/autonomous-agent-harness/SKILL.md` |
| config-gc | Garbage collection for your Claude Code configuration. Periodically scans ~/.claude (skills, memory, hooks, permissions, MCP servers, caches) for redundant, stale, orphaned, or lo... | `meta/config-gc/SKILL.md` |
| context-budget | Audits Claude Code context window consumption across agents, skills, MCP servers, and rules. Identifies bloat, redundant components, and produces prioritized token-savings recomme... | `meta/context-budget/SKILL.md` |
| ecc-guide | Guide users through ECC's current agents, skills, commands, hooks, rules, install profiles, and project onboarding by reading the live repository surface before answering. | `meta/ecc-guide/SKILL.md` |
| flox-environments | "Create reproducible, cross-platform (macOS/Linux) development environments with Flox, a declarative Nix-based environment manager. Use when setting up project toolchains for any... | `meta/flox-environments/SKILL.md` |
| intent-driven-development | Turn ambiguous or high-impact product and engineering changes into scoped, verifiable acceptance criteria before or alongside implementation. Use when a user asks to clarify a fea... | `meta/intent-driven-development/SKILL.md` |
| repo-scan | Bootstrap pointer that installs the external repo-scan skill from a pinned, reviewable commit. Use when repo-scan must be installed before running its cross-stack source-code asse... | `meta/repo-scan/SKILL.md` |
| rules-distill | "Scan skills to extract cross-cutting principles and distill them into rules — append, revise, or create new rule files. Use when the same principle keeps recurring across skills... | `meta/rules-distill/SKILL.md` |
| skill-comply | Visualize whether skills, rules, and agent definitions are actually followed — auto-generates scenarios at 3 prompt strictness levels, runs agents, classifies behavioral sequences... | `meta/skill-comply/SKILL.md` |
| skill-creator | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run... | `meta/skill-creator/SKILL.md` |
| skill-optimizer | Use when analyzing repeated workflows (coding ,content-creating ,searching ,etc..) to extract reusable skills or auditing existing skills for quality and completeness. | `meta/skill-optimizer/SKILL.md` |
| skill-scout | Search existing local, marketplace, GitHub, and web skill sources before creating a new skill. Use when the user wants to create, build, fork, or find a skill for a workflow. | `meta/skill-scout/SKILL.md` |
| skill-stocktake | "Use when auditing Claude skills and commands for quality. Supports Quick Scan (changed skills only) and Full Stocktake modes with sequential subagent batch evaluation." | `meta/skill-stocktake/SKILL.md` |
| workspace-surface-audit | Audit the active repo, MCP servers, plugins, connectors, env surfaces, and harness setup, then recommend the highest-value ECC-native skills, hooks, agents, and operator workflows... | `meta/workspace-surface-audit/SKILL.md` |

### security

| Skill | Description | Path |
|---|---|---|
| evm-token-decimals | Prevent silent decimal mismatch bugs across EVM chains. Covers runtime decimal lookup, chain-aware caching, bridged-token precision drift, and safe normalization for bots, dashboa... | `security/evm-token-decimals/SKILL.md` |
| gateguard | Fact-forcing gate that blocks Edit/Write/Bash (including MultiEdit) and demands concrete investigation (importers, data schemas, user instruction) before allowing the action. Meas... | `security/gateguard/SKILL.md` |
| general-security | Auditing for unsafe code and secrets. | `security/general-security/SKILL.md` |
| perl-security | Comprehensive Perl security covering taint mode, input validation, safe process execution, DBI parameterized queries, web security (XSS/SQLi/CSRF), and perlcritic security policie... | `security/perl-security/SKILL.md` |
| quarkus-security | Quarkus Security best practices for authentication, authorization, JWT/OIDC, RBAC, input validation, CSRF, secrets management, and dependency security. Use when reviewing Quarkus... | `security/quarkus-security/SKILL.md` |
| security-bounty-hunter | Hunt for exploitable, bounty-worthy security issues in repositories. Focuses on remotely reachable vulnerabilities that qualify for real reports instead of noisy local-only findin... | `security/security-bounty-hunter/SKILL.md` |
| security-review | Use this skill when adding authentication, handling user input, working with secrets, creating API endpoints, or implementing payment/sensitive features. Provides comprehensive se... | `security/security-review/SKILL.md` |
| security-scan | Scan your Claude Code configuration (.claude/ directory) for security vulnerabilities, misconfigurations, and injection risks using AgentShield. Checks CLAUDE.md, settings.json, M... | `security/security-scan/SKILL.md` |
| springboot-security | Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. Use when reviewing Spring... | `security/springboot-security/SKILL.md` |

### operations

| Skill | Description | Path |
|---|---|---|
| automation-audit-ops | Evidence-first automation inventory and overlap audit workflow for ECC. Use when the user wants to know which jobs, hooks, connectors, MCP servers, or wrappers are live, broken, r... | `operations/automation-audit-ops/SKILL.md` |
| finance-billing-ops | Evidence-first revenue, pricing, refunds, team-billing, and billing-model truth workflow for ECC. Use when the user wants a sales snapshot, pricing comparison, duplicate-charge di... | `operations/finance-billing-ops/SKILL.md` |
| inventory-demand-planning | > Codified expertise for demand forecasting, safety stock optimization, replenishment planning, and promotional lift estimation at multi-location retailers. Informed by demand pla... | `operations/inventory-demand-planning/SKILL.md` |
| ito-baskets | Read-only Itô basket and prediction-market data skill. Index the live basket catalog, compare a basket against user-supplied research or a watchlist, build a source-grounded marke... | `operations/ito-baskets/SKILL.md` |
| ito-compute | Query live GPU inventory, submit an authenticated Itô fixed-rate RFQ, inspect RFQ or procurement status, revoke device credentials, and run explicitly gated node qualification thr... | `operations/ito-compute/SKILL.md` |
| nasiko-control-plane | Use the experimental Nasiko CLI lifecycle bridge for pinned installation, read-only status, and qualified uninstall with explicit consent and telemetry and secrets boundaries. | `operations/nasiko-control-plane/SKILL.md` |
| production-audit | Local-evidence production readiness audit for shipped apps, pre-launch reviews, post-merge checks, and "what breaks in prod?" questions without sending repo data to an external au... | `operations/production-audit/SKILL.md` |
| production-scheduling | > Codified expertise for production scheduling, job sequencing, line balancing, changeover optimization, and bottleneck resolution in discrete and batch manufacturing. Informed by... | `operations/production-scheduling/SKILL.md` |
| quality-nonconformance | > Codified expertise for quality control, non-conformance investigation, root cause analysis, corrective action, and supplier quality management in regulated manufacturing. Inform... | `operations/quality-nonconformance/SKILL.md` |
| returns-reverse-logistics | > Codified expertise for returns authorization, receipt and inspection, disposition decisions, refund processing, fraud detection, and warranty claims management. Informed by retu... | `operations/returns-reverse-logistics/SKILL.md` |

## Usage

Open or load a skill from its `SKILL.md` path using the agent tool or skill
loader that you use. The repository does not include a common installer; for
example:

```text
Load: dev/rust-patterns/SKILL.md
```

Repository entries that are Git submodules must be initialized and updated
before their nested skill files are available.

## Skill anatomy

A skill directory is expected to contain:

```text
skill-name/
├── SKILL.md
├── scripts/       optional
├── references/    optional
└── assets/        optional
```

`SKILL.md` should start with YAML frontmatter containing at least:

```yaml
---
name: skill-name
description: One-line description of what the skill does.
---
```

## Contributing and maintenance

- Place each skill in exactly one primary domain category.
- Use lowercase kebab-case for skill and category directory names.
- Preserve existing names and assets unless a move breaks a relative reference.
- Keep `SKILL.md` frontmatter intact and add it when a skill is missing it.
- Update the index by running:

```bash
python3 scripts/generate-index.py
```

The generator scans every `SKILL.md` and rebuilds the category tables from
frontmatter. Commit the generated `README.md` together with skill moves or
frontmatter updates.
