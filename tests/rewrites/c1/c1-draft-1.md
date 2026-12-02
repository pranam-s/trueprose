# SyncForge

SyncForge keeps database schemas consistent across your development, staging,
and production environments. It diffs the schemas and generates the migrations
to reconcile them, and its interface shows the differences so developers can
see what will change.

The migration engine applies changes with zero downtime. Every migration is
validated before it runs, can be reversed, and is logged.

SyncForge supports PostgreSQL, MySQL, and SQLite, and suits solo developers
as well as large teams.
