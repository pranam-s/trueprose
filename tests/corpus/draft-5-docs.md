# Draft 5 — Docs page: Rate limits (AI-drafted, to be humanized)

## Understanding Rate Limits

At LumenAPI, we believe that rate limiting should be transparent and
predictable. This comprehensive guide covers everything you need to know
about our rate limiting system.

### Overview

Rate limits are an essential component of modern API design, playing a
vital role in ensuring fair usage and maintaining optimal performance for
all users. Our robust rate limiting infrastructure is meticulously
designed to safeguard the platform while offering generous allowances.

### Standard Limits

The API enforces the following default limits: 1,000 requests per hour for
free-tier accounts and 10,000 requests per hour for pro-tier accounts.
It's worth noting that these limits may vary depending on various factors
and endpoint categories. Furthermore, burst allowances of 50 concurrent
requests are available for pro-tier accounts.

### Handling Rate Limit Errors

When you exceed your rate limit, the API will return a 429 status code.
The response includes a `Retry-After` header indicating when you can
resume. We recommend implementing exponential backoff strategies in your
applications. Additionally, it is important to note that consistently
hitting rate limits may indicate a need to upgrade your plan or optimize
your integration patterns.

Should you require higher limits, our enterprise plan offers customized
solutions tailored to your specific needs. Contact our sales team to
learn more about how we can support your journey.
