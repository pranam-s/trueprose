# some things I've learned about microservices

Hello! I've been working with distributed systems for a bunch of years now, and I've watched microservices go from "a thing a few companies do" to basically the default answer for how you build scalable applications. I think they *are* a real shift in how we design software. The benefits are real too. You can deploy services independently, different teams can use different technologies, and when one service has a bug it doesn't necessarily take everything else down with it.

But microservices are still distributed systems, distributed systems are complicated, and I think a lot of teams find out exactly how complicated after they've already committed. They're not the right choice for every project. The more useful question isn't really "are microservices good or bad", it's "is your organization ready to operate the extra complexity?"

The rest of this post is some things I've learned about that (mostly the parts conference talks don't usually mention).

No source for: concrete examples, numbers, or incidents behind the promised lessons (the draft is intro only, add real ones before publishing). Removed as staging, no claims lost: "ever-evolving landscape", "not just a trend" pivot, the "silver bullet" question, "Buckle up". Title rewritten in the author's register. Its claims (microservices are now the standard choice, and there are costs teams find out about too late) are preserved in the body.
