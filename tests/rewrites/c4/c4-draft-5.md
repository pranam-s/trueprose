## Rate limits

LumenAPI enforces rate limits based on your account tier. The defaults are
1,000 requests per hour on free and 10,000 requests per hour on pro.
Pro-tier accounts also get a burst allowance of 50 concurrent requests.
These are defaults, and actual limits can vary by endpoint category and
other factors.

### Rate limit errors

Exceeding your limit returns an HTTP 429. The response includes a
`Retry-After` header indicating when you can resume. We recommend
implementing exponential backoff in your application. If you're hitting the
limit consistently, that may be a sign you need to upgrade your plan or
optimize your integration patterns.

If you need more than the pro allowances, the enterprise plan supports
custom limits. Contact our sales team to learn more.

Unsupported claims removed: the stated belief in transparent limiting, the everything-you-need guide framing, praise adjectives on the infrastructure, generosity claims, and the journey closing line. Hedges kept at source strength: limits can still vary by endpoint category and other factors, and consistent limiting may still point to an upgrade or to changes in the integration.
