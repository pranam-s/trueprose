# Review AI Agent Skills Before You Install Them

AI agents are becoming more useful and more connected. Teams can now extend an agent with third-party skills, `SKILL.md` folders, MCP servers, plugins, and other integrations that let it browse systems, call APIs, modify files, and automate operational work.

That flexibility is also a new software supply-chain risk. An extension can be nothing more than a small config file or a handy GitHub repository and still shape what the agent executes, what data it accesses, and where that data goes. Engineering managers should make review mandatory before any third-party skill is installed in a development or production environment.

Malicious code isn't the whole problem. A skill can contain unsafe instructions, request more permissions than it needs, encourage an agent to upload sensitive files, or install dependencies from an untrusted source. MCP servers and plugins may have access to credentials, internal APIs, source code, customer records, or local development environments. One compromised repository, maintainer account, or dependency can turn a seemingly harmless productivity tool into an entry point for a broader incident.

Start with provenance and scope: who maintains the project, how long it has existed, whether releases are signed or reviewed, whether dependencies are pinned. Then read the entire `SKILL.md`, the setup instructions, the installation scripts, and the configuration examples. The marketing description isn't enough on its own. What to look for:

- requested permissions
- network destinations
- shell commands
- credential handling
- filesystem access
- anything that tells the agent to bypass safeguards or conceal its actions from users

Automated screening can be a useful first pass. Agent Skills Hub indexes more than 186,000 GitHub repositories, grades skills against 11 red-flag categories (credential harvesting, data exfiltration, `curl | sh` installers), and refreshes every 8 hours. That kind of coverage helps teams find suspicious patterns at scale. A score should support human review, not replace it. Context matters, and a clean result is not a guarantee that a skill is safe.

Approval itself should stay lightweight, with clear ownership. Low-risk skills get repository review, a permission check, and a test in a sandbox. Anything that can reach production systems, secrets, customer data, or financial operations goes to security for explicit approval. Run agents with least-privilege tokens, in isolated runtimes, behind restricted network access, and on separate credentials for testing. Log agent actions, and watch for outbound requests, file access, and command execution that don't look normal.

Teams also need an exit plan. Know how to uninstall a skill, revoke its credentials, remove cached data, and identify the systems it may have touched. Reassess extensions when they change owners, dependencies, permissions, or installation methods.

None of this is meant to block experimentation. It treats an agent extension like any other software dependency: discoverable, reviewable, limited in scope, observable in production. A few minutes of scrutiny before installation can keep an agent from turning trusted access into an avoidable security incident.
