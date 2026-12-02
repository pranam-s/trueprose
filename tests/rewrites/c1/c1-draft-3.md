# Wren 2.4.0

### Performance

The query engine has been rearchitected, and benchmarks show queries running
up to 3x faster on large datasets. The new streaming allocator also reduces
memory usage.

### New features

- Incremental indexing: real-time search across millions of documents
- Webhook retries: failed deliveries now retry automatically with exponential
  backoff
- Dark mode: a new dark theme across the dashboard, a frequent request from
  the community
