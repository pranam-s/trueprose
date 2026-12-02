Hey team. Orchestrator migration update: we're on track.

The big one this week: all 47 services are now on the new orchestration
layer. Scheduling is ~35% faster across the board, better than we expected.
We're also writing docs as we go so future maintainers have something to
work from.

A couple of things still need work. The legacy job scheduler has been
giving us some trouble (fix in progress), and the backlog processor is
still on Redis 5, which needs an upgrade.

Next is cutover planning. Load testing runs next week, with the final
migration review after that. Questions about any of this, ping me.

Unsupported claims removed: the celebration emoji, bold section labels, the update-scale adjective, milestone and journey framing, achievement inflation, the noting hedge, the confidence assurance, and the momentum closer. Kept at source vagueness: the scheduler trouble stays named only as the legacy job scheduler, with no cause or fix, because the source names none.
