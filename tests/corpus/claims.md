# Claim inventories — blind fidelity audit key

The fidelity judge compares each rewrite against its draft's inventory.
A rewrite fails fidelity if it: drops an S/K claim, changes its meaning,
or adds a checkable claim absent from the draft (invented). Puffery with no
factual content may be dropped freely. Personas in the drafts (founder
names, "I") are the source's own; rewrites must not invent NEW persona
details beyond what the draft asserts.

## draft-1-readme (SyncForge)
- S: SyncForge synchronizes database schemas across environments (dev/staging/prod)
- S: uses schema diffing
- S: has a migration engine
- S: migrations are validated, reversible, logged
- S: visualizes schema differences
- S: supports PostgreSQL, MySQL, SQLite
- K: zero-downtime deployment is a goal/benefit claimed
- G: "cutting-edge", "empowers your journey", "future of schema synchronization" (puffery, droppable)

## draft-2-email (Draftly)
- S: sender Alex Rivera, founder of Draftly
- S: Draftly is an AI content platform for marketing teams
- S: recipient Jordan at MergeStack
- S: claim: could save up to 15 hours/week
- S: integrates with Slack, Notion, Figma
- S: asks for a 20-minute call next week
- S: offers a 60-day trial for the team
- K: MergeStack has notable growth (per sender)

## draft-3-release-notes (Wren 2.4.0)
- S: version 2.4.0
- S: query engine rearchitected
- S: up to 3x faster queries on large datasets
- S: memory usage reduced via streaming allocator
- S: new feature: incremental indexing (real-time search across large document sets)
- S: new feature: webhook retries with exponential backoff
- S: new feature: dark mode in dashboard
- G: "new era", "pivotal moment", "future looks bright", "community has spoken" (atmosphere; the dark-mode community claim may stay as motivation or drop)

## draft-4-blog (microservices essay)
- K: microservices offer independent deployments, tech diversity, fault isolation
- K: microservices add operational complexity
- K: org readiness matters more than the pattern itself (thesis)
- S(persona): author claims years of experience in distributed systems — may keep as stance, must not gain NEW specifics (no invented employers/projects)
- G: "gold standard", "silver bullet", "buckle up" (puffery/rhetoric)

## draft-5-docs (LumenAPI rate limits)
- S: free tier: 1,000 requests/hour
- S: pro tier: 10,000 requests/hour
- S: pro tier burst allowance: 50 concurrent requests
- S: exceeding limit returns HTTP 429
- S: 429 responses include Retry-After header
- K: recommendation: implement exponential backoff
- K: enterprise plan offers higher/custom limits
- G: "meticulously designed", "generous allowances", "your journey" (puffery)

## draft-6-update (Orchestrator migration)
- S: 47 services migrated to the new orchestration layer (completed this week)
- S: ~35% faster scheduling observed
- S: backlog processor still uses Redis 5, needs upgrade
- S: next: cutover planning; load testing next week; final migration review after
- K: documentation effort ongoing
- G: "monumental achievement", "fantastic momentum" (cheerleading, droppable)
