# Implementation Roadmap: Real-Time Fraud ML Platform

## Phase 0 — baseline

Run the documented local and Docker paths, retain test/build evidence, diagram the current request flow and list every simulated boundary. Define users, SLOs, quality metrics (PR-AUC, recall at fixed FPR, expected loss, calibration, drift, p99 latency and approval rate), security classification and budget.

## Phase 1 — engineering foundation

Add structured configuration, provider protocols, consistent errors, database migrations, repository layer, idempotency, structured telemetry and CI security gates. Replace shared API key with local OIDC-compatible authentication and role/tenant authorization tests.

## Phase 2 — durable workflow

Provision object/database/search stores and a queue. Implement asynchronous jobs, checkpoints, bounded retries, DLQ, replay and outbox events. Enforce `the recorded decision is reproducible from immutable features, model, threshold and policy versions` in domain and storage layers. Add backup/restore tests.

## Phase 3 — managed AI

Implement one AWS and/or Azure adapter for feature engineering, calibrated scoring, thresholding, explainability, drift, labels and retraining. Add model/prompt/config registry, structured outputs, token/cost accounting, golden datasets, offline evaluation and adversarial suites. Keep the deterministic adapter for fast tests.

## Phase 4 — product experience

Add real identity/session handling, job status/progress, accessible error/loading states, audit/history views, pagination/filtering, review/approval experiences and administrator controls. Test browsers and accessibility.

## Phase 5 — platform and release

Modularize Terraform, remote state, networking, registry, workload identity, secrets, compute, data services, DNS/TLS, WAF, telemetry and budgets. Add staging, migrations, smoke/evaluation gates, canary and rollback automation.

## Phase 6 — scale and resilience

Load/soak test transactions/sec, feature reads, hot accounts, event lag, score latency, feedback and history. Tune autoscaling and quotas. Exercise provider outage, throttling, poison messages, restore, regional recovery and bad-model rollback. Conduct threat-model and operational-readiness review.

## Definition of complete

Each milestone has acceptance tests, security/privacy review, telemetry, docs, cost estimate, rollout/rollback and named owner. Keep a decision log and demo improvements at every phase rather than attempting an unreviewable big-bang rewrite.
