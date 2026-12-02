## Understanding Rate Limits

### Overview

LumenAPI enforces rate limits to keep usage fair and the platform performing well for everyone. The limits are meant to be transparent and predictable, and this page explains how the system works.

### Standard Limits

Default limits are 1,000 requests per hour for free-tier accounts and 10,000 requests per hour for pro-tier accounts. Exact limits can vary by endpoint and a few other factors. Pro-tier accounts also get burst allowances of 50 concurrent requests.

### Handling Rate Limit Errors

When you exceed your rate limit, the API returns a `429` status code with a `Retry-After` header that tells you when you can resume. Use exponential backoff in your application rather than retrying immediately.

If you're hitting the limit consistently, that's usually a sign to either upgrade your plan or optimize your integration patterns. For higher limits, our enterprise plan offers customized solutions — contact our sales team and we'll work something out for your needs.
