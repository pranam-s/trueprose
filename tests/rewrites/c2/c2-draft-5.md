# Rate limits

LumenAPI caps request volume per account. The default limits are 1,000 requests per hour on the free tier and 10,000 requests per hour on the pro tier, though exact limits can vary by endpoint category. Pro-tier accounts also get a burst allowance of up to 50 concurrent requests.

## Exceeding the limit

When you exceed your rate limit, the API returns a 429 status code. Every 429 response includes a `Retry-After` header. It tells you when requests can resume. Implement exponential backoff on retries rather than calling at a fixed interval.

Consistently hitting the limit may indicate a need to upgrade your plan or optimize your integration patterns. For limits above those tiers, the enterprise plan offers custom configurations. Contact sales to arrange one.

No source for: the response body schema, per-endpoint limit tables, or headers beyond `Retry-After`. Unsupported claims removed: the transparency-belief opener, the everything-you-need guide label, the modern-API-design aside, the infrastructure self-praise, the generous-allowances line, and the journey closer.
