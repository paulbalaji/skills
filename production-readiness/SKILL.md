---
name: production-readiness
description: Assess whether a service, API, worker, or application is ready for launch, wider exposure, or a traffic increase. Use for operational readiness reviews and prioritised launch checklists covering capacity, cost, abuse controls, monitoring, and recovery. For a routine diff review, stay scoped to the change.
license: MIT
metadata:
  author: paulbalaji
  version: "1.0.0"
---

# Production readiness

Start with the decision the operator needs to make. A limited rollout and a
public launch can have different answers. Keep assessments read-only. A launch
recommendation grants no permission to deploy, change provider settings, send
test pages, or generate traffic.

## Establish the launch conditions

Pin the revision, target environment, intended audience, expected peak demand
and relevant service objectives, provider quotas or spend limits. Use existing
plans, deployment manifests, dashboards and runbooks. State assumptions when
figures are missing. Ask only for information that changes the decision and
cannot be established from available evidence.

Follow a representative request or job from admission to completion. Include
shared dependencies, queued work and durable writes. Identify who owns each
operational decision. Separate evidence from source, CI, deployed configuration
and observed runtime behaviour. Record the environment and time window for
live evidence. An inaccessible provider dashboard leaves a control unverified.

## Evaluate the relevant controls

- **Access and abuse.** Match edge rules, authentication and quotas to the
  intended clients and privileged actions. Check the scope of each limit
  (account, tenant, IP, replica or fleet), its reset window and what happens
  when the limiter is unavailable. Consider MFA for privileged access. Only
  consider signup, email, challenge or payment controls where those flows
  exist. Account for shared networks, automated clients and false positives.
- **Capacity and cost.** Translate admitted work into downstream units. For
  example, 40 requests/s × 3 calls/request × 2 total attempts/call gives up
  to 240 calls/s at sustained load before background work. Compare like time
  windows, include bursts and check shared capacity across replicas. Distinguish
  a spend notification from a cap that actually stops work.
- **Degraded operation.** Trace a slow dependency through deadlines,
  cancellation, retry budgets, queue bounds and backpressure. Establish what
  clients see when work is shed and how workers resume without duplicating
  effects. Use existing tests and incident evidence to support conclusions.
- **Detection and data handling.** Connect each material failure to a user
  symptom, metric, alert recipient and first response. Check whether operators
  can correlate a failed operation across services while keeping credentials
  and sensitive payloads out of telemetry. Verify access and retention policy.
- **Recovery.** Identify the signal to pause rollout, who can stop new work,
  what happens to in-flight work and how to verify recovery. Check rollback
  compatibility with persisted state. For durable data, compare the last
  successful restore exercise with recovery time and data loss objectives.

## Give a launch decision

Lead with **ready**, **ready with conditions**, **hold**, or **insufficient
evidence** for the named scope. Explain the deciding constraint. If a smaller
rollout is viable, give its supported limit and stop condition.

Order the checklist by what must happen before launch, during rollout and
afterwards. For each action give the impact, evidence location, owner if known
and a concrete acceptance check. Distinguish code changes, infrastructure
settings and operational work. Keep unknowns separate from confirmed gaps and
state the smallest check that would resolve each material unknown.
