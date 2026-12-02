## Rate limits

Rate limits at LumenAPI depend on your account tier. This page lists the
defaults and what to do when you hit one.

### Standard limits

Free-tier accounts get 1,000 requests per hour. Pro-tier accounts get 10,000
requests per hour, plus a burst allowance of 50 concurrent requests. These
are defaults, and actual limits can vary by endpoint category and other
factors.

### 429 responses

Exceed the limit and the API returns a 429. The response includes a
`Retry-After` header telling you when you can resume. Handle them with
exponential backoff.

Consistently hitting the limit is usually a sign that you should either
upgrade to a plan that fits your usage, or optimize how the integration
makes its calls. The enterprise plan offers custom limits for teams that
need more. Contact sales to set it up.

<!-- Unsupported claims removed: the we-believe mission framing, the
comprehensive-guide scaffolding, robust and meticulously-designed
infrastructure praise, generous allowances, safeguard-the-platform, and the
support-your-journey closer. The may-vary hedge kept. No source for:
per-endpoint limit values, enterprise pricing, or a contact link. -->
