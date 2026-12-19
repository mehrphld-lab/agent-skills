# Agent Skills

This repository is a categorized collection of reusable agent skills. Each skill provides instructions and optional scripts or references for an agent to complete a specific domain of work.

## Quick start

Clone the repository, then open or load a skill from its `SKILL.md` path using the agent tool or skill loader you use:

```bash
git clone https://github.com/mehrphld-lab/agent-skills.git
cd agent-skills
```

Example: load `skills/backend/rust-patterns/SKILL.md`.

## Repository structure

```text
skills/
├── ai/
├── backend/
├── frontend/
├── devops/
├── testing/
├── data/
├── design/
├── docs/
├── productivity/
├── research/
├── security/
└── meta/
scripts/
├── install.sh
├── generate-index.py
└── validate.py
.github/workflows/validate.yml
```

## Categories

- `ai` — agent, model, prompt, evaluation, and LLM-oriented skills.
- `backend` — server frameworks, APIs, databases, languages, and backend architecture.
- `frontend` — web and native UI implementation, component frameworks, CSS, and accessibility.
- `devops` — containers, Kubernetes, infrastructure, networking, CI/CD, and operations tooling.
- `testing` — test design, QA, verification, benchmarking, and debugging test suites.
- `data` — databases, analytics, scraping, ETL, visualization, and scientific data.
- `design` — visual design, branding, media, motion, and UI craft.
- `docs` — document formats, writing, PDF/DOCX/slide work, and knowledge documentation.
- `productivity` — workflows, planning, messaging, automation, and personal or team productivity.
- `research` — search, literature review, market research, evidence, and summarization.
- `security` — security review, authentication, compliance, threat modeling, and hardening.
- `meta` — skills that create, evaluate, audit, or govern other skills and agent systems.

## Skills index

<!-- SKILLS-INDEX:START -->
### ai

| Skill | Description | Path |
|---|---|---|
| agent-payment-x402 | Add x402 payment execution to AI agents with per-task budgets, spending controls, and non-custodial wallets. Supports Base through agentwallet-sdk and X Layer through OKX Payments... | `skills/ai/agent-payment-x402/SKILL.md` |
| agentic-engineering | Operate as an agentic engineer using eval-first execution, decomposition, and cost-aware model routing. Use when planning or executing engineering work that agents will carry out... | `skills/ai/agentic-engineering/SKILL.md` |
| ai-first-engineering | Engineering operating model for teams where AI agents generate a large share of implementation output. Use when setting team process, review gates, or ownership rules for a codeba... | `skills/ai/ai-first-engineering/SKILL.md` |
| ai-regression-testing | Regression testing strategies for AI-assisted development. Sandbox-mode API testing without database dependencies, automated bug-check workflows, and patterns to catch AI blind sp... | `skills/ai/ai-regression-testing/SKILL.md` |
| continuous-agent-loop | Patterns for continuous autonomous agent loops with quality gates, evals, and recovery controls. Use when running an agent loop that must self-check, gate on evals, and recover fr... | `skills/ai/continuous-agent-loop/SKILL.md` |
| continuous-learning | [DEPRECATED - use continuous-learning-v2] Legacy v1 stop-hook skill extractor. v2 is a strict superset with instinct-based, project-scoped, hook-reliable learning. Do not invoke v... | `skills/ai/continuous-learning/SKILL.md` |
| energy-procurement | > | `skills/ai/energy-procurement/SKILL.md` |
| enterprise-agent-ops | Operate long-lived agent workloads with observability, security boundaries, and lifecycle management. Use when running long-lived agent workloads that need observability, security... | `skills/ai/enterprise-agent-ops/SKILL.md` |
| eval-harness | Formal evaluation framework for Claude Code sessions implementing eval-driven development (EDD) principles. Use when a Claude Code workflow needs a formal eval before it is truste... | `skills/ai/eval-harness/SKILL.md` |
| inherit-legacy-style | Legacy-project style inheritance skill. Use when the user types /inherit-legacy-style, or when onboarding an AI coding agent onto a hand-written legacy project and you need to pre... | `skills/ai/inherit-legacy-style/SKILL.md` |
| ito-inference | Inspect the availability of model serving on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed serving manifest.... | `skills/ai/ito-inference/SKILL.md` |
| ito-training | Inspect the availability of ML training on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed training manifest. U... | `skills/ai/ito-training/SKILL.md` |
| ml-adoption-playbook | End-to-end methodology for AI agents and software engineers to add machine learning algorithms to existing non-ML codebases. Covers problem framing, data readiness, architectural... | `skills/ai/ml-adoption-playbook/SKILL.md` |
| mle-workflow | Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment, monitoring, and rollback. Use when building, reviewing, o... | `skills/ai/mle-workflow/SKILL.md` |
| nanoclaw-repl | Operate and extend NanoClaw v2, ECC's zero-dependency session-aware REPL built on claude -p. Use when operating or extending the NanoClaw REPL. | `skills/ai/nanoclaw-repl/SKILL.md` |
| openclaw-persona-forge | 为 OpenClaw AI Agent 锻造完整的龙虾灵魂方案。根据用户偏好或随机抽卡， 输出身份定位、灵魂描述(SOUL.md)、角色化底线规则、名字和头像生图提示词。 如当前环境提供已审核的生图 skill，可自动生成统一风格头像图片。 当用户需要创建、设计或定制 OpenClaw 龙虾灵魂时使用。 不适用于：微调已有 SOUL.md、非 OpenCl... | `skills/ai/openclaw-persona-forge/SKILL.md` |
| prompt-optimizer | >- | `skills/ai/prompt-optimizer/SKILL.md` |
| pytorch-patterns | PyTorch deep learning patterns and best practices for building robust, efficient, and reproducible training pipelines, model architectures, and data loading. Use when writing or r... | `skills/ai/pytorch-patterns/SKILL.md` |
| ralphinho-rfc-pipeline | RFC-driven multi-agent DAG execution pattern with quality gates, merge queues, and work unit orchestration. Use when running RFC-driven multi-agent execution with quality gates an... | `skills/ai/ralphinho-rfc-pipeline/SKILL.md` |
| recsys-pipeline-architect | Design composable recommendation, ranking, and feed pipelines using the six-stage Source→Hydrator→Filter→Scorer→Selector→SideEffect framework popularized by xAI's open-sourced For... | `skills/ai/recsys-pipeline-architect/SKILL.md` |
| regex-vs-llm-structured-text | Decision framework for choosing between regex and LLM when parsing structured text — start with regex, add LLM only for low-confidence edge cases. | `skills/ai/regex-vs-llm-structured-text/SKILL.md` |
| router | Analyzing user intent and delegating tasks. | `skills/ai/router/SKILL.md` |
| supermind | Generate a premium Persian SuperMind Masterclass (5 phases — masterclass, workbook, mind map, marketing hook, UI guide) from a psychology, neuroscience, or self-help book title or... | `skills/ai/supermind/SKILL.md` |

### backend

| Skill | Description | Path |
|---|---|---|
| algorithmic-art | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic... | `skills/backend/algorithmic-art/SKILL.md` |
| api-design | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. Use when designing or... | `skills/backend/api-design/SKILL.md` |
| blueprint | >- | `skills/backend/blueprint/SKILL.md` |
| brand-discovery | >- | `skills/backend/brand-discovery/SKILL.md` |
| buzan-mindmap-creator | \| | `skills/backend/buzan-mindmap-creator/SKILL.md` |
| carrier-relationship-management | > | `skills/backend/carrier-relationship-management/SKILL.md` |
| ck | Persistent per-project memory for Claude Code. Auto-loads project context on session start, tracks sessions with git activity, and writes to native memory. Commands run determinis... | `skills/backend/ck/SKILL.md` |
| claude-devfleet | Orchestrate multi-agent coding tasks via Claude DevFleet — plan projects, dispatch parallel agents in isolated worktrees, monitor progress, and read structured reports. Use when d... | `skills/backend/claude-devfleet/SKILL.md` |
| code-tour | Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. Use for onboarding tours, architecture walkthroughs, PR tours, RCA tou... | `skills/backend/code-tour/SKILL.md` |
| codehealth-mcp | Real-time structural Code Health via CodeScene MCP — review before edits, verify score deltas after changes, gate commits and PRs. Use when reviewing code quality, refactoring, ch... | `skills/backend/codehealth-mcp/SKILL.md` |
| content-hash-cache-pattern | Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. Use when repeated file processing is slo... | `skills/backend/content-hash-cache-pattern/SKILL.md` |
| continuous-learning-v2 | Instinct-based learning system that observes sessions via hooks, creates atomic instincts with confidence scoring, and evolves them into skills/commands/agents. v2.1 adds project-... | `skills/backend/continuous-learning-v2/SKILL.md` |
| contract-first | Use when multiple consumers and providers must evolve an API or event schema without field drift, integration surprises, or one side silently redefining the interface. | `skills/backend/contract-first/SKILL.md` |
| cost-aware-llm-pipeline | Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. Use when LLM spend needs to come down, or when r... | `skills/backend/cost-aware-llm-pipeline/SKILL.md` |
| cost-tracking | Track and report Claude Code token usage, spending, and budgets from the local ECC cost-tracker metrics log. Use when the user asks about costs, spending, usage, tokens, budgets,... | `skills/backend/cost-tracking/SKILL.md` |
| council | Convene a four-voice council for ambiguous decisions, tradeoffs, and go/no-go calls. Use when multiple valid paths exist and you need structured disagreement before choosing. | `skills/backend/council/SKILL.md` |
| counterparty-channel-discipline | Per-channel strict prompts, mention gating, silent observation, and a communication autonomy policy for agents that sit in shared channels with external counterparties. Use when a... | `skills/backend/counterparty-channel-discipline/SKILL.md` |
| crosspost | Multi-platform content distribution across X, LinkedIn, Threads, and Bluesky. Adapts content per platform using content-engine patterns. Never posts identical content cross-platfo... | `skills/backend/crosspost/SKILL.md` |
| customer-billing-ops | Operate customer billing workflows such as subscriptions, refunds, churn triage, billing-portal recovery, and plan analysis using connected billing tools like Stripe. Use when the... | `skills/backend/customer-billing-ops/SKILL.md` |
| customs-trade-compliance | > | `skills/backend/customs-trade-compliance/SKILL.md` |
| data-throughput-accelerator | Use when large data ingestion, backfill, export, ETL, warehouse loading, manifest catch-up, or table synchronization needs to become much faster while preserving data correctness. | `skills/backend/data-throughput-accelerator/SKILL.md` |
| deep-research | Multi-source deep research using firecrawl and exa MCPs. Searches the web, synthesizes findings, and delivers cited reports with source attribution. Use when the user wants thorou... | `skills/backend/deep-research/SKILL.md` |
| delivery-gate | Stop hook that blocks Claude from finishing until quality checks pass. Detects rationalization patterns (surface text heuristics), stale learning logs (filesystem mtime), and low... | `skills/backend/delivery-gate/SKILL.md` |
| ecc-tools-cost-audit | Evidence-first ECC Tools burn and billing audit workflow. Use when investigating runaway PR creation, quota bypass, premium-model leakage, duplicate jobs, or GitHub App cost spike... | `skills/backend/ecc-tools-cost-audit/SKILL.md` |
| general-debug | Systematic logic error isolation. | `skills/backend/general-debug/SKILL.md` |
| general-syntax | Basic syntax error resolution. | `skills/backend/general-syntax/SKILL.md` |
| git-history-polish | Analyze git commit diffs, rewrite commit messages into standardized English Conventional Commits with conditional author prefixes, verify zero code drift, force-push the rewritten... | `skills/backend/git-history-polish/SKILL.md` |
| google-workspace-ops | Operate across Google Drive, Docs, Sheets, and Slides as one workflow surface for plans, trackers, decks, and shared documents. Use when the user needs to find, summarize, edit, m... | `skills/backend/google-workspace-ops/SKILL.md` |
| growth-log | Use after a complex task, failure, or when reviewing what was learned. Teaches how to write growth logs that extract reusable patterns — not diary entries. | `skills/backend/growth-log/SKILL.md` |
| healthcare-phi-compliance | Protected Health Information (PHI) and Personally Identifiable Information (PII) compliance patterns for healthcare applications. Covers data classification, access control, audit... | `skills/backend/healthcare-phi-compliance/SKILL.md` |
| hermes-imports | Convert local Hermes operator workflows into sanitized ECC skills and release-pack artifacts. Use when preparing a Hermes workflow for public ECC reuse without leaking private wor... | `skills/backend/hermes-imports/SKILL.md` |
| human-writing-editor | Edit English or Persian drafts for natural, credible, audience-appropriate writing while preserving meaning, evidence, and uncertainty. Use for blog posts, technical documentation... | `skills/backend/human-writing-editor/SKILL.md` |
| jpa-patterns | JPA/Hibernate patterns for entity design, relationships, query optimization, transactions, auditing, indexing, pagination, and pooling in Spring Boot. Use when designing JPA entit... | `skills/backend/jpa-patterns/SKILL.md` |
| knowledge-ops | Knowledge base management, ingestion, sync, and retrieval across multiple storage layers (local files, MCP memory, vector stores, Git repos). Use when the user wants to save, orga... | `skills/backend/knowledge-ops/SKILL.md` |
| kotlin-exposed-patterns | JetBrains Exposed ORM patterns including DSL queries, DAO pattern, transactions, HikariCP connection pooling, Flyway migrations, and repository pattern. Use when working with the... | `skills/backend/kotlin-exposed-patterns/SKILL.md` |
| laravel-plugin-discovery | Discover and evaluate Laravel packages via LaraPlugins.io MCP. Use when the user wants to find plugins, check package health, or assess Laravel/PHP compatibility. | `skills/backend/laravel-plugin-discovery/SKILL.md` |
| lint-hunter | Explain a Rust error code using the Dictionary of Pain | `skills/backend/lint-hunter/SKILL.md` |
| logistics-exception-management | > | `skills/backend/logistics-exception-management/SKILL.md` |
| mysql-patterns | MySQL and MariaDB schema, query, indexing, transaction, replication, and connection-pool patterns for production backends. Use when designing MySQL or MariaDB schemas and indexes,... | `skills/backend/mysql-patterns/SKILL.md` |
| nodejs-keccak256 | Prevent Ethereum hashing bugs in JavaScript and TypeScript. Node's sha3-256 is NIST SHA3, not Ethereum Keccak-256, and silently breaks selectors, signatures, storage slots, and ad... | `skills/backend/nodejs-keccak256/SKILL.md` |
| opensource-pipeline | Open-source pipeline: fork, sanitize, and package private projects for safe public release. Chains 3 agents (forker, sanitizer, packager). Triggers: '/opensource', 'open source th... | `skills/backend/opensource-pipeline/SKILL.md` |
| pest-specialist | Generating PEG parsers with pest. | `skills/backend/pest-specialist/SKILL.md` |
| plankton-code-quality | Write-time code quality enforcement using Plankton — auto-formatting, linting, and Claude-powered fixes on every file edit via hooks. Use when setting up write-time formatting, li... | `skills/backend/plankton-code-quality/SKILL.md` |
| postgres-patterns | PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. Use when designing PostgreSQL schemas, indexes, or RL... | `skills/backend/postgres-patterns/SKILL.md` |
| prediction-market-oracle-research | Research prediction markets as data sources or oracle signals for products, agents, dashboards, and corporate decision intelligence. Use for source-grounded analysis of market-imp... | `skills/backend/prediction-market-oracle-research/SKILL.md` |
| prediction-market-risk-review | Review prediction-market, basket, oracle, and trading-agent workflows for compliance, safety, data-quality, privacy, and execution risk. Use before any workflow handles venue auth... | `skills/backend/prediction-market-risk-review/SKILL.md` |
| prisma-patterns | Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transac... | `skills/backend/prisma-patterns/SKILL.md` |
| product-capability | Translate PRD intent, roadmap asks, or product discussions into an implementation-ready capability plan that exposes constraints, invariants, interfaces, and unresolved decisions... | `skills/backend/product-capability/SKILL.md` |
| redis-patterns | Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. Use when adding caching, a dis... | `skills/backend/redis-patterns/SKILL.md` |
| ron-specialist | Managing configuration and serialization. | `skills/backend/ron-specialist/SKILL.md` |
| rust-core | Scaffold a new Rust project with standard dependencies | `skills/backend/rust-core/SKILL.md` |
| safety-guard | Use this skill to prevent destructive operations when working on production systems or running agents autonomously. | `skills/backend/safety-guard/SKILL.md` |
| team-agent-orchestration | Run team-based orchestration for agent squads using work items, ownership, agent Kanban, merge gates, and control pane handoffs. Use when coordinating an agent squad with work ite... | `skills/backend/team-agent-orchestration/SKILL.md` |
| token-budget-advisor | >- | `skills/backend/token-budget-advisor/SKILL.md` |
| unified-memory | Share durable, inspectable context and handoffs between Claude, Codex, Hermes, Cursor, OpenCode, and other agents through the local ECC Memory Vault. Use when an agent must save w... | `skills/backend/unified-memory/SKILL.md` |
| unified-notifications-ops | Operate notifications as one ECC-native workflow across GitHub, Linear, desktop alerts, hooks, and connected communication surfaces. Use when the real problem is alert routing, de... | `skills/backend/unified-notifications-ops/SKILL.md` |

### frontend

| Skill | Description | Path |
|---|---|---|
| android-clean-architecture | Clean Architecture patterns for Android and Kotlin Multiplatform projects — module structure, dependency rules, UseCases, Repositories, and data layer patterns. Use when structuri... | `skills/frontend/android-clean-architecture/SKILL.md` |
| anthropic-frontend-design | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't re... | `skills/frontend/anthropic-frontend-design/SKILL.md` |
| antislop-ui | UI and visual skill for antislop. Use when building or editing any interface: color, layout, components, motion, and page performance. Load with the core. | `skills/frontend/antislop-ui/SKILL.md` |
| api-connector-builder | Build a new API connector or provider by matching the target repo's existing integration pattern exactly. Use when adding one more integration without inventing a second architect... | `skills/frontend/api-connector-builder/SKILL.md` |
| backend-patterns | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. Use when building or reviewing Node.... | `skills/frontend/backend-patterns/SKILL.md` |
| blender-motion-state-inspection | Use this skill when inspecting Blender characters, rigs, poses, animation retargeting, ground contact, facing direction, or model-vs-motion alignment where screenshots alone are n... | `skills/frontend/blender-motion-state-inspection/SKILL.md` |
| brand-voice | Build a source-derived writing style profile from real posts, essays, launch notes, docs, or site copy, then reuse that profile across content, outreach, and social workflows. Use... | `skills/frontend/brand-voice/SKILL.md` |
| click-path-audit | Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong final stat... | `skills/frontend/click-path-audit/SKILL.md` |
| coding-standards | Baseline cross-project coding conventions for naming, readability, immutability, and code-quality review. Use detailed frontend or backend skills for framework-specific patterns.... | `skills/frontend/coding-standards/SKILL.md` |
| compose-multiplatform-patterns | Compose Multiplatform and Jetpack Compose patterns for KMP projects — state management, navigation, theming, performance, and platform-specific UI. Use when building Compose or Je... | `skills/frontend/compose-multiplatform-patterns/SKILL.md` |
| council-multi-model | Add one optional external Codex critique after the existing council has produced a decision draft. Use when an ambiguous, high-consequence decision would benefit from a separate m... | `skills/frontend/council-multi-model/SKILL.md` |
| cpp-coding-standards | C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). Use when writing, reviewing, or refactoring C++ code to enforce modern, safe, and idiomatic practices. | `skills/frontend/cpp-coding-standards/SKILL.md` |
| dashboard-builder | Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. Use when turning metrics into a working dashboard instead of a vanity b... | `skills/frontend/dashboard-builder/SKILL.md` |
| data-scraper-agent | Build a fully automated AI-powered data collection agent for any public source — job boards, prices, news, GitHub, sports, anything. Runs on a schedule, enriches data with a free... | `skills/frontend/data-scraper-agent/SKILL.md` |
| defi-amm-security | Security checklist for Solidity AMM contracts, liquidity pools, and swap flows. Covers reentrancy, CEI ordering, donation or inflation attacks, oracle manipulation, slippage, admi... | `skills/frontend/defi-amm-security/SKILL.md` |
| design-system | Use this skill to generate or audit design systems, check visual consistency, and review PRs that touch styling. Use when generating or auditing a design system, checking visual c... | `skills/frontend/design-system/SKILL.md` |
| django-patterns | Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. Use when building or reviewing Django a... | `skills/frontend/django-patterns/SKILL.md` |
| dotnet-patterns | Idiomatic C# and .NET patterns, conventions, dependency injection, async/await, and best practices for building robust, maintainable .NET applications. Use when writing or reviewi... | `skills/frontend/dotnet-patterns/SKILL.md` |
| dynamic-workflow-mode | Design task-local harnesses, eval gates, and reusable skill extraction for Claude dynamic workflow mode and other adaptive agent harnesses. Use when building a task-local harness,... | `skills/frontend/dynamic-workflow-mode/SKILL.md` |
| elevenlabs-audio-tags | Direct Eleven v3 / v4 / v4 Turbo TTS performance with Audio Tags — emotions, delivery, pacing, reactions, accents, SFX, dialogue. Use when writing TTS scripts, enhancing narration... | `skills/frontend/elevenlabs-audio-tags/SKILL.md` |
| flutter-dart-code-review | Library-agnostic Flutter/Dart code review checklist covering widget best practices, state management patterns (BLoC, Riverpod, Provider, GetX, MobX, Signals), Dart idioms, perform... | `skills/frontend/flutter-dart-code-review/SKILL.md` |
| foundation-models-on-device | Apple FoundationModels framework for on-device LLM — text generation, guided generation with @Generable, tool calling, and snapshot streaming in iOS 26+. Use when adding on-device... | `skills/frontend/foundation-models-on-device/SKILL.md` |
| frontend-a11y | > | `skills/frontend/frontend-a11y/SKILL.md` |
| frontend-design | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't re... | `skills/frontend/frontend-design/SKILL.md` |
| frontend-design-direction | Set an ECC-specific frontend design direction for production UI work. Use when building or improving websites, dashboards, applications, components, landing pages, visual tools, o... | `skills/frontend/frontend-design-direction/SKILL.md` |
| frontend-patterns | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. Use when building or reviewing React or Next.js components, st... | `skills/frontend/frontend-patterns/SKILL.md` |
| frontend-slides | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX to web, or c... | `skills/frontend/frontend-slides/SKILL.md` |
| gan-style-harness | GAN-inspired Generator-Evaluator agent harness for building high-quality applications autonomously. Based on Anthropic's March 2026 harness design paper. Use when a feature should... | `skills/frontend/gan-style-harness/SKILL.md` |
| golang-patterns | Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. Use when writing or reviewing Go code and idiomatic struct... | `skills/frontend/golang-patterns/SKILL.md` |
| healthcare-cdss-patterns | Clinical Decision Support System (CDSS) development patterns. Drug interaction checking, dose validation, clinical scoring (NEWS2, qSOFA), alert severity classification, and integ... | `skills/frontend/healthcare-cdss-patterns/SKILL.md` |
| healthcare-emr-patterns | EMR/EHR development patterns for healthcare applications. Clinical safety, encounter workflows, prescription generation, clinical decision support integration, and accessibility-f... | `skills/frontend/healthcare-emr-patterns/SKILL.md` |
| hipaa-compliance | HIPAA-specific entrypoint for healthcare privacy and security work. Use when a task is explicitly framed around HIPAA, PHI handling, covered entities, BAAs, breach posture, or US... | `skills/frontend/hipaa-compliance/SKILL.md` |
| hookify-rules | This skill should be used when the user asks to create a hookify rule, write a hook rule, configure hookify, add a hookify rule, or needs guidance on hookify rule syntax and patte... | `skills/frontend/hookify-rules/SKILL.md` |
| impeccable | Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a frontend... | `skills/frontend/impeccable/SKILL.md` |
| ios-icon-gen | Generate iOS app icons as PNG imagesets for Xcode asset catalogs from SF Symbols (5000+ Apple-native) or Iconify API (275k+ open source icons from 200+ collections). Use when gene... | `skills/frontend/ios-icon-gen/SKILL.md` |
| java-coding-standards | Java coding standards for Spring Boot and Quarkus services: naming, immutability, Optional usage, streams, exceptions, generics, CDI, reactive patterns, and project layout. Automa... | `skills/frontend/java-coding-standards/SKILL.md` |
| jira-integration | Use this skill when retrieving Jira tickets, analyzing requirements, updating ticket status, adding comments, or transitioning issues. Provides Jira API patterns via MCP or direct... | `skills/frontend/jira-integration/SKILL.md` |
| kotlin-patterns | Idiomatic Kotlin patterns, best practices, and conventions for building robust, efficient, and maintainable Kotlin applications with coroutines, null safety, and DSL builders. Use... | `skills/frontend/kotlin-patterns/SKILL.md` |
| laravel-patterns | Laravel architecture patterns, routing/controllers, Eloquent ORM, service layers, queues, events, caching, and API resources for production apps. Use when building or reviewing La... | `skills/frontend/laravel-patterns/SKILL.md` |
| llm-trading-agent-security | Security patterns for autonomous trading agents with wallet or transaction authority. Covers prompt injection, spend limits, pre-send simulation, circuit breakers, MEV protection,... | `skills/frontend/llm-trading-agent-security/SKILL.md` |
| loop-design-check | Design a goal-oriented agent loop, and review it for the ways loops go wrong — spinning and burning tokens, Goodhart-gaming the verifier, or running a wrong answer to completion.... | `skills/frontend/loop-design-check/SKILL.md` |
| nestjs-patterns | NestJS architecture patterns for modules, controllers, providers, DTO validation, guards, interceptors, config, and production-grade TypeScript backends. Use when building or revi... | `skills/frontend/nestjs-patterns/SKILL.md` |
| nextjs-turbopack | Next.js 16+ and Turbopack — incremental bundling, FS caching, dev speed, and when to use Turbopack vs webpack. | `skills/frontend/nextjs-turbopack/SKILL.md` |
| nuxt4-patterns | Nuxt 4 app patterns for hydration safety, performance, route rules, lazy loading, and SSR-safe data fetching with useFetch and useAsyncData. Use when building or reviewing a Nuxt... | `skills/frontend/nuxt4-patterns/SKILL.md` |
| perl-patterns | Modern Perl 5.36+ idioms, best practices, and conventions for building robust, maintainable Perl applications. Use when writing or reviewing modern Perl 5.36+ code. | `skills/frontend/perl-patterns/SKILL.md` |
| python-patterns | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. Use when writing or reviewing Python code an... | `skills/frontend/python-patterns/SKILL.md` |
| quarkus-patterns | Quarkus 3.x LTS architecture patterns with Camel for messaging, RESTful API design, CDI services, data access with Panache, and async processing. Use for Java Quarkus backend work... | `skills/frontend/quarkus-patterns/SKILL.md` |
| rails-patterns | Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects, idiomatic Active... | `skills/frontend/rails-patterns/SKILL.md` |
| react-native-patterns | React Native and Expo app patterns — Expo Router navigation, state separation (server/client/route/form), TanStack Query data fetching with Zod, performant lists, NativeWind/Style... | `skills/frontend/react-native-patterns/SKILL.md` |
| react-patterns | React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision trees, and... | `skills/frontend/react-patterns/SKILL.md` |
| react-performance | React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). Organizes 70+ rules acros... | `skills/frontend/react-performance/SKILL.md` |
| rust-patterns | Idiomatic Rust patterns, ownership, error handling, traits, concurrency, and best practices for building safe, performant applications. Use when writing or reviewing Rust code and... | `skills/frontend/rust-patterns/SKILL.md` |
| springboot-patterns | Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. Use when building... | `skills/frontend/springboot-patterns/SKILL.md` |
| swift-actor-persistence | Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. Use when persisting data in Swift and a data race... | `skills/frontend/swift-actor-persistence/SKILL.md` |
| swift-concurrency-6-2 | Swift 6.2 Approachable Concurrency — single-threaded by default, @concurrent for explicit background offloading, isolated conformances for main actor types. Use when adopting Swif... | `skills/frontend/swift-concurrency-6-2/SKILL.md` |
| swiftui-patterns | SwiftUI architecture patterns, state management with @Observable, view composition, navigation, performance optimization, and modern iOS/macOS UI best practices. Use when building... | `skills/frontend/swiftui-patterns/SKILL.md` |
| team-builder | Interactive agent picker for composing and dispatching parallel teams. Use when composing and dispatching a parallel team of agents for a task. | `skills/frontend/team-builder/SKILL.md` |
| ui-demo | Record polished UI demo videos using Playwright. Use when the user asks to create a demo, walkthrough, screen recording, or tutorial video of a web application. Produces WebM vide... | `skills/frontend/ui-demo/SKILL.md` |
| ui-to-vue | Use when the user has UI screenshots or design exports that need batch conversion into Vue 3 components, especially with Vant, Element Plus, or Ant Design Vue. | `skills/frontend/ui-to-vue/SKILL.md` |
| vite-patterns | Vite build tool patterns including config, plugins, HMR, env variables, proxy setup, SSR, library mode, dependency pre-bundling, and build optimization. Activate when working with... | `skills/frontend/vite-patterns/SKILL.md` |
| vue-patterns | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. Activates for Vue, Nuxt... | `skills/frontend/vue-patterns/SKILL.md` |

### devops

| Skill | Description | Path |
|---|---|---|
| dart-flutter-patterns | Production-ready Dart and Flutter patterns covering null safety, immutable state, async composition, widget architecture, popular state management frameworks (BLoC, Riverpod, Prov... | `skills/devops/dart-flutter-patterns/SKILL.md` |
| database-migrations | Database migration best practices for schema changes, data migrations, rollbacks, and zero-downtime deployments across PostgreSQL, MySQL, and common ORMs (Prisma, Drizzle, Kysely,... | `skills/devops/database-migrations/SKILL.md` |
| deployment-patterns | Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. Use when sett... | `skills/devops/deployment-patterns/SKILL.md` |
| django-security | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. Use when reviewing... | `skills/devops/django-security/SKILL.md` |
| git-workflow | Git workflow patterns including branching strategies, commit conventions, merge vs rebase, conflict resolution, and collaborative development best practices for teams of all sizes... | `skills/devops/git-workflow/SKILL.md` |
| github-ops | GitHub repository operations, automation, and management. Issue triage, PR management, CI/CD operations, release management, and security monitoring using the gh CLI. Use when the... | `skills/devops/github-ops/SKILL.md` |
| homelab-network-readiness | Readiness checklist for homelab VLAN segmentation, local DNS filtering, and WireGuard-style remote access before changing router, firewall, DHCP, or VPN configuration. | `skills/devops/homelab-network-readiness/SKILL.md` |
| homelab-network-setup | Practical home and homelab network planning for gateways, switches, access points, IP ranges, DHCP reservations, DNS, cabling, and common beginner mistakes. Use when planning or f... | `skills/devops/homelab-network-setup/SKILL.md` |
| homelab-pihole-dns | Pi-hole installation, blocklist management, DNS-over-HTTPS setup, DHCP integration, local DNS records, and troubleshooting broken DNS resolution on a home network. Use when the ta... | `skills/devops/homelab-pihole-dns/SKILL.md` |
| homelab-vlan-segmentation | Segmenting home networks into VLANs for IoT, guest, trusted, and server traffic using UniFi, pfSense/OPNsense, and MikroTik — including switch trunk config, firewall rules, and wi... | `skills/devops/homelab-vlan-segmentation/SKILL.md` |
| homelab-wireguard-vpn | WireGuard VPN server setup, peer configuration, key generation, split tunneling vs full tunnel routing, and remote access to a home network from mobile and laptop clients. Use whe... | `skills/devops/homelab-wireguard-vpn/SKILL.md` |
| kubernetes-patterns | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl debugging for production-grade deployments. Use when writing o... | `skills/devops/kubernetes-patterns/SKILL.md` |
| laravel-security | Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. Use when reviewing Lara... | `skills/devops/laravel-security/SKILL.md` |
| latency-critical-systems | Use for latency-sensitive systems such as realtime dashboards, market data, streaming agents, execution gateways, queues, caches, or HFT-like infrastructure where freshness and p9... | `skills/devops/latency-critical-systems/SKILL.md` |
| netmiko-ssh-automation | Safe Python Netmiko patterns for read-only collection, bounded batch SSH, TextFSM parsing, guarded config changes, timeouts, and network automation error handling. Use when automa... | `skills/devops/netmiko-ssh-automation/SKILL.md` |
| network-bgp-diagnostics | Diagnostics-only BGP troubleshooting patterns for neighbor state, route exchange, prefix policy, AS path inspection, and safe evidence collection. Use when a BGP neighbor is down,... | `skills/devops/network-bgp-diagnostics/SKILL.md` |
| network-config-validation | Pre-deployment checks for router and switch configuration, including dangerous commands, duplicate addresses, subnet overlaps, stale references, management-plane risk, and IOS-sty... | `skills/devops/network-config-validation/SKILL.md` |
| network-interface-health | Diagnose interface errors, drops, CRCs, duplex mismatches, flapping, speed negotiation issues, and counter trends on routers, switches, and Linux hosts. Use when an interface show... | `skills/devops/network-interface-health/SKILL.md` |
| terminal-opener | Open an executable and its argument array in a visible terminal window through a reusable, shell-free launch plan with dry-run, JSON, capability detection, detached fallback, and... | `skills/devops/terminal-opener/SKILL.md` |
| terminal-ops | Evidence-first repo execution workflow for ECC. Use when the user wants a command run, a repo checked, a CI failure debugged, or a narrow fix pushed with exact proof of what was e... | `skills/devops/terminal-ops/SKILL.md` |
| uncloud | Use when managing an Uncloud cluster — deploying services, configuring Caddy ingress, adding static proxy routes for non-cluster devices, publishing ports, scaling, inspecting log... | `skills/devops/uncloud/SKILL.md` |

### testing

| Skill | Description | Path |
|---|---|---|
| angular-developer | Generates Angular code and provides architectural guidance. Trigger when creating projects, components, or services, or for best practices on reactivity (signals, linkedSignal, re... | `skills/testing/angular-developer/SKILL.md` |
| antislop | Anti Slop: Rules for AI Coding Agents. Use when a task generates, edits, or reviews UI, web pages, user-facing copy, or code comments. Not for backend, data, infrastructure, or te... | `skills/testing/antislop/SKILL.md` |
| benchmark | Use this skill to measure performance baselines, detect regressions before/after PRs, and compare stack alternatives. | `skills/testing/benchmark/SKILL.md` |
| benchmark-methodology | Use after competitive-platform-analysis has produced a tiered competitor set. Scores each competitor across nine weighted dimensions (positioning, voice, visual craft, offer packa... | `skills/testing/benchmark-methodology/SKILL.md` |
| benchmark-optimization-loop | Use when the user asks to make something faster, try many variants, run recursive optimization, benchmark latency/throughput/cost, or choose the best implementation by repeated me... | `skills/testing/benchmark-optimization-loop/SKILL.md` |
| browser-qa | Use this skill to automate visual testing and UI interaction verification using browser automation after deploying features. | `skills/testing/browser-qa/SKILL.md` |
| bun-runtime | Bun as runtime, package manager, bundler, and test runner. When to choose Bun vs Node, migration notes, and Vercel support. | `skills/testing/bun-runtime/SKILL.md` |
| canary-watch | Use this skill to monitor and verify a deployed URL after releases — checks HTTP endpoints, SSE streams, static assets, console errors, and performance regressions after deploys,... | `skills/testing/canary-watch/SKILL.md` |
| cisco-ios-patterns | Cisco IOS and IOS-XE review patterns for show commands, config hierarchy, wildcard masks, ACL placement, interface hygiene, and safe change-window verification. Use when reading,... | `skills/testing/cisco-ios-patterns/SKILL.md` |
| cpp-testing | Use only when writing/updating/fixing C++ tests, configuring GoogleTest/CTest, diagnosing failing or flaky tests, or adding coverage/sanitizers. | `skills/testing/cpp-testing/SKILL.md` |
| csharp-testing | C# and .NET testing patterns with xUnit, FluentAssertions, mocking, integration tests, and test organization best practices. Use when writing or reviewing xUnit tests, mocks, or i... | `skills/testing/csharp-testing/SKILL.md` |
| dev-team | Simulate a collaborative dev team session where multiple role-based personas (PM, Architect, Developer, QA) respond to the same problem together in one session. Use when designing... | `skills/testing/dev-team/SKILL.md` |
| django-celery | Django + Celery async task patterns — configuration, task design, beat scheduling, retries, canvas workflows, monitoring, and testing. Use when adding background jobs, scheduled t... | `skills/testing/django-celery/SKILL.md` |
| django-tdd | Django testing strategies with pytest-django, TDD methodology, factory_boy, mocking, coverage, and testing Django REST Framework APIs. Use when writing Django or DRF tests with py... | `skills/testing/django-tdd/SKILL.md` |
| django-verification | Verification loop for Django projects: migrations, linting, tests with coverage, security scans, and deployment readiness checks before release or PR. | `skills/testing/django-verification/SKILL.md` |
| docker-patterns | Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. Use when crea... | `skills/testing/docker-patterns/SKILL.md` |
| e2e-testing | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. Use when writing Playwright tests, structurin... | `skills/testing/e2e-testing/SKILL.md` |
| email-ops | Evidence-first mailbox triage, drafting, send verification, and sent-mail-safe follow-up workflow for ECC. Use when the user wants to organize email, draft or send through the rea... | `skills/testing/email-ops/SKILL.md` |
| fastapi-patterns | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service layers, and test... | `skills/testing/fastapi-patterns/SKILL.md` |
| fsharp-testing | F# testing patterns with xUnit, FsUnit, Unquote, FsCheck property-based testing, integration tests, and test organization best practices. Use when writing F# tests with xUnit, FsU... | `skills/testing/fsharp-testing/SKILL.md` |
| generating-python-installer | Commercial-grade Python installer expert for Windows: Nuitka extreme compilation, dist slimming, DLL footprint analysis, and Inno Setup packaging to ship the smallest, fastest ins... | `skills/testing/generating-python-installer/SKILL.md` |
| golang-testing | Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. Use when writing Go tests... | `skills/testing/golang-testing/SKILL.md` |
| healthcare-eval-harness | Patient safety evaluation harness for healthcare application deployments. Automated test suites for CDSS accuracy, PHI exposure, clinical workflow integrity, and integration compl... | `skills/testing/healthcare-eval-harness/SKILL.md` |
| hexagonal-architecture | Design, implement, and refactor Ports & Adapters systems with clear domain boundaries, dependency inversion, and testable use-case orchestration across TypeScript, Java, Kotlin, a... | `skills/testing/hexagonal-architecture/SKILL.md` |
| kotlin-coroutines-flows | Kotlin Coroutines and Flow patterns for Android and KMP — structured concurrency, Flow operators, StateFlow, error handling, and testing. Use when writing coroutines or Flow code... | `skills/testing/kotlin-coroutines-flows/SKILL.md` |
| kotlin-ktor-patterns | Ktor server patterns including routing DSL, plugins, authentication, Koin DI, kotlinx.serialization, WebSockets, and testApplication testing. Use when building a Ktor server — rou... | `skills/testing/kotlin-ktor-patterns/SKILL.md` |
| kotlin-testing | Kotlin testing patterns with Kotest, MockK, coroutine testing, property-based testing, and Kover coverage. Follows TDD methodology with idiomatic Kotlin practices. Use when writin... | `skills/testing/kotlin-testing/SKILL.md` |
| laravel-tdd | Laravel testing strategies with PHPUnit, Pest, model factories, HTTP tests, Sanctum authentication testing, mocking, and coverage. Use when writing Laravel tests with PHPUnit or P... | `skills/testing/laravel-tdd/SKILL.md` |
| laravel-verification | Verification loop for Laravel projects: env checks, linting, static analysis, tests with coverage, security scans, and deployment readiness. Use when verifying a Laravel project b... | `skills/testing/laravel-verification/SKILL.md` |
| mcp-server-patterns | Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. Use when buildi... | `skills/testing/mcp-server-patterns/SKILL.md` |
| orch-fix-defect | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating each phase to the matching ECC agent. Use when existin... | `skills/testing/orch-fix-defect/SKILL.md` |
| orch-refine-code | Orchestrate a behavior-preserving refactor — confirm tests are green, restructure without changing behavior, keep tests green, review, and gated commit. Use when the structure sho... | `skills/testing/orch-refine-code/SKILL.md` |
| perl-testing | Perl testing patterns using Test2::V0, Test::More, prove runner, mocking, coverage with Devel::Cover, and TDD methodology. Use when writing Perl tests with Test2::V0 or Test::More... | `skills/testing/perl-testing/SKILL.md` |
| product-lens | Use this skill to validate the "why" before building, run product diagnostics, and pressure-test product direction before the request becomes an implementation contract. | `skills/testing/product-lens/SKILL.md` |
| python-testing | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use when writing pytest tests — fixtures, mocks, parametriz... | `skills/testing/python-testing/SKILL.md` |
| quarkus-tdd | Test-driven development for Quarkus 3.x LTS using JUnit 5, Mockito, REST Assured, Camel testing, and JaCoCo. Use when adding features, fixing bugs, or refactoring event-driven ser... | `skills/testing/quarkus-tdd/SKILL.md` |
| quarkus-verification | Verification loop for Quarkus projects: build, static analysis, tests with coverage, security scans, native compilation, and diff review before release or PR. | `skills/testing/quarkus-verification/SKILL.md` |
| react-testing | React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and... | `skills/testing/react-testing/SKILL.md` |
| rust-testing | Rust testing patterns including unit tests, integration tests, async testing, property-based testing, mocking, and coverage. Follows TDD methodology. Use when writing Rust tests —... | `skills/testing/rust-testing/SKILL.md` |
| santa-method | Multi-agent adversarial verification with convergence loop. Two independent review agents must both pass before output ships. Use when output must clear two independent adversaria... | `skills/testing/santa-method/SKILL.md` |
| springboot-tdd | Test-driven development for Spring Boot using JUnit 5, Mockito, MockMvc, Testcontainers, and JaCoCo. Use when adding features, fixing bugs, or refactoring. | `skills/testing/springboot-tdd/SKILL.md` |
| springboot-verification | Verification loop for Spring Boot projects: build, static analysis, tests with coverage, security scans, and diff review before release or PR. | `skills/testing/springboot-verification/SKILL.md` |
| swift-protocol-di-testing | Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. Use when Swift code needs tes... | `skills/testing/swift-protocol-di-testing/SKILL.md` |
| tdd-workflow | Use this skill when writing new features, fixing bugs, or refactoring code. Enforces test-driven development with 80%+ coverage including unit, integration, and E2E tests. | `skills/testing/tdd-workflow/SKILL.md` |
| tinystruct-patterns | Expert guidance for developing with the tinystruct Java framework. Use when working on the tinystruct codebase or any project built on tinystruct — including creating Application... | `skills/testing/tinystruct-patterns/SKILL.md` |
| verification-loop | A comprehensive verification system for Claude Code sessions. Use when verifying a Claude Code session's work before claiming it is complete. | `skills/testing/verification-loop/SKILL.md` |
| windows-desktop-e2e | E2E testing for Windows native desktop apps (WPF, WinForms, Win32/MFC, Qt) using pywinauto and Windows UI Automation. Use when writing E2E tests for a Windows native desktop app w... | `skills/testing/windows-desktop-e2e/SKILL.md` |

### data

| Skill | Description | Path |
|---|---|---|
| clickhouse-io | ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. Use when writing ClickHouse schemas or... | `skills/data/clickhouse-io/SKILL.md` |
| connections-optimizer | Reorganize the user's X and LinkedIn network with review-first pruning, add/follow recommendations, and channel-specific warm outreach drafted in the user's real voice. Use when t... | `skills/data/connections-optimizer/SKILL.md` |
| scientific-pkg-gget | gget CLI and Python workflow for quick genomic database queries, sequence lookup, BLAST-style searches, enrichment checks, and reproducible bioinformatics evidence logs. Use when... | `skills/data/scientific-pkg-gget/SKILL.md` |
| social-graph-ranker | Weighted social-graph ranking for warm intro discovery, bridge scoring, and network gap analysis across X and LinkedIn. Use when the user wants the reusable graph-ranking engine i... | `skills/data/social-graph-ranker/SKILL.md` |

### design

| Skill | Description | Path |
|---|---|---|
| animate | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, w... | `skills/design/animate/SKILL.md` |
| animate-expo | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties... | `skills/design/animate-expo/SKILL.md` |
| animation-vocabulary | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the iOS rubber-b... | `skills/design/animation-vocabulary/SKILL.md` |
| antislop-code | Code comment hygiene for AI coding agents: remove generic AI-slop comments, keep the valuable ones, never touch the code. Load with the core. | `skills/design/antislop-code/SKILL.md` |
| antislop-human | Human and accessibility skill for antislop. Contrast, keyboard, focus, states, and interaction affordances for real people. Includes the contrast checker. Load with the core. | `skills/design/antislop-human/SKILL.md` |
| antislop-layoutmobile | Mobile layout skill for antislop. Use for layouts that reflow across screen sizes, phone to desktop: grids, overflow, tap targets. Load with the core. | `skills/design/antislop-layoutmobile/SKILL.md` |
| antislop-pixel | Reproduce a web UI 1:1 (Reference Website) or extract a measured Design System spec (design.md) from Screenshots (single or multi-state), Live Links, or Screen Recordings. Runs St... | `skills/design/antislop-pixel/SKILL.md` |
| apple-design | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet inte... | `skills/design/apple-design/SKILL.md` |
| ask-sonner | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting toasts, st... | `skills/design/ask-sonner/SKILL.md` |
| autonomous-loops | Patterns and architectures for autonomous Claude Code loops — from simple sequential pipelines to RFC-driven multi-agent DAG systems. Retained for compatibility only: when new aut... | `skills/design/autonomous-loops/SKILL.md` |
| codebase-onboarding | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions, and a starter CLAUDE.md. Use when joining a new pro... | `skills/design/codebase-onboarding/SKILL.md` |
| configure-ecc | Guide ECC installation, update, or reconfiguration from inside Claude Code, Codex, or Kimi while respecting each harness's real plugin, scope, and hook capabilities. | `skills/design/configure-ecc/SKILL.md` |
| dmux-workflows | Multi-agent orchestration using dmux (tmux pane manager for AI agents). Patterns for parallel agent workflows across Claude Code, Codex, OpenCode, and other harnesses. Use when ru... | `skills/design/dmux-workflows/SKILL.md` |
| ecc-recipes | Map a described workflow to the right ECC command-GROUP with run-order and stop condition, and browse all command-group recipe families. Adds a family-grouping + run-order + when-... | `skills/design/ecc-recipes/SKILL.md` |
| emil-design-eng | This skill encodes Emil Kowalski's philosophy on UI polish, component design, animation decisions, and the invisible details that make software feel great. | `skills/design/emil-design-eng/SKILL.md` |
| fal-ai-media | Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-video (Seedance, Kling, Veo 3), text-to-speech (CSM-1B), and v... | `skills/design/fal-ai-media/SKILL.md` |
| find-animation-opportunities | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. Read-only; it proposes motion with exact values, it does not implement it.... | `skills/design/find-animation-opportunities/SKILL.md` |
| gsap-core | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user... | `skills/design/gsap-core/SKILL.md` |
| gsap-core-collection | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user... | `skills/design/gsap-core-collection/SKILL.md` |
| gsap-frameworks | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, Sve... | `skills/design/gsap-frameworks/SKILL.md` |
| gsap-frameworks-collection | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, Sve... | `skills/design/gsap-frameworks-collection/SKILL.md` |
| gsap-performance | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks a... | `skills/design/gsap-performance/SKILL.md` |
| gsap-performance-collection | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks a... | `skills/design/gsap-performance-collection/SKILL.md` |
| gsap-plugins | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEa... | `skills/design/gsap-plugins/SKILL.md` |
| gsap-plugins-collection | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEa... | `skills/design/gsap-plugins-collection/SKILL.md` |
| gsap-react | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or clea... | `skills/design/gsap-react/SKILL.md` |
| gsap-react-collection | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or clea... | `skills/design/gsap-react-collection/SKILL.md` |
| gsap-scrolltrigger | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or... | `skills/design/gsap-scrolltrigger/SKILL.md` |
| gsap-scrolltrigger-collection | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or... | `skills/design/gsap-scrolltrigger-collection/SKILL.md` |
| gsap-timeline | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about a... | `skills/design/gsap-timeline/SKILL.md` |
| gsap-timeline-collection | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about a... | `skills/design/gsap-timeline-collection/SKILL.md` |
| gsap-utils | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random,... | `skills/design/gsap-utils/SKILL.md` |
| gsap-utils-collection | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random,... | `skills/design/gsap-utils-collection/SKILL.md` |
| image-logo-icons | Generate structured image prompts for brand visuals: logos, UI icons, favicons/PWA icons, featured blog images, and Open Graph social cards. Use when users ask to design or iterat... | `skills/design/image-logo-icons/SKILL.md` |
| improve-animations | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper mod... | `skills/design/improve-animations/SKILL.md` |
| liquid-glass-design | iOS 26 Liquid Glass design system — dynamic glass material with blur, reflection, and interactive morphing for SwiftUI, UIKit, and WidgetKit. Use when building iOS 26 Liquid Glass... | `skills/design/liquid-glass-design/SKILL.md` |
| manim-video | Build reusable Manim explainers for technical concepts, graphs, system diagrams, and product walkthroughs, then hand off to the wider ECC video stack if needed. Use when the user... | `skills/design/manim-video/SKILL.md` |
| motion-advanced | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API... | `skills/design/motion-advanced/SKILL.md` |
| motion-foundations | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. Foundation layer — all other... | `skills/design/motion-foundations/SKILL.md` |
| motion-patterns | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens... | `skills/design/motion-patterns/SKILL.md` |
| orch-add-feature | Orchestrate building a brand-new feature end to end — research, plan, TDD implementation, review, and gated commit — by delegating each phase to the matching ECC agent. Use when a... | `skills/design/orch-add-feature/SKILL.md` |
| pick-ui-library | Pick the right library for a given frontend task from a curated, opinionated list — numbers, OTP inputs, charts, command menus, virtualization, drag and drop, toasts, state, styli... | `skills/design/pick-ui-library/SKILL.md` |
| prototype | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. Onl... | `skills/design/prototype/SKILL.md` |
| remotion-video-creation | Best practices for Remotion - Video creation in React. 29 domain-specific rules covering 3D, animations, audio, captions, charts, transitions, and more. Use when building video in... | `skills/design/remotion-video-creation/SKILL.md` |
| review-animations | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. | `skills/design/review-animations/SKILL.md` |
| saas-product-ui-system | Canonical SaaS product UI skill for designing, reviewing, or implementing calm, premium, production-ready interfaces across dashboards, settings, admin/runtime screens, editors, b... | `skills/design/saas-product-ui-system/SKILL.md` |
| saas-ui-ux-designer-skill-typography-flex | Typography-first SaaS UI/UX workflow for internal product screens and components. Use when designing or refactoring dashboards, settings pages, editors, builders, tables, or modal... | `skills/design/saas-ui-ux-designer-skill-typography-flex/SKILL.md` |
| saas-ui-ux-designer-with-flex | Full-system SaaS UI/UX design workflow for product interfaces that should feel premium, calm, structured, responsive, and production-ready. Use when designing or refactoring dashb... | `skills/design/saas-ui-ux-designer-with-flex/SKILL.md` |
| taste | A creative-direction (taste) layer for music videos and short-form edits in the angelcore / cloud-trance / hyperpop visual family. Distills a named-genre aesthetic vocabulary, a m... | `skills/design/taste/SKILL.md` |
| taste-application | Generate new video against a distilled style pack and cut it into a finished piece - plan takes from the reference's cut rhythm, generate on fal, grade with the pack's measured LU... | `skills/design/taste-application/SKILL.md` |
| taste-distillation | Measure a set of reference videos into a reusable style pack - colour grade as a 3D LUT, cut rhythm as a shot-length distribution, hero stills, screen-blend overlay plates, and a... | `skills/design/taste-distillation/SKILL.md` |
| tasteforge-video | Use for file-driven multimodal image, video, and 3D-asset discovery; taste interviews; distill or apply workflows; style-pack validation; editable EDL/FCPXML export; provenance au... | `skills/design/tasteforge-video/SKILL.md` |
| ui-ux-design-system | Premium neutral-first UI/UX design system and frontend workflow for product interfaces. Use when designing or reviewing pages, components, dashboards, settings screens, editors, f... | `skills/design/ui-ux-design-system/SKILL.md` |
| video-editing | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from raw capture through FFmpeg, Remotion, ElevenLabs, fal.ai,... | `skills/design/video-editing/SKILL.md` |
| write-swift | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protoc... | `skills/design/write-swift/SKILL.md` |

### docs

| Skill | Description | Path |
|---|---|---|
| Obsidian-Vault-Architect-and-Knowledge-Gardener | Agent skill: Obsidian-Vault-Architect-and-Knowledge-Gardener. | `skills/docs/Obsidian-Vault-Architect-and-Knowledge-Gardener/SKILL.md` |
| Persian-Audiobook-Casting-Director | Agent skill: Persian-Audiobook-Casting-Director. | `skills/docs/Persian-Audiobook-Casting-Director/SKILL.md` |
| accessibility | Design, implement, and audit inclusive digital products using WCAG 2.2 Level AA. Use when building or auditing UI that must meet WCAG 2.2 Level AA, or when reviewing a change for... | `skills/docs/accessibility/SKILL.md` |
| ai-systems-architect | Principal AI Systems Architect and up-to-date AI researcher specializing in production RAG architectures, AI agents (state machines, tool calling, MCP), local/on-premises LLM infr... | `skills/docs/ai-systems-architect/SKILL.md` |
| antislop-copywriting | Copy and text skill for antislop. Use when writing or editing prose: headlines, tone, CTAs, and anti-AI-writing patterns. Load with the core. | `skills/docs/antislop-copywriting/SKILL.md` |
| article-writing | Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. Use when the... | `skills/docs/article-writing/SKILL.md` |
| defuddle | Extract clean Markdown from HTML pages with Defuddle CLI. | `skills/docs/defuddle/SKILL.md` |
| doc-structure-mindmap | Turn PDFs/docs into structured mind maps (Markdown + self-contained HTML) and restructure messy Markdown files in place. Use when asked to mind-map a book/PDF, extract key command... | `skills/docs/doc-structure-mindmap/SKILL.md` |
| docx | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Triggers include: any mention of 'Word do... | `skills/docs/docx/SKILL.md` |
| error-handling | Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit breakers, and user-facing error messages. Use when de... | `skills/docs/error-handling/SKILL.md` |
| esign-field-placement | Deterministic method for placing signature, date, and text fields in a web e-signature composer through a browser automation session, using a fixed signature page, numeric Locatio... | `skills/docs/esign-field-placement/SKILL.md` |
| hallmark | Anti-AI-slop design skill for greenfield pages, audits, redesigns, and design extraction from URLs or screenshots. Use when the user asks to build a new app or landing page, wants... | `skills/docs/hallmark/SKILL.md` |
| investor-materials | Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. Use when the user needs investor-facing documents... | `skills/docs/investor-materials/SKILL.md` |
| json-canvas | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with .canvas files, creating visual canvases, mind maps, flowcharts, or wh... | `skills/docs/json-canvas/SKILL.md` |
| knap | Render Markdown from templates and structured data using Knap CLI. Use when the user asks to apply a Knap template, turn JSON or CSV data into notes, batch-generate Markdown files... | `skills/docs/knap/SKILL.md` |
| living-docs-governance | Keep a long-lived project's documentation from rotting by assigning existing project docs clear constitution, map, status, and history roles, then wiring the active agent harness... | `skills/docs/living-docs-governance/SKILL.md` |
| make-interfaces-feel-better | Apply concrete design-engineering details that make interfaces feel polished. Use when reviewing or improving UI spacing, typography, borders, shadows, motion, hit areas, icons, t... | `skills/docs/make-interfaces-feel-better/SKILL.md` |
| master-agreement-generator | Generate review drafts of counterparty master agreements from one template plus a JSON spec, with role-selected clauses and a Schedule A workflow limited to the executed agreement... | `skills/docs/master-agreement-generator/SKILL.md` |
| nutrient-document-processing | Process, convert, OCR, extract, redact, sign, and fill documents using the Nutrient DWS API. Works with PDFs, DOCX, XLSX, PPTX, HTML, and images. Use when converting, OCRing, extr... | `skills/docs/nutrient-document-processing/SKILL.md` |
| obsidian-bases | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base files, creating database-like views of notes, or when the us... | `skills/docs/obsidian-bases/SKILL.md` |
| obsidian-cli | Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, properties, and more. Also supports plugin and theme development with comman... | `skills/docs/obsidian-cli/SKILL.md` |
| obsidian-markdown | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax. Use when working with .md files in Obsidian, or when t... | `skills/docs/obsidian-markdown/SKILL.md` |
| obsidian-markdown-reference | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax. Use when working with .md files in Obsidian, or when t... | `skills/docs/obsidian-markdown-reference/SKILL.md` |
| obsidian-missing-note-builder | Build out the notes a vault links to but never wrote. Use when [[wiki links]] point to non-existent notes, when a MOC or index references unwritten subjects, or when asked to "cre... | `skills/docs/obsidian-missing-note-builder/SKILL.md` |
| obsidian-note-writer | Write, structure, and create Markdown notes that adhere to the user's specific Obsidian vault structure, PARA convention, YAML frontmatter properties, and bi-directional WikiLinki... | `skills/docs/obsidian-note-writer/SKILL.md` |
| pdf | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, split... | `skills/docs/pdf/SKILL.md` |
| persian-docx-standardizer | Standardize Persian RTL .docx files to SuperMind house style (Parastoo 13pt, true RTL, Persian-digit numbering). Use for audit-fix-verify of Persian Word docs with python-docx. | `skills/docs/persian-docx-standardizer/SKILL.md` |
| videodb | See, Understand, Act on video and audio. See- ingest from local files, URLs, RTSP/live feeds, or live record desktop; return realtime context and playable stream links. Understand... | `skills/docs/videodb/SKILL.md` |
| visa-doc-translate | Translate visa application documents (images) to English and create a bilingual PDF with original and translation. Use when visa application document images must be translated to... | `skills/docs/visa-doc-translate/SKILL.md` |

### productivity

| Skill | Description | Path |
|---|---|---|
| automation-audit-ops | Evidence-first automation inventory and overlap audit workflow for ECC. Use when the user wants to know which jobs, hooks, connectors, MCP servers, or wrappers are live, broken, r... | `skills/productivity/automation-audit-ops/SKILL.md` |
| content-engine | Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform campaigns. Use when the user wants social posts, threads, scrip... | `skills/productivity/content-engine/SKILL.md` |
| finance-billing-ops | Evidence-first revenue, pricing, refunds, team-billing, and billing-model truth workflow for ECC. Use when the user wants a sales snapshot, pricing comparison, duplicate-charge di... | `skills/productivity/finance-billing-ops/SKILL.md` |
| inventory-demand-planning | > | `skills/productivity/inventory-demand-planning/SKILL.md` |
| ito-baskets | Read-only Itô basket and prediction-market data skill. Index the live basket catalog, compare a basket against user-supplied research or a watchlist, build a source-grounded marke... | `skills/productivity/ito-baskets/SKILL.md` |
| ito-compute | Query live GPU inventory, submit an authenticated Itô fixed-rate RFQ, inspect RFQ or procurement status, revoke device credentials, and run explicitly gated node qualification thr... | `skills/productivity/ito-compute/SKILL.md` |
| mailtrap-email-integration | Guides agents through integrating transactional email sending via Mailtrap's Email API, including sandbox testing, domain verification, and API authentication. Use when implementi... | `skills/productivity/mailtrap-email-integration/SKILL.md` |
| messages-ops | Evidence-first live messaging workflow for ECC. Use when the user wants to read texts or DMs, recover a recent one-time code, inspect a thread before replying, or prove which mess... | `skills/productivity/messages-ops/SKILL.md` |
| nasiko-control-plane | Use the experimental Nasiko CLI lifecycle bridge for pinned installation, read-only status, and qualified uninstall with explicit consent and telemetry and secrets boundaries. | `skills/productivity/nasiko-control-plane/SKILL.md` |
| operator-approval-loop | Operator approval contract with internal filing notices for agent-drafted outbound messages, hashed drafts, epoch-keyed decisions, durable delivery claims and receipts, and a pre-... | `skills/productivity/operator-approval-loop/SKILL.md` |
| orch-build-mvp | Orchestrate bootstrapping a working MVP from a design or spec document — ingest the doc, plan thin vertical slices, scaffold the first end-to-end slice, then TDD-implement, review... | `skills/productivity/orch-build-mvp/SKILL.md` |
| orch-change-feature | Orchestrate altering an existing, working feature to new desired behavior — update its tests to the new spec, change the implementation to match, review, and gated commit. Use whe... | `skills/productivity/orch-change-feature/SKILL.md` |
| orch-pipeline | Shared orchestration engine for the orch-* skill family. Defines the gated Research-Plan-TDD-Review-Commit pipeline, the size classifier, the agent map, and the two human gates th... | `skills/productivity/orch-pipeline/SKILL.md` |
| parallel-execution-optimizer | Use when the user wants a task done much faster through parallel work, concurrent agents, batched tool calls, isolated worktrees, or many independent verification lanes without lo... | `skills/productivity/parallel-execution-optimizer/SKILL.md` |
| personal-context | Load the user's personal operating context (context.md) at the start of a session and follow its agent behavior rules and working modes. | `skills/productivity/personal-context/SKILL.md` |
| plan-canvas | Open plans and HTML artifacts in a local browser canvas where the human annotates elements, chats, and approves or requests changes without leaving the page. Use when presenting a... | `skills/productivity/plan-canvas/SKILL.md` |
| plan-orchestrate | Read a plan document, decompose it into steps, design a per-step agent chain from the ECC catalogue, and emit ready-to-paste /orchestrate custom prompts. Generative only — never i... | `skills/productivity/plan-orchestrate/SKILL.md` |
| production-audit | Local-evidence production readiness audit for shipped apps, pre-launch reviews, post-merge checks, and "what breaks in prod?" questions without sending repo data to an external au... | `skills/productivity/production-audit/SKILL.md` |
| production-scheduling | > | `skills/productivity/production-scheduling/SKILL.md` |
| project-flow-ops | Operate execution flow across GitHub and Linear by triaging issues and pull requests, linking active work, and keeping GitHub public-facing while Linear remains the internal execu... | `skills/productivity/project-flow-ops/SKILL.md` |
| project-telos | Deep "telos" audit of a codebase. Infers what the project truly is and why it exists (philosophical, business, statistical and technical definition) from the docs, the code and th... | `skills/productivity/project-telos/SKILL.md` |
| quality-nonconformance | > | `skills/productivity/quality-nonconformance/SKILL.md` |
| returns-reverse-logistics | > | `skills/productivity/returns-reverse-logistics/SKILL.md` |
| social-publisher | Agent-driven scheduling and publishing of social media posts across 13 platforms via SocialClaw. Use when the user wants to publish to X, LinkedIn, Instagram, Facebook Pages, TikT... | `skills/productivity/social-publisher/SKILL.md` |
| strategic-compact | Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction. Use when a session is approaching a context... | `skills/productivity/strategic-compact/SKILL.md` |

### research

| Skill | Description | Path |
|---|---|---|
| competitive-platform-analysis | >- | `skills/research/competitive-platform-analysis/SKILL.md` |
| competitive-report-structure | >- | `skills/research/competitive-report-structure/SKILL.md` |
| documentation-lookup | Use up-to-date library and framework docs via Context7 MCP instead of training data. Activates for setup questions, API references, code examples, or when the user names a framewo... | `skills/research/documentation-lookup/SKILL.md` |
| exa-search | Neural search via Exa MCP for web, code, and company research. Use when the user needs web search, code examples, company intel, people lookup, or AI-powered deep research with Ex... | `skills/research/exa-search/SKILL.md` |
| fact-and-claim-auditor | Audit drafts for factual accuracy risks, unsupported claims, fabricated citations, misleading certainty, and missing attribution before publication. | `skills/research/fact-and-claim-auditor/SKILL.md` |
| investor-outreach | Draft cold emails, warm intro blurbs, follow-ups, update emails, and investor communications for fundraising. Use when the user wants outreach to angels, VCs, strategic investors,... | `skills/research/investor-outreach/SKILL.md` |
| iterative-retrieval | Pattern for progressively refining context retrieval to solve the subagent context problem. Use when a subagent lacks the context it needs and retrieval must be refined across pas... | `skills/research/iterative-retrieval/SKILL.md` |
| lead-intelligence | AI-native lead intelligence and outreach pipeline. Replaces Apollo, Clay, and ZoomInfo with agent-powered signal scoring, mutual ranking, warm path discovery, source-derived voice... | `skills/research/lead-intelligence/SKILL.md` |
| market-research | Conduct market research, competitive analysis, investor due diligence, and industry intelligence with source attribution and decision-oriented summaries. Use when the user wants m... | `skills/research/market-research/SKILL.md` |
| marketing-campaign | End-to-end marketing campaign planning and execution. Covers audience research, positioning, campaign angle definition, landing page copy, email sequences, social posts, ad copy,... | `skills/research/marketing-campaign/SKILL.md` |
| recursive-decision-ledger | Use when the user asks for repeated rollouts, marked decision processes, high-dimensional search, stochastic optimization, local-optima exploration, ensemble comparison, or recurs... | `skills/research/recursive-decision-ledger/SKILL.md` |
| research-ops | Evidence-first current-state research workflow for ECC. Use when the user wants fresh facts, comparisons, enrichment, or a recommendation built from current public evidence and an... | `skills/research/research-ops/SKILL.md` |
| scientific-db-pubmed-database | Direct PubMed and NCBI E-utilities search workflows for biomedical literature, MeSH queries, PMID lookup, citation retrieval, and API-backed literature monitoring. Use when a task... | `skills/research/scientific-db-pubmed-database/SKILL.md` |
| scientific-db-uspto-database | USPTO patent and trademark data workflow for official record lookup, PatentSearch queries, TSDR checks, assignment data, and reproducible IP research logs. Use when a task needs o... | `skills/research/scientific-db-uspto-database/SKILL.md` |
| scientific-thinking-literature-review | Systematic literature-review workflow for academic, biomedical, technical, and scientific topics, including search planning, source screening, synthesis, citation checks, and evid... | `skills/research/scientific-thinking-literature-review/SKILL.md` |
| scientific-thinking-scholar-evaluation | Structured scholarly-work evaluation for papers, proposals, literature reviews, methods sections, evidence quality, citation support, and research-writing feedback. Use when evalu... | `skills/research/scientific-thinking-scholar-evaluation/SKILL.md` |
| search-first | Research-before-coding workflow. Search for existing tools, libraries, and patterns before writing custom code. Invokes the researcher agent. | `skills/research/search-first/SKILL.md` |
| seo | Audit, plan, and implement SEO improvements across technical SEO, on-page optimization, structured data, Core Web Vitals, and content strategy. Use when the user wants better sear... | `skills/research/seo/SKILL.md` |
| x-api | X/Twitter API integration for posting tweets, threads, reading timelines, search, and analytics. Covers OAuth auth patterns, rate limits, and platform-native content posting. Use... | `skills/research/x-api/SKILL.md` |

### security

| Skill | Description | Path |
|---|---|---|
| evm-token-decimals | Prevent silent decimal mismatch bugs across EVM chains. Covers runtime decimal lookup, chain-aware caching, bridged-token precision drift, and safe normalization for bots, dashboa... | `skills/security/evm-token-decimals/SKILL.md` |
| gateguard | Fact-forcing gate that blocks Edit/Write/Bash (including MultiEdit) and demands concrete investigation (importers, data schemas, user instruction) before allowing the action. Meas... | `skills/security/gateguard/SKILL.md` |
| general-security | Auditing for unsafe code and secrets. | `skills/security/general-security/SKILL.md` |
| perl-security | Comprehensive Perl security covering taint mode, input validation, safe process execution, DBI parameterized queries, web security (XSS/SQLi/CSRF), and perlcritic security policie... | `skills/security/perl-security/SKILL.md` |
| quarkus-security | Quarkus Security best practices for authentication, authorization, JWT/OIDC, RBAC, input validation, CSRF, secrets management, and dependency security. Use when reviewing Quarkus... | `skills/security/quarkus-security/SKILL.md` |
| security-bounty-hunter | Hunt for exploitable, bounty-worthy security issues in repositories. Focuses on remotely reachable vulnerabilities that qualify for real reports instead of noisy local-only findin... | `skills/security/security-bounty-hunter/SKILL.md` |
| security-review | Use this skill when adding authentication, handling user input, working with secrets, creating API endpoints, or implementing payment/sensitive features. Provides comprehensive se... | `skills/security/security-review/SKILL.md` |
| security-scan | Scan your Claude Code configuration (.claude/ directory) for security vulnerabilities, misconfigurations, and injection risks using AgentShield. Checks CLAUDE.md, settings.json, M... | `skills/security/security-scan/SKILL.md` |
| springboot-security | Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. Use when reviewing Spring... | `skills/security/springboot-security/SKILL.md` |

### meta

| Skill | Description | Path |
|---|---|---|
| agent-architecture-audit | Full-stack diagnostic for agent and LLM applications. Audits the 12-layer agent stack for wrapper regression, memory pollution, tool discipline failures, hidden repair loops, and... | `skills/meta/agent-architecture-audit/SKILL.md` |
| agent-eval | Head-to-head comparison of coding agents (Claude Code, Aider, Codex, etc.) on custom tasks with pass rate, cost, time, and consistency metrics. Use when choosing between coding ag... | `skills/meta/agent-eval/SKILL.md` |
| agent-harness-construction | Design and optimize AI agent action spaces, tool definitions, and observation formatting for higher completion rates. Use when defining or revising an agent's tool set, action spa... | `skills/meta/agent-harness-construction/SKILL.md` |
| agent-introspection-debugging | Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection reports. Use when an agent run fails and you need a reprod... | `skills/meta/agent-introspection-debugging/SKILL.md` |
| agent-self-evaluation | Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability, conciseness — with concrete evidence per cri... | `skills/meta/agent-self-evaluation/SKILL.md` |
| agent-sort | Build an evidence-backed ECC install plan for a specific repo by sorting skills, commands, rules, hooks, and extras into DAILY vs LIBRARY buckets using parallel repo-aware review... | `skills/meta/agent-sort/SKILL.md` |
| agentic-os | Build persistent multi-agent operating systems on Claude Code. Covers kernel architecture, specialist agents, slash commands, file-based memory, scheduled automation, and state ma... | `skills/meta/agentic-os/SKILL.md` |
| architecture-decision-records | Capture architectural decisions made during Claude Code sessions as structured ADRs. Auto-detects decision moments, records context, alternatives considered, and rationale. Mainta... | `skills/meta/architecture-decision-records/SKILL.md` |
| autonomous-agent-harness | Transform Claude Code into a fully autonomous agent system with persistent memory, scheduled operations, computer use, and task queuing. Replaces standalone agent frameworks (Herm... | `skills/meta/autonomous-agent-harness/SKILL.md` |
| config-gc | Garbage collection for your Claude Code configuration. Periodically scans ~/.claude (skills, memory, hooks, permissions, MCP servers, caches) for redundant, stale, orphaned, or lo... | `skills/meta/config-gc/SKILL.md` |
| context-budget | Audits Claude Code context window consumption across agents, skills, MCP servers, and rules. Identifies bloat, redundant components, and produces prioritized token-savings recomme... | `skills/meta/context-budget/SKILL.md` |
| ecc-guide | Guide users through ECC's current agents, skills, commands, hooks, rules, install profiles, and project onboarding by reading the live repository surface before answering. | `skills/meta/ecc-guide/SKILL.md` |
| flox-environments | Create reproducible, cross-platform (macOS/Linux) development environments with Flox, a declarative Nix-based environment manager. Use when setting up project toolchains for any l... | `skills/meta/flox-environments/SKILL.md` |
| intent-driven-development | Turn ambiguous or high-impact product and engineering changes into scoped, verifiable acceptance criteria before or alongside implementation. Use when a user asks to clarify a fea... | `skills/meta/intent-driven-development/SKILL.md` |
| repo-scan | Bootstrap pointer that installs the external repo-scan skill from a pinned, reviewable commit. Use when repo-scan must be installed before running its cross-stack source-code asse... | `skills/meta/repo-scan/SKILL.md` |
| rules-distill | Scan skills to extract cross-cutting principles and distill them into rules — append, revise, or create new rule files. Use when the same principle keeps recurring across skills a... | `skills/meta/rules-distill/SKILL.md` |
| skill-comply | Visualize whether skills, rules, and agent definitions are actually followed — auto-generates scenarios at 3 prompt strictness levels, runs agents, classifies behavioral sequences... | `skills/meta/skill-comply/SKILL.md` |
| skill-creator | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run... | `skills/meta/skill-creator/SKILL.md` |
| skill-optimizer | Use when analyzing repeated workflows (coding ,content-creating ,searching ,etc..) to extract reusable skills or auditing existing skills for quality and completeness. | `skills/meta/skill-optimizer/SKILL.md` |
| skill-scout | Search existing local, marketplace, GitHub, and web skill sources before creating a new skill. Use when the user wants to create, build, fork, or find a skill for a workflow. | `skills/meta/skill-scout/SKILL.md` |
| skill-stocktake | Use when auditing Claude skills and commands for quality. Supports Quick Scan (changed skills only) and Full Stocktake modes with sequential subagent batch evaluation. | `skills/meta/skill-stocktake/SKILL.md` |
| workspace-surface-audit | Audit the active repo, MCP servers, plugins, connectors, env surfaces, and harness setup, then recommend the highest-value ECC-native skills, hooks, agents, and operator workflows... | `skills/meta/workspace-surface-audit/SKILL.md` |

<!-- SKILLS-INDEX:END -->



## Skill anatomy

Each skill is one directory:

```text
skills/<category>/<skill-name>/
├── SKILL.md
├── scripts/       optional
├── references/    optional
└── assets/        optional
```

`SKILL.md` requires this frontmatter:

```yaml
---
name: skill-name
description: One-line description of when and how an agent should use the skill.
category: backend
---
```

The `name` must match the folder name, `category` must match its parent category, and folder names must be unique across the repository.

## Contributing and maintenance

1. Choose the skill's primary category.
2. Create `skills/<category>/<skill-name>/SKILL.md`.
3. Keep optional resources inside that skill directory and use relative references.
4. Use lowercase kebab-case for folder and skill names.
5. Run `python3 scripts/validate.py`.
6. Run `python3 scripts/generate-index.py`.
7. Review the generated README diff.

Moves and renames should use `git mv`. Update frontmatter and in-repo relative links after a move. 

## Scripts

- `python3 scripts/generate-index.py` — regenerate the README skills index.
- `python3 scripts/generate-index.py --check` — fail if the README index is stale.
- `python3 scripts/validate.py` — validate layout, frontmatter, categories, and unique names.
