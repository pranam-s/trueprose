# Rate limits

LumenAPI rate-limits accounts to keep usage fair and performance consistent
for everyone.

### Standard limits

Default limits are 1,000 requests per hour on the free tier and 10,000
requests per hour on the pro tier. Exact limits can vary by endpoint
category and other factors. Pro-tier accounts also get a burst allowance of
50 concurrent requests.

### Rate limit errors

When you exceed your limit, the API returns a 429 status code. The response
includes a `Retry-After` header that tells you when you can resume. We
recommend exponential backoff in your client.

If you consistently hit your limits, it may be time to upgrade your plan or
optimize your integration. For higher limits, the enterprise plan offers
custom configurations; contact sales.
