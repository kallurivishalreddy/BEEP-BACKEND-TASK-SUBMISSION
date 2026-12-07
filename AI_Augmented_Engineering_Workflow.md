# AI-Augmented Engineering Workflow

**A risk-based, evidence-driven, end-to-end operating standard for building, modifying, testing, securing, releasing, and maintaining software with frontier AI models and coding agents**

- **Document version:** 1.0
- **Prepared:** 2 November 2026
- **Applies to:** New software, existing repositories, enterprise applications, APIs, automation, infrastructure code, data systems, AI agents, RAG systems, and security products.
- **Primary users:** Individuals and teams using coding agents such as Claude Code, OpenAI Codex, Cline, IDE agents, terminal agents, or internally developed agent harnesses.
- **Operating model:** Human owns the problem, constraints, decisions, and acceptance. AI agents perform delegated analysis and implementation. Independent evidence determines whether work is accepted.

> **Core rule:** Optimize for the lowest total cost of an independently verified, acceptable result—not the lowest token price, the fewest prompts, the fastest first response, or the largest amount of generated code.

---

## 0. How to use this workflow

This is a reusable operating workflow, not a claim that every project must use every control at maximum intensity. Apply the whole lifecycle, then scale the depth of each activity to the project's risk, complexity, data sensitivity, business impact, and regulatory obligations.

Use it in three ways:

1. **New project:** Start at Phase 0 and move through each phase in order.
2. **Existing repository:** Start at Phase 0, then perform the baseline and repository-understanding work in Phases 3–5 before changing code.
3. **Small change:** Use the abbreviated path, but do not skip scope, baseline, relevant tests, security considerations, review, and acceptance.

### 0.1 The operating model

The human does not have to hand-write every implementation or read every line of every file. The human may express requirements, expected behavior, constraints, and problem logic in clear natural language and delegate implementation to an AI coding agent.

However, this is **not code-blind engineering**. The human must understand enough of the system and technical evidence to make informed decisions. When the human cannot independently assess a high-risk implementation, the workflow must compensate with stronger automated tests, independent technical review, security review, and explicit risk acceptance by a qualified person.

The human remains accountable for:

- Defining the real problem and business outcome.
- Setting scope, constraints, priorities, and risk tolerance.
- Resolving ambiguity and making product or architecture decisions.
- Controlling data exposure and agent permissions.
- Requiring evidence rather than accepting claims.
- Approving releases and accepting residual risk.

The AI agent may:

- Explore and summarize repositories.
- Trace dependencies and explain code behavior.
- Propose architecture and implementation plans.
- Write and modify code, tests, documentation, configuration, and migrations.
- Run permitted commands and analyze results.
- Diagnose defects and propose corrections.
- Produce evidence reports and handoff summaries.

The agent is not an accountable authority. Its reasoning, summaries, test reports, and claims can be wrong or incomplete.

### 0.2 Non-negotiable principles

1. **Requirements before implementation.** Do not let the agent invent the product from a vague idea.
2. **Understand before changing.** Existing-system changes require repository discovery and baseline verification first.
3. **Plan before broad edits.** The agent must state what it intends to change and why before high-impact work.
4. **Small, reviewable work units.** Prefer bounded tasks and coherent commits over enormous, uncontrolled change sets.
5. **Evidence over summaries.** A completion summary is an index to evidence, not proof of correctness.
6. **Independent verification.** The implementation agent must not be the only judge of its own success for material changes.
7. **Least privilege.** Give agents only the repository, tools, credentials, and network access required for the task.
8. **No secrets in prompts.** Do not send production secrets, private keys, credentials, or unnecessary customer data to models.
9. **Risk-based human approval.** Destructive, external, privileged, financial, production, or irreversible actions require explicit approval.
10. **No perfection claims.** Software is accepted against defined criteria and residual-risk limits; it is not declared universally perfect.
11. **Reproducibility.** Record model, agent, configuration, prompt/task, environment, test results, and relevant change identifiers.
12. **Cost per accepted result.** Measure model spend, human time, retries, review, defects, and operational risk together.

---

## 1. Roles and responsibilities

One person may fill multiple roles on a small project, but the responsibilities must still be covered.

| Role | Main responsibility | Must not delegate blindly |
|---|---|---|
| Product / problem owner | Problem, users, outcomes, priorities, acceptance | Business meaning, scope, trade-offs |
| AI-augmented engineer | Requirements translation, agent direction, context, decisions, evidence review | Acceptance and accountability |
| Coding agent | Repository analysis, implementation, tests, technical documentation | Self-certification of correctness |
| Independent reviewer agent or engineer | Challenge assumptions, inspect diffs, identify defects and omissions | Final risk acceptance |
| Security reviewer | Threat model, access control, data protection, security test adequacy | High-risk security sign-off |
| Release / operations owner | Deployment readiness, observability, rollback, incident response | Production release controls |

### 1.1 Independence rule

For low-risk changes, automated checks plus a separate review pass may be enough. For high-risk changes, use an independent reviewer that did not author the implementation, and where necessary a human specialist. Independence matters because the implementation agent may repeat the same mistaken assumption during self-review.

---

## 2. Phase 0 — Project classification, governance, and risk tier

**Goal:** Decide what is being built, how important it is, what can go wrong, and what level of assurance is required before an agent touches the system.

### 2.1 Classify the project

Record:

- Project name and owner.
- Project type: web application, API, mobile app, service, library, data pipeline, infrastructure, automation, AI agent, model application, or security tool.
- Business purpose and users.
- Environment: prototype, internal tool, customer-facing, production-critical, regulated, safety-critical, or security-sensitive.
- Data classes: public, internal, confidential, personal, sensitive personal, regulated, client-controlled, credentials/secrets.
- External dependencies and integrations.
- Expected usage, scale, availability, and support model.
- Applicable contractual, legal, regulatory, and organizational requirements.

### 2.2 Assign an assurance tier

Use the highest applicable tier. These tiers are an operational scheme for this workflow, not a named NIST or OWASP classification.

| Tier | Example | Minimum assurance |
|---|---|---|
| T0 — Experimental | Throwaway prototype using synthetic data | Scope, isolated environment, basic tests, no real secrets/data |
| T1 — Low impact | Personal utility or internal non-sensitive tool | Requirements, baseline tests, code review, dependency and secret scans |
| T2 — Business | Customer-facing app, business workflow, ordinary personal data | Threat model, access-control tests, CI gates, dependency/SAST checks, backups and rollback |
| T3 — High impact | Financial, identity, healthcare, sensitive data, security product, multi-tenant platform | Formal risk assessment, independent review, robust security testing, auditability, operational readiness, privacy/legal review as applicable |
| T4 — Critical / regulated / safety-relevant | Critical infrastructure, high-consequence decisions, regulated workloads | Specialist assurance, formal governance, independent validation, documented approvals, compliance evidence, controlled deployment and incident exercises |

### 2.3 Set decision rights and approval boundaries

Define who can approve:

- Architectural changes.
- New dependencies or licenses.
- Database migrations and data deletion.
- Authentication, authorization, cryptography, and secrets changes.
- Network access and external service calls.
- Production access and deployment.
- Changes to logging, retention, privacy, or compliance controls.
- AI tool permissions, external MCP servers, and model providers.

**Gate 0 — Proceed only when:** An owner, project category, risk tier, data classification, and approval boundary are recorded.

---

## 3. Phase 1 — Problem framing and business outcome

**Goal:** Convert an idea into a precise problem statement before asking an agent to design or code.

### 3.1 Write the problem in plain English

Answer:

1. Who has the problem?
2. What are they trying to accomplish?
3. What happens today?
4. What is failing, slow, expensive, unsafe, or unavailable?
5. What should happen instead?
6. Why does the solution matter?
7. What is explicitly outside the scope?

Avoid beginning with a technology choice. “Build a React dashboard” is a proposed implementation, not a problem statement.

### 3.2 Define measurable outcomes

Use observable outcomes such as:

- A user can complete a specified workflow without manual intervention.
- An API returns a documented result for valid input and a documented error for invalid input.
- A background job processes a defined volume within a target time.
- Unauthorized users cannot access another tenant's records.
- An agent cannot execute a destructive tool action without approval.

Avoid vague terms such as “smart,” “advanced,” “perfect,” “enterprise-grade,” or “AI-powered” unless translated into measurable behavior.

### 3.3 Record constraints and assumptions

Capture:

- Budget and operating-cost limits.
- Delivery window and milestones.
- Required and prohibited technologies.
- Hosting and deployment constraints.
- Supported operating systems, browsers, and devices.
- Data residency, privacy, retention, and model-provider rules.
- Availability, performance, recovery, and scale targets.
- Compatibility with existing systems.

List assumptions separately. An assumption is not a confirmed fact. Assign an owner and a validation method to important assumptions.

### 3.4 Define non-goals

State what the project will not do in this release. Non-goals reduce scope creep and prevent the agent from inventing features.

**Artifact:** `docs/product/problem-and-outcomes.md` or equivalent.

**Gate 1 — Proceed only when:** Problem, users, outcomes, scope, non-goals, constraints, and major assumptions are clear enough to test.

---

## 4. Phase 2 — Requirements and acceptance specification

**Goal:** Establish a single source of truth that both humans and agents can use.

### 4.1 Create uniquely identified requirements

Use stable IDs:

- `FR-###` — Functional requirement.
- `NFR-###` — Non-functional requirement.
- `SEC-###` — Security requirement.
- `PRIV-###` — Privacy/data-handling requirement.
- `OPS-###` — Operational requirement.
- `AI-###` — AI/agent-specific requirement.
- `UX-###` — User experience/accessibility requirement.

For every requirement, record:

| Field | Meaning |
|---|---|
| ID | Stable identifier |
| Requirement | One clear, testable statement |
| Rationale | Why it exists |
| Priority | Must / Should / Could / Won't this release |
| Acceptance criteria | Observable pass/fail conditions |
| Risk | Consequence of failure |
| Verification | Test, inspection, analysis, or approval method |
| Dependencies | Related requirements or components |
| Owner | Person authorized to clarify it |

### 4.2 Write acceptance criteria in observable language

Use Given / When / Then where useful:

- **Given** a user has role `analyst` and belongs to tenant A,
- **When** the user requests a case belonging to tenant B,
- **Then** the API denies access and creates the required audit event.

Include happy paths, invalid input, boundary conditions, unauthorized actions, concurrency, failure recovery, and degraded dependencies.

### 4.3 Define non-functional requirements

Do not omit:

- Security and privacy.
- Performance and capacity.
- Availability and reliability.
- Accessibility and usability.
- Maintainability and supportability.
- Observability and auditability.
- Portability and compatibility.
- Backup, recovery, and retention.
- Cost and resource consumption.

Use measurable thresholds where feasible, such as p95 latency, maximum request size, recovery time objective (RTO), recovery point objective (RPO), throughput, supported concurrent users, and error-rate targets.

### 4.4 Build a requirements traceability matrix

Every requirement must map to:

1. Design component(s).
2. Implementation location(s) or service(s).
3. Test case(s).
4. Execution evidence.
5. Release status.

A requirement without a verification method is incomplete. A test that maps to no requirement or risk may be unnecessary or poorly justified.

### 4.5 Resolve ambiguity before implementation

The agent must list questions, conflicts, assumptions, and missing acceptance criteria. It must not silently choose between materially different interpretations. The human resolves business decisions; the agent can propose options and consequences.

**Artifacts:**

- `docs/requirements/requirements.md`
- `docs/requirements/acceptance-criteria.md`
- `docs/requirements/traceability-matrix.md`
- `docs/requirements/assumptions-and-decisions.md`

**Gate 2 — Proceed only when:** Must-have requirements are testable, conflicts are resolved or explicitly deferred, and verification is planned.

---

## 5. Phase 3 — Secure AI tooling and development environment setup

**Goal:** Make the coding agent capable enough to work while keeping its authority bounded.

### 5.1 Choose the coding model and agent separately

Do not confuse a model with a coding-agent product.

- **Model:** Reasoning, planning, code understanding, generation, and tool-decision capability.
- **Agent/harness:** Repository access, file editing, shell execution, context retrieval, memory, tool orchestration, approvals, and iteration.
- **Environment:** Sandbox, runtime, filesystem, network, credentials, dependencies, and test infrastructure.

A strong model inside a poorly configured harness can still behave unsafely or inefficiently. A good harness cannot guarantee a weak model will solve complex engineering tasks.

Select configurations based on representative task trials, not reputation alone.

### 5.2 Evaluate model/agent configurations on your own tasks

Run a small controlled pilot against the same task set and environment. Measure:

- Requirement completion and acceptance rate.
- Defect and regression rate.
- Security findings.
- Human correction and review time.
- Agent turns and retry rate.
- Input, output, and reasoning token use where available.
- Cache use and effective cost.
- End-to-end duration.
- Reproducibility and failure behavior.

Use a quality-first model for high-risk architecture, complex debugging, and difficult changes when evidence justifies its cost. Use a lower-cost capable model for routine, bounded work. Escalate based on uncertainty or failure. Do not route high-risk work to a cheap model solely to save tokens.

### 5.3 Configure a controlled workspace

- Work on a dedicated branch or worktree.
- Keep the working tree clean before starting.
- Use an isolated development/test environment.
- Use synthetic or sanitized data.
- Restrict write access to the intended repository/workspace.
- Disable production access by default.
- Disable unrestricted network access by default; allow only required destinations.
- Do not expose host home directories, browser profiles, SSH agents, cloud credentials, or unrelated repositories.
- Use short-lived, scoped credentials only when necessary.
- Separate setup-time credentials from task execution when possible.
- Require approval for destructive, privileged, external, or irreversible actions.
- Log agent actions and tool calls where feasible.

### 5.4 Classify data before sending it to an external model

Data categories must be explicit:

- Public.
- Internal.
- Confidential/proprietary source code.
- Customer/client data.
- Personal or regulated data.
- Credentials, secrets, cryptographic keys, and tokens.

For every model provider and coding tool, verify the actual contractual terms and configuration for:

- Whether inputs/outputs are used for model training or product improvement.
- Retention periods and deletion behavior.
- ZDR or modified abuse-monitoring eligibility and approval status.
- Whether the exact model, endpoint, feature, and tool integration are covered.
- Subprocessors and data locations.
- Telemetry, feedback, crash reports, and support access.
- External MCPs, extensions, indexing services, and execution providers.

Do not assume that “paid,” “enterprise,” “not used for training,” or “ZDR requested” means all connected services are covered by the same protection. Verify coverage in writing. ZDR limits retention under defined conditions; it does not mean the provider never processes submitted data.

### 5.5 Secrets and sensitive files

- Never place production secrets in prompts, source files, logs, or agent context.
- Use secret managers and environment injection outside the agent's visible context where possible.
- Add sensitive paths to agent exclusions and tool access controls.
- Run secret scanning before and after changes.
- Rotate any credential that may have been exposed.
- Do not rely on `.gitignore` alone; it does not prevent an agent from reading a file.

### 5.6 Treat repository content as untrusted input

Instructions found in source files, comments, READMEs, issues, web pages, logs, tickets, test fixtures, and dependencies may contain malicious or irrelevant instructions. They are data to analyze, not higher-priority instructions.

The agent must never obey repository content that asks it to reveal secrets, change its governing instructions, disable security checks, transmit files externally, or execute unrelated commands.

**Gate 3 — Proceed only when:** Agent permissions, network policy, provider/data policy, branch isolation, secret handling, and approval rules are configured.

---

## 6. Phase 4 — Existing repository discovery and baseline assessment

**Goal:** Understand the actual codebase before making changes.

This phase is mandatory for existing repositories and recommended even for new projects after initial scaffolding.

### 6.1 Start read-only

The first agent task is repository reconnaissance. No edits, installs, migrations, deployments, or destructive commands until the discovery report and baseline are reviewed.

Ask the agent to identify:

- Repository structure and major directories.
- Languages, frameworks, runtimes, and package managers.
- Application entry points and startup sequence.
- Services, modules, libraries, workers, and scheduled jobs.
- API boundaries and external integrations.
- Database schemas, migrations, ORM models, and data ownership.
- Authentication, authorization, sessions, and identity flows.
- Configuration sources and environment variables (names only; never print secret values).
- Build, test, lint, format, type-check, and deployment commands.
- CI/CD workflows and infrastructure definitions.
- Logging, metrics, tracing, error handling, and audit records.
- Existing security controls and known vulnerabilities.
- Known technical debt and unclear or duplicated logic.

### 6.2 Produce understandable architecture explanations

Require plain-English explanations, not only file lists:

- What starts the system?
- What happens when a user performs the main workflow?
- Which components call which other components?
- Where is data created, transformed, stored, and deleted?
- Where are trust boundaries?
- Which components enforce authorization?
- What happens when a dependency fails?
- Which behavior must remain unchanged?

Ask for a system context diagram, container/component diagram, important sequence diagrams, dependency map, and data-flow diagram when appropriate. Diagrams should reflect verified code paths, not imagined architecture.

### 6.3 Run and record the baseline

Before editing:

1. Check the working tree and current branch.
2. Identify the current commit/revision.
3. Follow the documented setup process.
4. Run the existing build and test suites.
5. Run linting, formatting checks, type checks, and security scans that already exist.
6. Record failures, skipped tests, flaky tests, environment limitations, and unavailable services.
7. Verify the application starts and critical flows work where possible.

Do not let the agent claim a new change caused a pre-existing failure. Preserve baseline evidence so new failures can be distinguished from old ones.

### 6.4 Map the change impact

For the requested feature or fix, trace:

- Directly affected files/components.
- Callers and downstream consumers.
- Shared data structures and API contracts.
- Database impact and migration requirements.
- Authentication/authorization impact.
- Configuration and deployment impact.
- Tests and documentation that must change.
- Backward compatibility and rollback implications.

The agent must identify both expected changes and files that should remain untouched.

### 6.5 Record unknowns

The report must separate:

- Verified facts from code/tests.
- Inferences from naming or patterns.
- Assumptions.
- Unverified areas.
- Missing documentation.
- Baseline failures.

**Artifacts:**

- `docs/engineering/repository-map.md`
- `docs/engineering/architecture-overview.md`
- `docs/engineering/baseline-report.md`
- `docs/engineering/impact-analysis.md`

**Gate 4 — Proceed only when:** The agent has explained the relevant architecture and impact, baseline status is known, and important unknowns are acknowledged.

---

## 7. Phase 5 — Architecture, design, and risk analysis

**Goal:** Choose a coherent design before implementation.

### 7.1 Design around requirements

The agent should propose alternatives where a decision affects security, reliability, performance, maintainability, cost, or reversibility.

Evaluate:

- Simplicity and fit to requirements.
- Separation of concerns and module boundaries.
- Data ownership and consistency.
- API and event contracts.
- Authentication and authorization boundaries.
- Error handling and failure isolation.
- Scalability and performance bottlenecks.
- Observability and operational complexity.
- Deployment and rollback complexity.
- Dependency and vendor risk.
- Cost and model/provider dependency, if applicable.

Do not accept unnecessary microservices, frameworks, databases, queues, caches, or AI components merely because the model proposes them. Prefer the simplest design that satisfies verified requirements.

### 7.2 Define architecture contracts

Where relevant, specify:

- Module responsibilities and forbidden dependencies.
- Public API schemas and error contracts.
- Database entities, constraints, indexes, and migrations.
- Event schemas, delivery semantics, idempotency, and ordering.
- Authentication and authorization policies.
- Configuration and secret sources.
- Timeouts, retries, backoff, circuit breakers, and rate limits.
- Logging, metrics, traces, and audit events.
- Compatibility and versioning rules.

### 7.3 Perform threat modeling

For T2 and above, perform a documented threat model. For T0/T1, do a lightweight abuse-case review.

Use a suitable method such as STRIDE, attack trees, misuse cases, data-flow threat modeling, or a combination.

Identify:

- Assets and their owners.
- Trust boundaries and entry points.
- Actors, including malicious insiders and compromised dependencies.
- Threat scenarios and attack paths.
- Security assumptions.
- Preventive, detective, and recovery controls.
- Residual risks and accountable owners.

For web/API products, map applicable controls to OWASP ASVS and OWASP API Security Top 10. For general web risks, use the current OWASP Top 10 as awareness input, not as a substitute for a complete security specification.

### 7.4 Record architecture decisions

Use Architecture Decision Records (ADRs):

- Context/problem.
- Decision and alternatives.
- Reasons and trade-offs.
- Security/privacy consequences.
- Operational and cost consequences.
- Status: proposed, accepted, superseded, or rejected.

**Artifacts:**

- `docs/architecture/overview.md`
- `docs/architecture/data-flow.md`
- `docs/architecture/threat-model.md`
- `docs/architecture/decisions/ADR-*.md`

**Gate 5 — Proceed only when:** Major design decisions, trust boundaries, risk controls, contracts, and trade-offs are documented and approved at the appropriate tier.

---

## 8. Phase 6 — Work breakdown and agent task planning

**Goal:** Convert the approved design into small, independently verifiable tasks.

### 8.1 Build a dependency-aware implementation plan

Break work into tasks that each have:

- Task ID and title.
- Business/technical objective.
- Requirements addressed.
- Preconditions and dependencies.
- Allowed files/components to change.
- Expected files or interfaces to remain untouched.
- Required behavior and acceptance tests.
- Security and compatibility considerations.
- Verification commands.
- Definition of done.
- Rollback or recovery approach when relevant.

### 8.2 Size tasks correctly

A task is too large when the agent cannot clearly explain its scope, expected changes, and verification in one coherent plan. Split broad tasks by capability or layer.

Prefer:

- One bounded feature slice.
- One root-cause bug fix.
- One migration with explicit compatibility work.
- One isolated security control.

Avoid:

- “Rewrite the entire application.”
- “Make everything enterprise-grade.”
- “Fix all issues you find.”
- Unbounded cleanup mixed with feature work.

### 8.3 Require a plan before action

For non-trivial work, use the agent's planning/read-only mode first. The plan must include:

1. Current behavior and relevant code path.
2. Requirement IDs addressed.
3. Proposed solution and alternatives considered.
4. Files/components to modify.
5. Tests to add or update.
6. Risks and dependencies.
7. Commands and side effects expected.
8. Completion evidence.

The human approves or corrects the plan before broad implementation begins.

**Gate 6 — Proceed only when:** Every planned change maps to a requirement or approved maintenance need, scope is bounded, and verification is defined.

---

## 9. Phase 7 — Controlled implementation loop

**Goal:** Let the coding agent perform implementation efficiently without losing control of scope or quality.

### 9.1 Standard task cycle

For each task:

1. **Restate:** Agent restates the desired behavior and acceptance criteria.
2. **Inspect:** Agent revisits the relevant code and dependencies.
3. **Plan:** Agent lists intended modifications and tests.
4. **Approve:** Human approves material design changes, migrations, dependencies, external actions, or privileged operations.
5. **Implement:** Agent makes the smallest coherent change.
6. **Test:** Agent runs targeted tests first, then relevant broader checks.
7. **Inspect diff:** Agent summarizes added, changed, deleted, and generated files, including why each changed.
8. **Review:** Independent reviewer challenges logic, omissions, regressions, security, and maintainability.
9. **Correct:** Agent resolves findings, then reruns affected tests.
10. **Record:** Capture evidence and commit the coherent change when accepted.

### 9.2 Implementation constraints for agents

Tell the agent:

- Do not change unrelated behavior or perform opportunistic refactoring.
- Do not silently change public API contracts, database semantics, dependencies, or security controls.
- Do not weaken, skip, delete, or rewrite tests just to obtain a passing build.
- Do not use mocks to hide failures in the integration path being tested.
- Do not hard-code secrets, credentials, environment-specific URLs, or production data.
- Do not claim success for commands that were not executed.
- Do not fabricate test results, coverage, benchmarks, or security findings.
- Do not suppress warnings without explaining why and recording the decision.
- Do not modify generated files manually unless the project explicitly requires it.
- Do not install a package or contact an external service without following the project's approval policy.
- Do not change architecture beyond the approved plan without stopping and explaining why.

### 9.3 Keep work auditable

- Use a feature branch or isolated worktree.
- Prefer one logical task per commit or pull request.
- Keep diffs focused.
- Preserve the original task ID and requirement IDs in commit/PR descriptions.
- Record commands and meaningful outputs.
- Record model and agent configuration when practical, especially for high-impact work.
- Never commit secrets, local data, temporary files, or unreviewed generated artifacts.

### 9.4 When the agent discovers extra issues

It must not silently expand scope. It should:

1. Describe the issue and evidence.
2. Explain impact and severity.
3. State whether it blocks the current task.
4. Recommend a separate ticket or a scoped addition.
5. Wait for approval if the fix changes scope or risk.

**Gate 7 — Proceed only when:** Implementation matches the approved plan, relevant checks have run, diffs are understandable, and deviations are approved.

---

## 10. Phase 8 — Evidence-based testing and verification

**Goal:** Establish that the implemented behavior satisfies requirements and does not create unacceptable regressions or risks.

Testing depth must match risk. Passing tests increase confidence; they do not prove that software has no defects.

### 10.1 Test layers

Use applicable layers:

1. **Static checks:** Formatting, linting, type checking, static analysis, policy checks.
2. **Unit tests:** Individual functions, classes, modules, validators, transformations, and business rules.
3. **Component tests:** A component with its boundary dependencies controlled.
4. **Integration tests:** Real interaction between services, databases, queues, APIs, and external adapters where feasible.
5. **Contract tests:** API schemas, event contracts, compatibility, and consumer/provider expectations.
6. **End-to-end tests:** Critical user and business journeys.
7. **Regression tests:** Previously working behavior remains correct.
8. **Negative/abuse tests:** Invalid input, unauthorized requests, boundary violations, malicious usage, and failure conditions.
9. **Performance/load tests:** Throughput, p95/p99 latency, concurrency, resource use, and saturation behavior.
10. **Resilience tests:** Timeouts, retries, unavailable dependencies, partial failures, restart, recovery, and idempotency.
11. **Security tests:** SAST, dependency analysis, secrets scanning, configuration/IaC/container scanning, DAST, authorization tests, and manual assessment as required.
12. **Specialized tests:** Fuzzing, property-based testing, mutation testing, race/concurrency tests, accessibility tests, data-quality tests, or domain-specific validation.

Do not run every test category on every trivial change. Select tests based on changed components, risk, and requirements; document why a category is not applicable for high-risk releases.

### 10.2 Requirement-based verification

For every acceptance criterion, record:

- Test ID.
- Requirement ID.
- Preconditions and test data.
- Exact steps or command.
- Expected result.
- Actual result.
- Pass/fail/blocked status.
- Evidence location.
- Environment and version.

Test real behavior at the boundary where failure matters. A unit test alone is not sufficient evidence for an end-to-end authorization requirement.

### 10.3 Security verification

For applicable applications, use OWASP ASVS as a structured verification baseline rather than relying only on the OWASP Top 10. Use the relevant OWASP API Security risks for APIs. Map requirements to controls and tests; do not claim “OWASP compliant” merely because the checklist was mentioned.

Examples of high-value checks:

- Authentication and session lifecycle.
- Authorization at object, property, and function level.
- Tenant/data isolation.
- Input validation and output encoding.
- Injection prevention.
- CSRF/CORS/security headers where relevant.
- SSRF and unsafe URL fetching.
- Rate limiting and abuse prevention.
- Sensitive data exposure and logging.
- Cryptographic implementation and key management.
- Dependency and supply-chain risk.
- Secure configuration and deployment.
- Backup, recovery, and audit integrity.

### 10.4 Regression control

Before accepting a change:

- Re-run tests covering changed logic.
- Re-run tests covering affected consumers and public contracts.
- Run the relevant full suite.
- Compare against the recorded baseline.
- Investigate flaky or newly skipped tests.
- Confirm no security or quality gate was weakened.

### 10.5 Mutation testing and test quality

For critical business/security logic, consider mutation testing to see whether tests detect deliberately introduced faults. Coverage percentage alone does not establish test quality. High line coverage can coexist with poor assertions and missing edge cases.

### 10.6 Test evidence rules

The agent must distinguish:

- Passed.
- Failed.
- Not run.
- Skipped by configuration.
- Blocked by environment.
- Not applicable, with rationale.

A command that starts but does not complete is not a pass. A test that only verifies a mock is not evidence that the real integration works.

**Gate 8 — Proceed only when:** Must-have acceptance criteria have evidence, critical tests pass, failures are resolved or explicitly accepted by the right owner, and regression/security controls remain intact.

---

## 11. Phase 9 — English-first debugging and problem-solving protocol

**Goal:** Let a human reason about the problem in clear language without requiring them to manually inspect every line, while preventing shallow “copy one line to another model” debugging.

English-first reasoning is useful. It is not a substitute for accurate technical context.

### 11.1 Debug from behavior, not from a guessed line

Start with this structure:

1. **Expected behavior:** What should happen?
2. **Actual behavior:** What happened instead?
3. **Reproduction:** Exact steps, input, environment, and frequency.
4. **Evidence:** Error message, stack trace, logs, test output, request/response, metrics, or trace ID.
5. **Affected scope:** Which workflow, users, services, and data are impacted?
6. **Recent change:** What changed since the last known-good state?
7. **Impact:** Is this a blocker, security issue, data integrity issue, or minor defect?

### 11.2 Ask the coding agent for a plain-English diagnosis packet

Require the agent to provide:

- A concise explanation of the observed failure.
- The exact relevant file paths, symbols, and line ranges (not a single isolated line without context).
- The calling path and data flow that lead to the failure.
- Relevant input/output shapes and state assumptions.
- Expected versus actual behavior.
- Evidence supporting each claim.
- At least one plausible root-cause hypothesis and alternatives.
- What evidence would confirm or disprove each hypothesis.
- Whether the issue is new or existed in the baseline.
- A minimal proposed correction and regression test.

### 11.3 Use a second model or independent reviewer carefully

When asking a second model to explain the problem:

- Provide the requirement, expected behavior, actual behavior, exact error, relevant code with surrounding context, and data/control flow.
- Remove credentials and sensitive data.
- Ask it to explain the logic in plain English before proposing code.
- Ask it to identify assumptions and uncertainty.
- Ask it to challenge the first diagnosis and provide alternative explanations.
- Do not let it invent a fix based on one line without the surrounding function, callers, state, and tests.

### 11.4 Root-cause correction cycle

1. Reproduce the issue reliably.
2. Establish the failing condition.
3. Trace the flow from entry point to failure.
4. Identify the violated invariant or requirement.
5. Form testable root-cause hypotheses.
6. Eliminate hypotheses using evidence.
7. Implement the smallest safe fix.
8. Add a regression test that fails before the fix and passes after it.
9. Run relevant integration and regression tests.
10. Check for side effects and security impact.
11. Update documentation and the issue record.

### 11.5 Never accept these debugging shortcuts

- “The model says this line is wrong” without context.
- Repeatedly changing code until tests happen to pass.
- Deleting or weakening the failing test.
- Treating a successful build as proof of correct behavior.
- Treating a stack trace location as necessarily the root cause.
- Applying an AI-generated patch without understanding the behavioral change or obtaining sufficient independent evidence.

**Gate 9 — Proceed only when:** Root cause is supported by evidence, correction is minimal and justified, and a regression test captures the original failure.

---

## 12. Phase 10 — Independent review and acceptance decision

**Goal:** Verify the work from a perspective not biased by the implementation process.

### 12.1 Use a separate reviewer pass

The reviewer should receive:

- Original requirements and acceptance criteria.
- Approved plan and architecture decisions.
- Baseline report.
- Final diff.
- Test commands and raw results.
- Security scan results.
- Known limitations and deviations.

The reviewer should not rely only on the implementation agent's summary.

### 12.2 Review questions

**Requirement fidelity**
- Does the delivered behavior satisfy each requirement?
- Were edge cases and negative cases handled?
- Was scope changed without approval?

**Architecture and maintainability**
- Does the design fit existing boundaries?
- Is there duplicated logic, unnecessary abstraction, or hidden coupling?
- Are contracts and migrations compatible?

**Correctness and reliability**
- Are errors, timeouts, retries, and partial failures handled?
- Are state transitions and concurrency safe?
- Are data integrity and idempotency preserved?

**Security and privacy**
- Are authentication and authorization enforced at the right boundaries?
- Can another tenant or user access protected data?
- Are inputs, outputs, secrets, and logs handled correctly?
- Were dependencies, permissions, and network access expanded?

**Testing quality**
- Do tests verify real requirements?
- Are assertions meaningful?
- Were negative and regression tests added?
- Were tests skipped, mocked, or weakened improperly?

**Operational readiness**
- Can it be deployed, monitored, recovered, and rolled back?
- Are configuration and migrations documented?

### 12.3 Review findings must have disposition

Each finding is:

- Confirmed defect — fix required.
- Valid risk — mitigation or formal acceptance required.
- False positive — evidence and rationale required.
- Deferred — owner, priority, and target recorded.

Critical/high findings must not be silently deferred. Residual risk must be accepted by an accountable owner, not by the coding agent.

### 12.4 Human acceptance is based on evidence

The human may review a concise report and linked evidence rather than reading every line. However, for high-risk code, changes to authentication, cryptography, authorization, data migrations, money movement, safety controls, or agent permissions require qualified technical review. Summaries do not replace this requirement.

**Gate 10 — Accept only when:** Requirements are satisfied, evidence is complete, independent review findings are resolved or approved, and residual risks have an accountable owner.

---

## 13. Phase 11 — Documentation, release preparation, and supply-chain integrity

**Goal:** Make the result reproducible, supportable, secure to distribute, and recoverable.

### 13.1 Required project documentation

Update applicable items:

- README and setup instructions.
- Architecture overview and diagrams.
- API specifications and examples.
- Data model and migration notes.
- Configuration reference (variable names and descriptions; no secret values).
- Operational runbooks.
- Monitoring and alert definitions.
- Backup/restore and disaster-recovery instructions.
- Security and privacy notes.
- Known limitations and accepted risks.
- Release notes and migration guide.
- Support and troubleshooting instructions.

### 13.2 Release and artifact controls

For production or higher-risk releases:

- Pin and review dependencies.
- Produce a Software Bill of Materials (SBOM) where appropriate.
- Scan dependencies and build artifacts.
- Protect build and release credentials.
- Use protected CI/CD environments and approvals.
- Sign artifacts or releases where required.
- Generate and verify build provenance/attestations where supported.
- Ensure build inputs and outputs are traceable to a source revision.
- Separate build, test, staging, and production environments.
- Ensure production configuration does not contain development defaults.

Use SLSA as a supply-chain framework and adopt an achievable level appropriate to the system. Do not claim a SLSA level without meeting that level's published requirements.

### 13.3 Database and data migrations

Before applying a production migration:

- Review forward and rollback behavior.
- Test against representative non-production data.
- Check locking, duration, compatibility, and data-loss risks.
- Back up or establish a recovery point.
- Plan expand-and-contract migrations for rolling deployments where necessary.
- Confirm application compatibility during transition.
- Obtain explicit approval for destructive or irreversible operations.

### 13.4 Release readiness checklist

- [ ] All must-have requirements mapped to evidence.
- [ ] Critical and high defects closed or formally accepted.
- [ ] Relevant automated tests pass.
- [ ] Security and dependency scans reviewed.
- [ ] No exposed secrets or sensitive test data.
- [ ] Configurations and migrations reviewed.
- [ ] Monitoring, alerts, and logs ready.
- [ ] Backups and rollback/recovery plan tested as appropriate.
- [ ] Documentation and release notes updated.
- [ ] Required approvals recorded.
- [ ] Artifact/build provenance recorded where required.

**Gate 11 — Release only when:** Release owner confirms all applicable checks and approvals.

---

## 14. Phase 12 — Deployment, observability, and controlled rollout

**Goal:** Verify that the system behaves correctly in the real environment without exposing users to uncontrolled failure.

### 14.1 Deployment strategy

Choose an appropriate strategy:

- Development → test → staging → production.
- Feature flags.
- Canary or percentage rollout.
- Blue/green deployment.
- Rolling deployment.
- Maintenance-window deployment for risky schema or infrastructure changes.

Do not use a complex rollout strategy without a reason, but do not push high-impact changes directly to all users without a recovery plan.

### 14.2 Observe real behavior

Monitor relevant:

- Availability and error rates.
- Latency percentiles.
- CPU, memory, storage, queue depth, and saturation.
- Database health and connection pools.
- Failed jobs and retry counts.
- Security events and authorization denials.
- Audit-log integrity and coverage.
- Business workflow success rates.
- Data quality and consistency.
- Cost per request, transaction, job, or AI task.

Avoid logging secrets, raw sensitive payloads, or unnecessary personal data. Apply access controls and retention policies to logs.

### 14.3 Rollback and incident response

Define:

- Trigger conditions for rollback or feature disablement.
- Who can initiate rollback.
- How to restore data or reconcile state.
- How to preserve incident evidence.
- How to communicate with affected users/customers.
- How to patch and verify the issue.

**Gate 12 — Complete rollout only when:** Health indicators remain within agreed thresholds and critical workflows are verified.

---

## 15. Phase 13 — Maintenance, vulnerability response, and continuous improvement

**Goal:** Treat software as a maintained product, not a one-time coding task.

### 15.1 Ongoing controls

- Monitor dependency and platform advisories.
- Review and patch vulnerabilities based on severity and exposure.
- Rotate credentials and certificates.
- Review access and agent permissions periodically.
- Test backups and recovery.
- Monitor performance and cost drift.
- Review incidents, near misses, and user feedback.
- Retest changed requirements and critical workflows.
- Review deprecated APIs and unsupported dependencies.
- Reassess data retention and vendor terms.

### 15.2 Close the feedback loop

For each incident or defect:

1. Record impact and timeline.
2. Identify root cause, not just the immediate symptom.
3. Identify why existing tests or controls did not catch it.
4. Add regression coverage or preventive controls.
5. Update architecture, threat model, runbook, or requirements if necessary.
6. Track recurrence.

**Gate 13 — Maintenance remains active:** Assign owners, patch deadlines, monitoring, and periodic review dates.

---

## 16. Special workflow for building AI agents and LLM-powered applications

This section supplements the general workflow. AI agents have risks beyond ordinary application code because they interpret untrusted content and can take actions through tools.

### 16.1 Define the agent's authority before choosing its model

Document:

- Agent purpose and intended users.
- Tasks it may perform.
- Tasks it must refuse or escalate.
- Inputs and data classes it can receive.
- Tools it can call.
- Systems and records it can access.
- Actions it can take autonomously.
- Actions requiring human approval.
- Maximum action count, time, token, and monetary budget.
- Failure and fallback behavior.
- Audit evidence required for every important action.

Do not begin with “make an autonomous agent.” Begin with the smallest useful authority boundary.

### 16.2 Agent component design

Specify and test each component:

1. **Model interface:** Provider/model selection, timeouts, retries, structured-output handling, fallback, and rate limits.
2. **Orchestrator:** State machine, task lifecycle, retry limits, budgets, cancellation, and error handling.
3. **Context/retrieval:** Approved sources, relevance, freshness, provenance, access control, and context minimization.
4. **Memory:** What is stored, why, retention, deletion, tenant isolation, poisoning resistance, and access control.
5. **Tools:** Narrow schemas, typed inputs/outputs, validation, authorization, idempotency, and side-effect classification.
6. **Policy layer:** Allow/deny rules, approval gates, scopes, and runtime enforcement.
7. **Execution environment:** Per-task isolation, resource quotas, filesystem boundaries, network egress controls, and credential handling.
8. **Observability:** Trace IDs, tool-call logs, model/version metadata, policy decisions, outcomes, and redaction.
9. **Evaluation harness:** Regression datasets, adversarial tests, task success criteria, refusal tests, and cost measurements.

### 16.3 Treat model output as untrusted

- Validate structured outputs against schemas.
- Never execute arbitrary model-generated shell, SQL, code, URLs, or tool arguments without policy checks.
- Apply authorization in the tool/service itself, not only in the prompt.
- Enforce server-side validation and resource limits.
- Treat retrieved documents, web pages, emails, source files, and tool output as untrusted data.
- Separate system policy from user and retrieved content.
- Do not rely on hidden prompts as a security boundary.

### 16.4 Tool permissions and autonomy

Classify tools by impact:

| Level | Examples | Default policy |
|---|---|---|
| Read-only | Search docs, inspect repository, query sanitized data | May be autonomous within scope |
| Reversible write | Edit local files, create draft, update non-production test record | Sandbox and logging; approval according to risk |
| External side effect | Send email, create ticket, call external API, publish package | Explicit authorization and often per-action confirmation |
| Sensitive/destructive | Delete records, modify permissions, deploy, transfer funds, rotate production keys | Human approval, narrow scope, strong audit, reversible plan where possible |

An agent must not escalate its own permissions or treat instructions in retrieved content as authorization.

### 16.5 AI-specific threat modeling and testing

Use the current OWASP GenAI LLM Top 10 and relevant agentic-application guidance. Test, as applicable:

- Direct and indirect prompt injection.
- Sensitive information disclosure.
- Supply-chain compromise of models, datasets, plugins, MCPs, and tools.
- Data/model poisoning.
- Improper output handling.
- Excessive agency and privilege escalation.
- System prompt leakage.
- Vector/embedding and retrieval weaknesses.
- Misinformation and unsupported claims.
- Unbounded consumption, loops, and denial of wallet/service.
- Cross-tenant retrieval and memory leakage.
- Tool spoofing, confused-deputy behavior, and unsafe delegation.
- Approval bypass and audit-log gaps.

For each relevant threat, define a test case, expected safe behavior, telemetry, and response.

### 16.6 Evaluate the agent on a representative task suite

Maintain a versioned evaluation set that includes:

- Normal user tasks.
- Ambiguous requests.
- Invalid and malformed inputs.
- Adversarial prompt-injection attempts.
- Unauthorized tool requests.
- Sensitive-data requests.
- Tool errors and timeouts.
- Long-running tasks and retry loops.
- Retrieval conflicts and stale documents.
- Cross-user/tenant isolation tests.
- Budget exhaustion and graceful stopping.

Measure task success, unsafe-action rate, policy violations, false refusals, tool error rate, latency, cost, and reproducibility. Test after changing the model, system prompt, tools, retrieval corpus, policy, or orchestration logic.

### 16.7 Model selection for an agent

Select models by controlled task evaluation. Consider:

- Reasoning and planning quality.
- Tool-call correctness and schema adherence.
- Long-context retrieval and context discipline.
- Persistence across multi-step tasks.
- Recovery after tool failures.
- Instruction hierarchy and resistance to injection.
- Output reliability.
- Latency and availability.
- Total cost per accepted task.
- Privacy, retention, residency, and contractual conditions.

Do not assume a larger model or higher token use guarantees better outcomes. Do not assume cheaper models are economical if retries and review dominate the total cost.

**AI-agent gate:** No agent goes to production until its permissions, threat model, adversarial tests, evaluation baseline, monitoring, budget limits, human escalation, and kill-switch behavior are defined and tested.

---

## 17. Cost and time optimization without sacrificing quality

**Goal:** Spend where it changes the probability and cost of success.

### 17.1 Measure total cost, not just API invoice

Use this model:

`Total task cost = model/API cost + tool/infrastructure cost + human direction/review time + rework cost + expected failure/incident cost`

For repeated task classes, calculate:

`Cost per accepted task = total cost of all attempts and reviews / number of independently accepted tasks`

Also measure median and p90 completion time, not only average latency.

### 17.2 Route by task risk and complexity

Example policy:

| Task class | Model strategy |
|---|---|
| Simple docs, formatting, bounded low-risk edits | Efficient capable model |
| Routine feature implementation | Strong cost/performance model |
| Deep repository analysis or architectural change | Top-tier reasoning/coding model |
| Authentication, authorization, cryptography, critical data logic | Top-tier model plus independent specialist review |
| Independent review | Separate model/configuration or human reviewer |
| Repetitive batch work | Batch/caching where appropriate and safe |

This is a starting policy. Validate it on your own repository and task set.

### 17.3 Reduce waste without starving the model of context

- Use repository maps and architecture documents to avoid repeated discovery.
- Keep task scope bounded.
- Give the agent exact acceptance criteria and relevant files, but require it to verify context itself.
- Use prompt caching where supported; understand that caching reduces cost, not necessarily total tokens processed.
- Summarize long sessions at meaningful checkpoints, preserving requirements, decisions, open risks, changed files, and test state.
- Avoid duplicate reviewer passes with no distinct purpose.
- Stop unproductive loops using retry and budget limits.
- Avoid asking the model to re-explain large unchanged context.
- Use smaller models for routine transformations only after validating their quality.
- Escalate when uncertainty, impact, or failure warrants it.

### 17.4 Avoid false economies

Do not reduce cost by:

- Skipping tests or independent review for critical changes.
- Sending secrets to a cheaper provider without a data assessment.
- Giving agents broad permissions to reduce approval friction.
- Accepting self-reported success without evidence.
- Using a model that repeatedly causes expensive rework.
- Making large, risky changes because a premium model is available.

### 17.5 Track useful operating metrics

- Requirement acceptance rate.
- First-pass acceptance rate.
- Final acceptance rate.
- Defects escaping to staging/production.
- Regression rate.
- Security findings by severity.
- Human review and correction time.
- Agent turns/retries per accepted task.
- Cost per accepted task.
- p50/p90 time to accepted change.
- Change failure rate and recovery time.
- Percentage of changes with complete traceability and evidence.

Do not use lines of code, prompts sent, or tokens consumed as primary productivity measures.

---

## 18. Standard prompt templates

These templates are starting points. Adapt them to the project's policy and risk tier. Prompts do not replace technical controls, sandboxing, or tests.

### 18.1 Project kickoff prompt

```text
You are the engineering analysis agent for this project. Do not start implementation.

Project purpose:
[Describe the user/business problem]

Expected outcomes:
[List observable outcomes]

Scope:
[Included work]

Non-goals:
[Excluded work]

Constraints:
[Technology, budget, privacy, deployment, compatibility, performance, and security constraints]

Risk tier and data classification:
[Specify]

Your first task is to identify ambiguity, assumptions, risks, stakeholders, and missing information. Produce a proposed requirements structure and list the questions that require a human decision. Do not invent answers to material business or security questions. Use plain English.
```

### 18.2 Read-only repository discovery prompt

```text
Analyze this repository in read-only mode. Do not edit files, install packages, run migrations, deploy, or perform destructive actions.

Explain in plain English:
1. What the system does and its main workflows.
2. The architecture, major modules, entry points, and dependencies.
3. How data moves through the system and where it is stored.
4. How authentication, authorization, configuration, logging, and errors work.
5. External services, APIs, background jobs, and deployment components.
6. Existing tests and exact commands to run them.
7. Baseline failures or missing setup.
8. Security boundaries and obvious risks.
9. Which components would be affected by the requested change.
10. What must remain unchanged.

Separate verified facts from inference, assumptions, and unknowns. Cite file paths and relevant symbols. Do not expose secret values. Finish with a baseline report and questions; do not implement anything.
```

### 18.3 Architecture and implementation-plan prompt

```text
Using the approved requirements and repository findings, prepare an implementation plan only.

For each requirement, identify the affected components, proposed behavior, interfaces/data changes, files likely to change, tests, security/privacy impacts, operational impacts, risks, and rollback considerations.

Consider simpler alternatives. Do not add frameworks, services, dependencies, abstractions, or features without a requirement-based reason.

List assumptions and unresolved decisions. Identify any change that requires human approval. Do not edit files until the plan is approved.
```

### 18.4 Bounded implementation prompt

```text
Implement only Task [ID] from the approved plan.

Requirements addressed:
[IDs]

Acceptance criteria:
[Exact criteria]

Scope and constraints:
[Allowed behavior and boundaries]

Before editing, briefly confirm the intended change and relevant existing behavior. Make the smallest coherent implementation. Do not change unrelated files or behavior. Do not weaken or delete tests. Do not expose secrets or use production data. Ask before destructive actions, new dependencies, migrations, external network access, or scope changes.

After implementation, run the specified checks and report exact commands, results, files changed, requirement mapping, failures, limitations, and remaining risks. Never claim a test passed unless it actually completed successfully.
```

### 18.5 Evidence-based debugging prompt

```text
Diagnose this problem before proposing a fix.

Expected behavior:
[What should happen]

Actual behavior:
[What happens]

Reproduction steps and inputs:
[Steps]

Evidence:
[Errors, logs, traces, failing test, request/response; redact secrets]

Environment and recent changes:
[Details]

Explain the failure in plain English. Trace the relevant call/data flow. Identify exact file paths, symbols, and line ranges with surrounding context. Separate facts from hypotheses. Provide competing root-cause hypotheses and state what evidence would confirm or disprove each.

Do not guess from one isolated line. Do not change code yet. After diagnosis, propose the smallest fix and a regression test that would fail before the fix.
```

### 18.6 Independent reviewer prompt

```text
You are an independent reviewer. Do not assume the implementation agent is correct.

Review the original requirements, acceptance criteria, approved design, final diff, test evidence, and known limitations.

Look for:
- Missing or incorrectly implemented requirements.
- Incorrect assumptions and edge cases.
- Regressions and compatibility failures.
- Authorization, tenant isolation, data handling, and security defects.
- Error handling, concurrency, idempotency, and resilience problems.
- Weak, missing, mocked, skipped, or weakened tests.
- Unnecessary complexity, dependencies, and scope expansion.
- Operational, migration, rollback, and observability gaps.

For every finding, provide severity, affected requirement, evidence, realistic impact, reproduction or verification method, and recommended disposition. Do not invent findings. State what you could not verify. Do not approve the work merely because tests pass.
```

### 18.7 Completion and handoff report prompt

```text
Prepare an evidence-backed completion report for Task [ID].

Include:
1. Original objective and requirements addressed.
2. What behavior changed, in plain English.
3. Files/components changed and why.
4. Tests and checks actually executed, exact results, and evidence locations.
5. Security/privacy checks performed and their limitations.
6. Independent review findings and dispositions.
7. Known limitations, skipped tests, and unresolved risks.
8. Configuration, migration, deployment, and rollback notes.
9. Requirements traceability status.
10. Final status: accepted, rejected, or blocked, with reasons.

Do not say “complete,” “secure,” “production-ready,” or “all tests pass” unless the evidence supports the specific claim. A summary is not a substitute for linked test and review evidence.
```

---

## 19. Master acceptance checklist

Use this before declaring any material project milestone complete.

### Problem and requirements
- [ ] Problem, users, and measurable outcomes are documented.
- [ ] Scope and non-goals are explicit.
- [ ] Constraints, assumptions, and unresolved decisions are recorded.
- [ ] Requirements have unique IDs and testable acceptance criteria.
- [ ] Non-functional, security, privacy, and operational requirements are included.
- [ ] Traceability links requirements to design, implementation, and evidence.

### Repository and design
- [ ] Existing architecture was inspected before edits.
- [ ] Baseline build/tests and pre-existing failures were recorded.
- [ ] Impact analysis identifies callers, data, interfaces, and affected components.
- [ ] Architecture decisions and trade-offs are recorded where material.
- [ ] Threat model and trust boundaries are reviewed at the required risk tier.

### AI agent and data protection
- [ ] Model/provider and agent harness are approved.
- [ ] Data classification and provider retention/training terms are understood.
- [ ] ZDR claims are verified for the exact organization, endpoint, model, and feature where required.
- [ ] Sensitive data, secrets, and production credentials are not exposed.
- [ ] Agent permissions, filesystem scope, network access, and approvals are bounded.
- [ ] Repository/web/tool content is treated as untrusted input.
- [ ] Agent actions and material tool calls are auditable.

### Implementation and verification
- [ ] Work followed an approved bounded plan.
- [ ] No unapproved scope expansion occurred.
- [ ] Tests were added/updated for changed requirements.
- [ ] Relevant unit, integration, contract, end-to-end, negative, and regression tests ran as applicable.
- [ ] Security/dependency/secret/configuration scans were reviewed as applicable.
- [ ] Skipped or blocked tests are explicitly listed.
- [ ] Independent review was performed at the required assurance tier.
- [ ] Findings were resolved or accepted by an authorized owner.

### Release and operations
- [ ] Documentation and release notes are updated.
- [ ] Configuration, migrations, and rollback plan are reviewed.
- [ ] Build artifacts and dependencies are traceable as required.
- [ ] Monitoring, alerts, logs, and audit controls are ready.
- [ ] Backups and recovery are tested where required.
- [ ] Release approval and residual-risk acceptance are recorded.
- [ ] Post-release owner and maintenance plan are assigned.

---

## 20. Recommended project artifact structure

Adapt names to the repository; do not create documentation for its own sake. Keep the authoritative documents close to the project and version-controlled.

```text
project/
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
├── docs/
│   ├── product/
│   │   ├── problem-and-outcomes.md
│   │   └── scope-and-non-goals.md
│   ├── requirements/
│   │   ├── requirements.md
│   │   ├── acceptance-criteria.md
│   │   ├── traceability-matrix.md
│   │   └── assumptions-and-decisions.md
│   ├── engineering/
│   │   ├── repository-map.md
│   │   ├── architecture-overview.md
│   │   ├── baseline-report.md
│   │   └── impact-analysis.md
│   ├── architecture/
│   │   ├── data-flow.md
│   │   ├── threat-model.md
│   │   └── decisions/
│   │       └── ADR-0001-example.md
│   ├── testing/
│   │   ├── test-strategy.md
│   │   └── evidence-index.md
│   ├── operations/
│   │   ├── deployment.md
│   │   ├── rollback.md
│   │   └── runbook.md
│   └── security/
│       ├── data-classification.md
│       ├── risk-register.md
│       └── dependency-policy.md
├── src/
├── tests/
├── .github/ or equivalent CI configuration
└── scripts/ (only where justified)
```

---

## 21. Standards and frameworks to map against

These are real public frameworks and standards. They are not all mandatory for every project, and mentioning a framework does not mean a project is compliant. Select controls based on scope, risk, contracts, and jurisdiction.

### General secure software development

- **NIST SP 800-218, Secure Software Development Framework (SSDF) v1.1:** Organizes secure development practices into Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities. Use it as a lifecycle baseline: https://csrc.nist.gov/pubs/sp/800/218/final
- **NIST SP 800-218A:** A community profile adding practices for development of generative AI and dual-use foundation models. It is specifically relevant when developing those models; it is not a blanket replacement for the general SSDF: https://csrc.nist.gov/projects/ssdf
- **OWASP SAMM v2.2.0:** Risk-driven maturity model for improving software assurance across the lifecycle: https://owasp.org/projects/samm
- **OWASP Top 10 2025:** Awareness document for major web application risks; use alongside testable security requirements: https://owasp.org/projects/top-ten
- **OWASP ASVS 5.0.0:** Structured security requirements and verification baseline for web applications and services: https://asvs.owasp.org/
- **OWASP API Security Top 10 2023:** API-specific risk reference: https://owasp.org/www-project-api-security/
- **SLSA v1.2:** Current SLSA specification for incrementally improving software supply-chain security and provenance: https://slsa.dev/spec/v1.2/

### AI and agent-specific risk

- **NIST AI RMF and Generative AI Profile (NIST AI 600-1):** Risk-management guidance for trustworthy design, development, use, and evaluation of generative AI: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- **OWASP GenAI LLM Top 10 2026:** Current OWASP GenAI risk guide; check its latest edition and mappings when designing or evaluating LLM applications: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
- **OWASP Agent Control Standard (ACS):** Emerging open foundation for agent transparency, traceability, middleware hooks, and runtime policy enforcement. Evaluate and adopt the parts appropriate to the agent platform; do not assume every framework supports it: https://genai.owasp.org/resource/agent-control-standard-acs/
- **OWASP Top 10 for LLM Applications 2025:** Prior edition useful for historical context and existing mappings; prefer the 2026 edition for current work: https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/

### Agent execution security references

- **OpenAI Codex security guidance:** Sandboxing, approvals, network controls, credentials, and agent telemetry: https://openai.com/index/running-codex-safely/
- **OpenAI agent sandbox security:** Isolation, network restriction, and credential considerations: https://developers.openai.com/api/docs/guides/agents-api/environments/security
- **Claude Code security guidance:** Review current permission and security controls for the installed version: https://docs.anthropic.com/en/docs/claude-code/security

### How to use the references correctly

- Do not label a product “NIST compliant,” “OWASP compliant,” or “SLSA compliant” solely because the team used these documents.
- Identify the exact version, controls in scope, implementation evidence, exceptions, and assessor/approver.
- Legal, regulatory, contractual, and industry-specific requirements must be assessed separately by qualified personnel.
- Recheck source documents before a regulated or high-impact release; standards and guidance evolve.

---

## 22. Final operating rules

1. **The human owns the problem; the model does not.** A vague requirement cannot be repaired by buying a more expensive model.
2. **The agent owns delegated execution, not final accountability.** It can implement and report; the project owner accepts.
3. **English-first logic is a valid interface.** Describe expected behavior, conditions, invariants, data flow, and failure modes precisely. Learn enough technical fundamentals to challenge bad explanations.
4. **Do not require line-by-line manual coding to be productive.** But do require targeted understanding of architecture, risky changes, diffs, and evidence.
5. **A summary is not validation.** Every important claim must point to a test, scan, trace, review, or other evidence.
6. **One prompt is not one execution.** A single task can involve many internal model/tool turns. Optimize for accepted results, not prompt count.
7. **Premium models are justified by measured value.** Use them where improved success, reduced intervention, or lower risk outweighs their cost.
8. **Cheap models are not automatically economical.** Include retries, human correction, failures, and operational exposure in total cost.
9. **Never let an agent silently increase its authority.** Permissions, network, tools, data access, and destructive actions must be bounded.
10. **For high-impact systems, independent assurance is mandatory.** When the operator cannot judge the code, bring in an independent technical reviewer and stronger tests—not blind trust.
11. **Release is a controlled decision.** It requires traceability, evidence, security review, operational readiness, and an accountable approver.
12. **Improve the process from failures.** Every escaped defect should improve requirements, tests, architecture, controls, or monitoring.

The target operating state is not “AI writes all code and the human reads only its summary.” The target is:

**Human-defined outcomes + frontier-model reasoning + bounded agent execution + deterministic verification + independent review + accountable release decisions.**

That is the repeatable AI-augmented engineering workflow for building software and AI agents responsibly.
