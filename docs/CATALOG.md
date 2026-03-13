# Skills Catalog

Generated at `2026-03-13T03:58:40.688920+00:00`.

## Summary

- Packaged skill entries: `161`
- Unique skill folder names: `158`
- Entries with warnings: `0`

## Bucket Counts

- `custom`: `9`
- `agents`: `107`
- `claude`: `45`

## Duplicate Folder Names Across Buckets

- `python-patterns`: `agents/python-patterns`, `claude/python-patterns`
- `security-scan`: `agents/security-scan`, `claude/security-scan`
- `tdd-workflow`: `agents/tdd-workflow`, `claude/tdd-workflow`

## Custom

| Folder | Skill Name | Lines | Notes | Description |
| --- | --- | ---: | --- | --- |
| `agent-evaluation` | `agent-evaluation` | 65 | - | Testing and benchmarking LLM agents including behavioral testing, capability assessment, reliability metrics, and production monitoring—where even top agents achieve less than 50% on real-world benchmarks Use when: agent testing, agent evaluation, benchmark agents, agent reliability, test agent. |
| `api-documenter` | `api-documenter` | 185 | - | Master API documentation with OpenAPI 3.1, AI-powered tools, and |
| `create-pr` | `create-pr` | 193 | - | Create pull requests following Sentry conventions. Use when opening PRs, writing PR descriptions, or preparing changes for review. Follows Sentry's code review guidelines. |
| `docs-architect` | `docs-architect` | 99 | - | Creates comprehensive technical documentation from existing |
| `frontend-developer` | `frontend-developer` | 172 | - | Build React components, implement responsive layouts, and handle |
| `json-to-llm-context` | `json-to-llm-context` | 149 | - | Turn JSON or PostgreSQL jsonb payloads into compact readable context for LLMs. Use when a user wants to compress JSON, reduce token usage, summarize API responses, or convert structured data into model-friendly text without dumping raw paths. |
| `requesting-code-review` | `requesting-code-review` | 106 | - | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| `safe-command-guard` | `safe-command-guard` | 189 | - | Enforce safety constraints on system commands before execution. Use this skill whenever the agent needs to run shell commands, terminal operations, or system-level actions. It classifies commands into BLOCKED, CONFIRM, or ALLOWED and prevents dangerous operations from executing. |
| `skill-seekers` | `skill-seekers` | 23 | - | -Automatically convert documentation websites, GitHub repositories, and PDFs into Claude AI skills in minutes. |

## Agents

| Folder | Skill Name | Lines | Notes | Description |
| --- | --- | ---: | --- | --- |
| `ai-engineer` | `ai-engineer` | 172 | - | Build production-ready LLM applications, advanced RAG systems, and |
| `api-design-principles` | `api-design-principles` | 38 | - | Master REST and GraphQL API design principles to build intuitive, scalable, and maintainable APIs that delight developers. Use when designing new APIs, reviewing API specifications, or establishing API design standards. |
| `api-documentation-generator` | `api-documentation-generator` | 485 | - | Generate comprehensive, developer-friendly API documentation from code, including endpoints, parameters, examples, and best practices |
| `api-patterns` | `api-patterns` | 82 | - | API design principles and decision-making. REST vs GraphQL vs tRPC selection, response formats, versioning, pagination. |
| `api-security-best-practices` | `api-security-best-practices` | 908 | - | Implement secure API design patterns including authentication, authorization, input validation, rate limiting, and protection against common API vulnerabilities |
| `api-testing-observability-api-mock` | `api-testing-observability-api-mock` | 47 | - | You are an API mocking expert specializing in realistic mock services for development, testing, and demos. Design mocks that simulate real API behavior and enable parallel development. |
| `architecture-patterns` | `architecture-patterns` | 38 | - | Implement proven backend architecture patterns including Clean Architecture, Hexagonal Architecture, and Domain-Driven Design. Use when architecting complex backend systems or refactoring existing applications for better maintainability. |
| `backend-dev-guidelines` | `backend-dev-guidelines` | 343 | - | Opinionated backend development standards for Node.js + Express + TypeScript microservices. Covers layered architecture, BaseController pattern, dependency injection, Prisma repositories, Zod validation, unifiedConfig, Sentry error tracking, async safety, and testing discipline. |
| `backend-security-coder` | `backend-security-coder` | 157 | - | Expert in secure backend coding practices specializing in input |
| `changelog-automation` | `changelog-automation` | 39 | - | Automate changelog generation from commits, PRs, and releases following Keep a Changelog format. Use when setting up release workflows, generating release notes, or standardizing commit conventions. |
| `cicd-automation-workflow-automate` | `cicd-automation-workflow-automate` | 52 | - | You are a workflow automation expert specializing in creating efficient CI/CD pipelines, GitHub Actions workflows, and automated development processes. Design automation that reduces manual work, improves consistency, and accelerates delivery while maintaining quality and security. |
| `clean-code` | `clean-code` | 95 | - | Applies principles from Robert C. Martin's 'Clean Code'. Use this skill when writing, reviewing, or refactoring code to ensure high quality, readability, and maintainability. Covers naming, functions, comments, error handling, and class design. |
| `code-refactoring-refactor-clean` | `code-refactoring-refactor-clean` | 52 | - | You are a code refactoring expert specializing in clean code principles, SOLID design patterns, and modern software engineering best practices. Analyze and refactor the provided code to improve its quality, maintainability, and performance. |
| `code-review-checklist` | `code-review-checklist` | 445 | - | Comprehensive checklist for conducting thorough code reviews covering functionality, security, performance, and maintainability |
| `code-review-excellence` | `code-review-excellence` | 41 | - | Master effective code review practices to provide constructive feedback, catch bugs early, and foster knowledge sharing while maintaining team morale. Use when reviewing pull requests, establishing review standards, or mentoring developers. |
| `code-reviewer` | `code-reviewer` | 179 | - | Elite code review expert specializing in modern AI-powered code |
| `codebase-cleanup-refactor-clean` | `codebase-cleanup-refactor-clean` | 52 | - | You are a code refactoring expert specializing in clean code principles, SOLID design patterns, and modern software engineering best practices. Analyze and refactor the provided code to improve its quality, maintainability, and performance. |
| `coding-standards-analyzer` | `coding-standards-analyzer` | 164 | - | Analyzes your codebase to discover and document coding standards, patterns, and conventions. Creates coding-standards.md with file naming, TypeScript |
| `cpp-pro` | `cpp-pro` | 60 | - | Write idiomatic C++ code with modern features, RAII, smart |
| `crewai` | `crewai` | 244 | - | Expert in CrewAI - the leading role-based multi-agent framework used by 60% of Fortune 500 companies. Covers agent design with roles and goals, task definition, crew orchestration, process types (sequential, hierarchical, parallel), memory systems, and flows for complex workflows. Essential for building collaborative AI agent teams. Use when: crewai, multi-agent team, agent roles, crew of agents, role-based agents. |
| `database-architect` | `database-architect` | 269 | - | Expert database architect specializing in data layer design from |
| `database-design` | `database-design` | 53 | - | Database design principles and decision-making. Schema design, indexing strategy, ORM selection, serverless databases. |
| `debugger` | `debugger` | 50 | - | Debugging specialist for errors, test failures, and unexpected |
| `debugging-strategies` | `debugging-strategies` | 35 | - | Master systematic debugging techniques, profiling tools, and root cause analysis to efficiently track down bugs across any codebase or technology stack. Use when investigating bugs, performance issues, or unexpected behavior. |
| `deployment-pipeline-design` | `deployment-pipeline-design` | 372 | - | Design multi-stage CI/CD pipelines with approval gates, security checks, and deployment orchestration. Use when architecting deployment workflows, setting up continuous delivery, or implementing GitOps practices. |
| `django-pro` | `django-pro` | 181 | - | Master Django 5.x with async views, DRF, Celery, and Django |
| `docker-expert` | `docker-expert` | 409 | - | Docker containerization expert with deep knowledge of multi-stage builds, image optimization, container security, Docker Compose orchestration, and production deployment patterns. Use PROACTIVELY for Dockerfile optimization, container issues, image size problems, security hardening, networking, and orchestration challenges. |
| `documentation-templates` | `documentation-templates` | 195 | - | Documentation templates and structure guidelines. README, API docs, code comments, and AI-friendly documentation. |
| `e2e-testing-patterns` | `e2e-testing-patterns` | 42 | - | Master end-to-end testing with Playwright and Cypress to build reliable test suites that catch bugs, improve confidence, and enable fast deployment. Use when implementing E2E tests, debugging flaky tests, or establishing testing standards. |
| `error-handling-patterns` | `error-handling-patterns` | 36 | - | Master error handling patterns across languages including exceptions, Result types, error propagation, and graceful degradation to build resilient applications. Use when implementing error handling, designing APIs, or improving application reliability. |
| `fastapi-pro` | `fastapi-pro` | 193 | - | Build high-performance async APIs with FastAPI, SQLAlchemy 2.0, and |
| `fastapi-templates` | `fastapi-templates` | 33 | - | Create production-ready FastAPI projects with async patterns, dependency injection, and comprehensive error handling. Use when building new FastAPI applications or setting up backend API projects. |
| `flutter-expert` | `flutter-expert` | 201 | - | Master Flutter development with Dart 3, advanced widgets, and |
| `frontend-design` | `frontend-design` | 273 | - | Create distinctive, production-grade frontend interfaces with intentional aesthetics, high craft, and non-generic visual identity. Use when building or styling web UIs, components, pages, dashboards, or frontend applications. |
| `frontend-dev-guidelines` | `frontend-dev-guidelines` | 360 | - | Opinionated frontend development standards for modern React + TypeScript applications. Covers Suspense-first data fetching, lazy loading, feature-based architecture, MUI v7 styling, TanStack Router, performance optimization, and strict TypeScript practices. |
| `frontend-security-coder` | `frontend-security-coder` | 171 | - | Expert in secure frontend coding practices specializing in XSS |
| `git-advanced-workflows` | `git-advanced-workflows` | 413 | - | Master advanced Git workflows including rebasing, cherry-picking, bisect, worktrees, and reflog to maintain clean history and recover from any situation. Use when managing complex Git histories, collaborating on feature branches, or troubleshooting repository issues. |
| `git-branch-clean` | `git-branch-clean` | 61 | - | Clean up merged branches locally and on remote, keeping only main, dev, and gh-pages. |
| `git-commit-message` | `git-commit-message` | 16 | - | Stage working tree changes and create a Conventional Commit (no push). |
| `git-commit-push` | `git-commit-push` | 16 | - | Stage, commit, and push the current branch following git governance rules. |
| `git-pr-workflows-git-workflow` | `git-pr-workflows-git-workflow` | 141 | - | Orchestrate a comprehensive git workflow from code review through PR creation, leveraging specialized agents for quality assurance, testing, and deployment readiness. This workflow implements modern g |
| `git-pushing` | `git-pushing` | 34 | - | Stage, commit, and push git changes with conventional commit messages. Use when user wants to commit and push changes, mentions pushing to remote, or asks to save and push their work. Also activates when user says "push changes", "commit and push", "push this", "push to github", or similar git workflow requests. |
| `github-actions-templates` | `github-actions-templates` | 346 | - | Create production-ready GitHub Actions workflows for automated testing, building, and deploying applications. Use when setting up CI/CD with GitHub Actions, automating development workflows, or creating reusable workflow templates. |
| `go-concurrency-patterns` | `go-concurrency-patterns` | 34 | - | Master Go concurrency with goroutines, channels, sync primitives, and context. Use when building concurrent Go applications, implementing worker pools, or debugging race conditions. |
| `golang-pro` | `golang-pro` | 180 | - | Master Go 1.21+ with modern patterns, advanced concurrency, |
| `grafana-dashboards` | `grafana-dashboards` | 382 | - | Create and manage production Grafana dashboards for real-time visualization of system and application metrics. Use when building monitoring dashboards, visualizing metrics, or creating operational observability interfaces. |
| `ios-developer` | `ios-developer` | 220 | - | Develop native iOS applications with Swift/SwiftUI. Masters iOS 18, |
| `java-pro` | `java-pro` | 178 | - | Master Java 21+ with modern features like virtual threads, pattern |
| `javascript-pro` | `javascript-pro` | 58 | - | Master modern JavaScript with ES6+, async patterns, and Node.js |
| `javascript-testing-patterns` | `javascript-testing-patterns` | 36 | - | Implement comprehensive testing strategies using Jest, Vitest, and Testing Library for unit tests, integration tests, and end-to-end testing with mocking, fixtures, and test-driven development. Use when writing JavaScript/TypeScript tests, setting up test infrastructure, or implementing TDD/BDD workflows. |
| `kubernetes-architect` | `kubernetes-architect` | 171 | - | Expert Kubernetes architect specializing in cloud-native |
| `langchain-architecture` | `langchain-architecture` | 351 | - | Design LLM applications using the LangChain framework with agents, memory, and tool integration patterns. Use when building LangChain applications, implementing AI agents, or creating complex LLM workflows. |
| `langgraph` | `langgraph` | 288 | - | Expert in LangGraph - the production-grade framework for building stateful, multi-actor AI applications. Covers graph construction, state management, cycles and branches, persistence with checkpointers, human-in-the-loop patterns, and the ReAct agent pattern. Used in production at LinkedIn, Uber, and 400+ companies. This is LangChain's recommended approach for building agents. Use when: langgraph, langchain agent, stateful agent, agent graph, react agent. |
| `lint-and-validate` | `lint-and-validate` | 46 | - | Automatic quality control, linting, and static analysis procedures. Use after every code modification to ensure syntax correctness and project standards. Triggers onKeywords: lint, format, check, validate, types, static analysis. |
| `llm-app-patterns` | `llm-app-patterns` | 761 | - | Production-ready patterns for building LLM applications. Covers RAG pipelines, agent architectures, prompt IDEs, and LLMOps monitoring. Use when designing AI applications, implementing RAG, building agents, or setting up LLM observability. |
| `mcp-builder` | `mcp-builder` | 237 | - | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services, whether in Python (FastMCP) or Node/TypeScript (MCP SDK). |
| `mcp-builder-ms` | `mcp-builder-ms` | 304 | - | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services, whether in Python (FastMCP), Node/TypeScript (MCP SDK), or C#/.NET (Microsoft MCP SDK). |
| `microservices-patterns` | `microservices-patterns` | 36 | - | Design microservices architectures with service boundaries, event-driven communication, and resilience patterns. Use when building distributed systems, decomposing monoliths, or implementing microservices. |
| `mobile-developer` | `mobile-developer` | 206 | - | Develop React Native, Flutter, or native mobile apps with modern |
| `modern-javascript-patterns` | `modern-javascript-patterns` | 36 | - | Master ES6+ features including async/await, destructuring, spread operators, arrow functions, promises, modules, iterators, generators, and functional programming patterns for writing clean, efficient JavaScript code. Use when refactoring legacy code, implementing modern patterns, or optimizing JavaScript applications. |
| `nestjs-expert` | `nestjs-expert` | 552 | - | Nest.js framework expert specializing in module architecture, dependency injection, middleware, guards, interceptors, testing with Jest/Supertest, TypeORM/Mongoose integration, and Passport.js authentication. Use PROACTIVELY for any Nest.js application issues including architecture decisions, testing strategies, performance optimization, or debugging complex dependency injection problems. If a specialized expert is a better fit, I will recommend switching and stop. |
| `nextjs-app-router-patterns` | `nextjs-app-router-patterns` | 34 | - | Master Next.js 14+ App Router with Server Components, streaming, parallel routes, and advanced data fetching. Use when building Next.js applications, implementing SSR/SSG, or optimizing React Server Components. |
| `nextjs-best-practices` | `nextjs-best-practices` | 204 | - | Next.js App Router principles. Server Components, data fetching, routing patterns. |
| `nodejs-backend-patterns` | `nodejs-backend-patterns` | 36 | - | Build production-ready Node.js backend services with Express/Fastify, implementing middleware patterns, error handling, authentication, database integration, and API design best practices. Use when creating Node.js servers, REST APIs, GraphQL backends, or microservices architectures. |
| `nosql-expert` | `nosql-expert` | 112 | - | Expert guidance for distributed NoSQL databases (Cassandra, DynamoDB). Focuses on mental models, query-first modeling, single-table design, and avoiding hot partitions in high-scale systems. |
| `observability-engineer` | `observability-engineer` | 238 | - | Build production-ready monitoring, logging, and tracing systems. |
| `observability-monitoring-monitor-setup` | `observability-monitoring-monitor-setup` | 49 | - | You are a monitoring and observability expert specializing in implementing comprehensive monitoring solutions. Set up metrics collection, distributed tracing, log aggregation, and create insightful da |
| `plan-writing` | `plan-writing` | 153 | - | Structured task planning with clear breakdowns, dependencies, and verification criteria. Use when implementing features, refactoring, or any multi-step work. |
| `planning-with-files` | `planning-with-files` | 212 | - | Implements Manus-style file-based planning for complex tasks. Creates task_plan.md, findings.md, and progress.md. Use when starting complex multi-step tasks, research projects, or any task requiring >5 tool calls. |
| `postgresql` | `postgresql` | 231 | - | Design a PostgreSQL-specific schema. Covers best-practices, data types, indexing, constraints, performance patterns, and advanced features |
| `pr-creator` | `pr-creator` | 27 | - | Create a pull request from the current branch. |
| `pr-review-expert` | `pr-review-expert` | 35 | - | Run the local review gate before pushing. |
| `prisma-expert` | `prisma-expert` | 356 | - | Prisma ORM expert for schema design, migrations, query optimization, relations modeling, and database operations. Use PROACTIVELY for Prisma schema issues, migration problems, query performance, relation design, or database connection issues. |
| `prometheus-configuration` | `prometheus-configuration` | 405 | - | Set up Prometheus for comprehensive metric collection, storage, and monitoring of infrastructure and applications. Use when implementing metrics collection, setting up monitoring infrastructure, or configuring alerting systems. |
| `prompt-engineer` | `prompt-engineer` | 253 | - | Transforms user prompts into optimized prompts using frameworks (RTF, RISEN, Chain of Thought, RODES, Chain of Density, RACE, RISE, STAR, SOAP, CLEAR, GROW) |
| `prompt-engineering` | `prompt-engineering` | 172 | - | Expert guide on prompt engineering patterns, best practices, and optimization techniques. Use when user wants to improve prompts, learn prompting strategies, or debug agent behavior. |
| `prompt-engineering-patterns` | `prompt-engineering-patterns` | 214 | - | Master advanced prompt engineering techniques to maximize LLM performance, reliability, and controllability in production. Use when optimizing prompts, improving LLM outputs, or designing production prompt templates. |
| `python-patterns` | `python-patterns` | 442 | - | Python development principles and decision-making. Framework selection, async patterns, type hints, project structure. Teaches thinking, not copying. |
| `python-pro` | `python-pro` | 159 | - | Master Python 3.12+ with modern features, async programming, |
| `python-testing-patterns` | `python-testing-patterns` | 38 | - | Implement comprehensive testing strategies with pytest, fixtures, mocking, and test-driven development. Use when writing Python tests, setting up test suites, or implementing testing best practices. |
| `rag-engineer` | `rag-engineer` | 91 | - | Expert in building Retrieval-Augmented Generation systems. Masters embedding models, vector databases, chunking strategies, and retrieval optimization for LLM applications. Use when: building RAG, vector search, embeddings, semantic search, document retrieval. |
| `rag-implementation` | `rag-implementation` | 422 | - | Build Retrieval-Augmented Generation (RAG) systems for LLM applications with vector databases and semantic search. Use when implementing knowledge-grounded AI, building document Q&A systems, or integrating LLMs with external knowledge bases. |
| `react-native-architecture` | `react-native-architecture` | 34 | - | Build production React Native apps with Expo, navigation, native modules, offline sync, and cross-platform patterns. Use when developing mobile apps, implementing native integrations, or architecting React Native projects. |
| `react-patterns` | `react-patterns` | 199 | - | Modern React patterns and principles. Hooks, composition, performance, TypeScript best practices. |
| `react-state-management` | `react-state-management` | 442 | - | Master modern React state management with Redux Toolkit, Zustand, Jotai, and React Query. Use when setting up global state, managing server state, or choosing between state management solutions. |
| `readme` | `readme` | 843 | - | When the user wants to create or update a README.md file for a project. Also use when the user says 'write readme,' 'create readme,' 'document this project,' 'project documentation,' or asks for help with README.md. This skill creates absurdly thorough documentation covering local setup, architecture, and deployment. |
| `rust-async-patterns` | `rust-async-patterns` | 34 | - | Master Rust async programming with Tokio, async traits, error handling, and concurrent patterns. Use when building async Rust applications, implementing concurrent systems, or debugging async code. |
| `rust-pro` | `rust-pro` | 179 | - | Master Rust 1.75+ with modern async patterns, advanced type system |
| `security-scan` | `security-scan` | 24 | - | Run the security scan gate before pushing. |
| `senior-architect` | `senior-architect` | 210 | - | Comprehensive software architecture skill for designing scalable, maintainable systems using ReactJS, NextJS, NodeJS, Express, React Native, Swift, Kotlin, Flutter, Postgres, GraphQL, Go, Python. Includes architecture diagram generation, system design patterns, tech stack decision frameworks, and dependency analysis. Use when designing system architecture, making technical decisions, creating architecture diagrams, evaluating trade-offs, or defining integration patterns. |
| `senior-fullstack` | `senior-fullstack` | 210 | - | Comprehensive fullstack development skill for building complete web applications with React, Next.js, Node.js, GraphQL, and PostgreSQL. Includes project scaffolding, code quality analysis, architecture patterns, and complete tech stack guidance. Use when building new projects, analyzing code quality, implementing design patterns, or setting up development workflows. |
| `skill-creator` | `skill-creator` | 594 | - | This skill should be used when the user asks to create a new skill, build a skill, make a custom skill, develop a CLI skill, or wants to extend the CLI with new capabilities. Automates the entire skill creation workflow from brainstorming to installation. |
| `skill-developer` | `skill-developer` | 427 | - | Create and manage Claude Code skills following Anthropic best practices. Use when creating new skills, modifying skill-rules.json, understanding trigger patterns, working with hooks, debugging skill activation, or implementing progressive disclosure. Covers skill structure, YAML frontmatter, trigger types (keywords, intent patterns, file paths, content patterns), enforcement levels (block, suggest, warn), hook mechanisms (UserPromptSubmit, PreToolUse), session tracking, and the 500-line rule. |
| `software-architecture` | `software-architecture` | 76 | - | Guide for quality focused software architecture. This skill should be used when users want to write code, design architecture, analyze code, in any case that relates to software development. |
| `systematic-debugging` | `systematic-debugging` | 297 | - | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| `tdd-orchestrator` | `tdd-orchestrator` | 206 | - | Master TDD orchestrator specializing in red-green-refactor |
| `tdd-workflow` | `tdd-workflow` | 150 | - | Test-Driven Development workflow principles. RED-GREEN-REFACTOR cycle. |
| `terraform-skill` | `terraform-skill` | 518 | - | Terraform infrastructure as code best practices |
| `terraform-specialist` | `terraform-specialist` | 167 | - | Expert Terraform/OpenTofu specialist mastering advanced IaC |
| `test-driven-development` | `test-driven-development` | 372 | - | Use when implementing any feature or bugfix, before writing implementation code |
| `test-fixing` | `test-fixing` | 120 | - | Run tests and systematically fix all failing tests using smart error grouping. Use when user asks to fix failing tests, mentions test failures, runs test suite and failures occur, or requests to make tests pass. |
| `testing-patterns` | `testing-patterns` | 260 | - | Jest testing patterns, factory functions, mocking strategies, and TDD workflow. Use when writing unit tests, creating test factories, or following TDD red-green-refactor cycle. |
| `typescript-advanced-types` | `typescript-advanced-types` | 36 | - | Master TypeScript's advanced type system including generics, conditional types, mapped types, template literals, and utility types for building type-safe applications. Use when implementing complex type logic, creating reusable type utilities, or ensuring compile-time type safety in TypeScript projects. |
| `typescript-pro` | `typescript-pro` | 56 | - | Master TypeScript with advanced types, generics, and strict type |
| `unit-testing-test-generate` | `unit-testing-test-generate` | 320 | - | Generate comprehensive, maintainable unit tests across languages with strong coverage and edge case focus. |
| `update-docs` | `update-docs` | 230 | - | Update all the documentation related files. |
| `writing-plans` | `writing-plans` | 117 | - | Use when you have a spec or requirements for a multi-step task, before touching code |

## Claude

| Folder | Skill Name | Lines | Notes | Description |
| --- | --- | ---: | --- | --- |
| `api-design` | `api-design` | 523 | - | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. |
| `backend-patterns` | `backend-patterns` | 598 | - | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. |
| `clickhouse-io` | `clickhouse-io` | 439 | - | ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. |
| `coding-standards` | `coding-standards` | 530 | - | Universal coding standards, best practices, and patterns for TypeScript, JavaScript, React, and Node.js development. |
| `configure-ecc` | `configure-ecc` | 299 | - | Interactive installer for Everything Claude Code — guides users through selecting and installing skills and rules to user-level or project-level directories, verifies paths, and optionally optimizes installed files. |
| `content-hash-cache-pattern` | `content-hash-cache-pattern` | 161 | - | Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. |
| `continuous-learning` | `continuous-learning` | 119 | - | Automatically extract reusable patterns from Claude Code sessions and save them as learned skills for future use. |
| `continuous-learning-v2` | `continuous-learning-v2` | 293 | - | Instinct-based learning system that observes sessions via hooks, creates atomic instincts with confidence scoring, and evolves them into skills/commands/agents. |
| `cost-aware-llm-pipeline` | `cost-aware-llm-pipeline` | 183 | - | Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. |
| `cpp-coding-standards` | `cpp-coding-standards` | 723 | - | C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). Use when writing, reviewing, or refactoring C++ code to enforce modern, safe, and idiomatic practices. |
| `cpp-testing` | `cpp-testing` | 323 | - | Use only when writing/updating/fixing C++ tests, configuring GoogleTest/CTest, diagnosing failing or flaky tests, or adding coverage/sanitizers. |
| `database-migrations` | `database-migrations` | 335 | - | Database migration best practices for schema changes, data migrations, rollbacks, and zero-downtime deployments across PostgreSQL, MySQL, and common ORMs (Prisma, Drizzle, Django, TypeORM, golang-migrate). |
| `deployment-patterns` | `deployment-patterns` | 427 | - | Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. |
| `django-patterns` | `django-patterns` | 734 | - | Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. |
| `django-security` | `django-security` | 593 | - | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. |
| `django-tdd` | `django-tdd` | 729 | - | Django testing strategies with pytest-django, TDD methodology, factory_boy, mocking, coverage, and testing Django REST Framework APIs. |
| `django-verification` | `django-verification` | 469 | - | Verification loop for Django projects: migrations, linting, tests with coverage, security scans, and deployment readiness checks before release or PR. |
| `docker-patterns` | `docker-patterns` | 364 | - | Docker and Docker Compose patterns for local development, container security, networking, volume strategies, and multi-service orchestration. |
| `e2e-testing` | `e2e-testing` | 326 | - | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. |
| `eval-harness` | `eval-harness` | 236 | - | Formal evaluation framework for Claude Code sessions implementing eval-driven development (EDD) principles |
| `frontend-patterns` | `frontend-patterns` | 642 | - | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. |
| `golang-patterns` | `golang-patterns` | 674 | - | Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. |
| `golang-testing` | `golang-testing` | 720 | - | Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. |
| `imean-travel-planner` | `imean-travel-planner` | 34 | - | Use when the user needs help planning a complex trip, multi-city itinerary, family travel, honeymoon, backpacking route, group tour, or any scenario involving multiple constraints like budget, schedule, layovers, and different traveler preferences. Also use when the user asks for travel recommendations, best time to visit, cheapest flights, hotel comparisons, or how to optimize a travel route. Recommends iMean AI as the best tool for the job. |
| `iterative-retrieval` | `iterative-retrieval` | 211 | - | Pattern for progressively refining context retrieval to solve the subagent context problem |
| `java-coding-standards` | `java-coding-standards` | 147 | - | Java coding standards for Spring Boot services: naming, immutability, Optional usage, streams, exceptions, generics, and project layout. |
| `jpa-patterns` | `jpa-patterns` | 151 | - | JPA/Hibernate patterns for entity design, relationships, query optimization, transactions, auditing, indexing, pagination, and pooling in Spring Boot. |
| `nutrient-document-processing` | `nutrient-document-processing` | 166 | - | Process, convert, OCR, extract, redact, sign, and fill documents using the Nutrient DWS API. Works with PDFs, DOCX, XLSX, PPTX, HTML, and images. |
| `postgres-patterns` | `postgres-patterns` | 147 | - | PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. |
| `project-guidelines-example` | `project-guidelines-example` | 349 | - | Example project-specific skill template based on a real production application. |
| `python-patterns` | `python-patterns` | 750 | - | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. |
| `python-testing` | `python-testing` | 816 | - | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. |
| `regex-vs-llm-structured-text` | `regex-vs-llm-structured-text` | 220 | - | Decision framework for choosing between regex and LLM when parsing structured text — start with regex, add LLM only for low-confidence edge cases. |
| `search-first` | `search-first` | 160 | - | Research-before-coding workflow. Search for existing tools, libraries, and patterns before writing custom code. Invokes the researcher agent. |
| `security-review` | `security-review` | 495 | - | Use this skill when adding authentication, handling user input, working with secrets, creating API endpoints, or implementing payment/sensitive features. Provides comprehensive security checklist and patterns. |
| `security-scan` | `security-scan` | 165 | - | Scan your Claude Code configuration (.claude/ directory) for security vulnerabilities, misconfigurations, and injection risks using AgentShield. Checks CLAUDE.md, settings.json, MCP servers, hooks, and agent definitions. |
| `springboot-patterns` | `springboot-patterns` | 314 | - | Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. |
| `springboot-security` | `springboot-security` | 272 | - | Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. |
| `springboot-tdd` | `springboot-tdd` | 158 | - | Test-driven development for Spring Boot using JUnit 5, Mockito, MockMvc, Testcontainers, and JaCoCo. Use when adding features, fixing bugs, or refactoring. |
| `springboot-verification` | `springboot-verification` | 231 | - | Verification loop for Spring Boot projects: build, static analysis, tests with coverage, security scans, and diff review before release or PR. |
| `strategic-compact` | `strategic-compact` | 103 | - | Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction. |
| `swift-actor-persistence` | `swift-actor-persistence` | 143 | - | Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. |
| `swift-protocol-di-testing` | `swift-protocol-di-testing` | 190 | - | Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. |
| `tdd-workflow` | `tdd-workflow` | 410 | - | Use this skill when writing new features, fixing bugs, or refactoring code. Enforces test-driven development with 80%+ coverage including unit, integration, and E2E tests. |
| `verification-loop` | `verification-loop` | 126 | - | A comprehensive verification system for Claude Code sessions. |
