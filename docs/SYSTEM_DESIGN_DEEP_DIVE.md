# System Design Deep Dive: Real-Time Fraud ML Platform

## Requirements discovery

The product solves low-latency explainable transaction risk decisions. Before drawing components, clarify users, tenancy, data classification, regions, volume, latency, availability, quality, retention, audit, cost and human-control requirements. Separate functional requirements from quality attributes and rank the latter; no architecture optimizes everything.

## End-to-end flow

`event intake → validation → online feature lookup → model score → policy threshold → decision → explanation → event log → delayed feedback`

The central invariant is: **the recorded decision is reproducible from immutable features, model, threshold and policy versions.** Enforce it in deterministic code and storage constraints, not in a prompt. The synchronous API should validate, authenticate, authorize and create work quickly. Expensive or retryable stages belong on durable queues. Workers claim jobs, persist checkpoints, publish versioned events and quarantine poison inputs.

## Service boundaries

- Edge: TLS, WAF, quotas, request limits and identity verification.
- API: contracts, authorization, idempotency and orchestration initiation.
- Domain: state machine, invariants and policy decisions.
- AI adapters: provider SDKs, model versions, timeout/retry and structured-output validation.
- Data plane: immutable source artifacts, transactional metadata, indexes and caches.
- Workers: bounded concurrency, checkpoints, DLQ and replay.
- Control plane: configuration, prompt/model registry, evaluation, rollout and audit.
- Observability: logs, metrics, traces, quality signals and cost attribution.

## Consistency and failure

Use a transaction plus outbox when state and an event must agree. Expect at-least-once delivery and deduplicate by event/idempotency key. Define terminal, retryable and human-review states. Apply timeouts at every network boundary and make retry budgets smaller than caller deadlines. Circuit-break degraded dependencies and expose partial status honestly.

## Scaling interview calculation

Estimate traffic from transactions/sec, feature reads, hot accounts, event lag, score latency, feedback and history. Convert daily volume to average and peak requests/sec; multiply arrival rate by average service time to estimate concurrency. Size queue consumers from service rate, target drain time and headroom. Estimate storage from payload size × retention × replicas/index overhead. State assumptions, compute an order of magnitude, identify the first bottleneck and explain the measurement that triggers scaling.

## Trade-offs

Discuss synchronous versus queued work, relational truth versus denormalized read models, managed services versus portability, exact consistency versus availability, retrieval/model quality versus latency/cost, and single-region simplicity versus regional resilience. Record important decisions as ADRs with context, choice, alternatives, consequences and reversal plan.

## Evolution

Start as a modular monolith with durable adapters. Extract workers/services only when independent scaling, isolation, ownership or release cadence justifies operational complexity. Preserve contract tests and telemetry across each extraction.
