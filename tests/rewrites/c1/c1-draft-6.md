Hey team,

Orchestrator migration update: we hit a big milestone this week. All 47
services are now running on the new orchestration layer, and the project is
still on track.

Scheduling is roughly 35% faster across the board, which is ahead of what we
expected. The team has also been documenting every component as we go so
future maintainers have something to work from.

Two open issues: the legacy job scheduler is giving us trouble (we're
working on a fix), and the backlog processor still runs Redis 5, which needs
an upgrade.

Next up is cutover planning. Load testing happens next week, followed by the
final migration review. Ping me with questions, or if you want a deeper dive
on any part of this.
