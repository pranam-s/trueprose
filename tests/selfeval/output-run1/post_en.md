# Review AI Agent Skills Before You Install Them

Teams can now extend an AI agent with third-party skills: `SKILL.md` folders, MCP servers, plugins, and other integrations. Each one lets the agent browse systems, call APIs, modify files, and automate operational work. That flexibility is also a new software supply-chain risk.

An extension can look like a small config file or a tidy GitHub repo and still influence what the agent executes, what data it accesses, and where that data goes. Engineering managers should make review mandatory before any third-party skill gets installed in a development or production environment.

A skill doesn't have to be obviously malicious to be a problem. It can carry unsafe instructions, ask for more permissions than it needs, nudge the agent into uploading sensitive files, or pull dependencies from an untrusted source. MCP servers and plugins may also have access to credentials, internal APIs, source code, customer records, or local development environments. And a single compromised repository, maintainer account, or dependency can turn a seemingly harmless productivity tool into the entry point for a broader incident.

Start every review with provenance and scope. Who maintains the project, and for how long? Have the releases been signed or reviewed? Are dependencies pinned? Then read the whole package: the full `SKILL.md`, the setup instructions, the installation scripts, the configuration examples. Marketing copy doesn't count as review. What you're looking for:

- the permissions it requests
- the network destinations it talks to
- shell commands it runs
- how it handles credentials
- what it touches on the filesystem
- anything that tells the agent to bypass safeguards or conceal its actions from users

Automated screening helps as a first pass. Agent Skills Hub indexes more than 186,000 GitHub repositories, grades skills against 11 red-flag categories (credential harvesting, data exfiltration, `curl | sh` installers), and refreshes every 8 hours. At that scale it turns up patterns a manual review would miss. A score should support human review, though, not replace it. Context matters. A clean result doesn't guarantee a skill is safe.

Put a lightweight approval process in place and give it a clear owner. Low-risk skills need a repository review, a permission check, and a sandbox test. Anything that can reach production systems, secrets, customer data, or financial operations needs security involved and explicit approval. Run skills under least-privilege tokens, isolated runtimes, and restricted network access, and keep separate credentials for testing. Log agent actions, and watch for unusual outbound requests, file access, and command execution.

Define an exit plan before you need it. Know how to uninstall a skill, revoke its credentials, remove cached data, and identify which systems it may have touched. Reassess any extension that changes owners, dependencies, permissions, or installation methods.

The goal isn't to block experimentation. It's to make agent extensibility work like any other software dependency: discoverable, reviewable, limited in scope, observable in production. A few minutes of scrutiny before installation can stop an agent from turning trusted access into an avoidable security incident.
