## Release 2.4.0

Version 2.4.0 is out, and this one is mostly about speed.

### Performance Enhancements

We rearchitected the query engine from the ground up. Benchmarks show queries running up to 3x faster on large datasets. The new streaming allocator also cuts memory usage considerably.

### New Features

- **Incremental indexing:** real-time search across millions of documents
- **Webhook retries:** failed deliveries now retry automatically with exponential backoff
- **Dark mode:** a new theme across the dashboard, by popular request from the community

### Looking Ahead

A major release always comes with a few rough edges, but the team is confident that 2.4.0 is a significant leap forward. More updates soon.
