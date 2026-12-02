# Review AI Agent Skills Before You Install Them

AI agents now take third-party extensions: skills, `SKILL.md` folders, MCP servers, plugins, and other integrations. An extended agent can browse systems, call APIs, modify files, and automate operational work.

That flexibility also creates a new software supply-chain risk. An extension may look like a small configuration file or a convenient GitHub repository, yet it can influence what the agent executes, what data it accesses, and where that data goes. Review should be mandatory before any third-party skill is installed in a development or production environment, and engineering managers are the ones who have to enforce it.

The risk doesn't stop at obviously malicious code. A skill can contain unsafe instructions, request excessive permissions, encourage an agent to upload sensitive files, or install dependencies from an untrusted source. MCP servers and plugins may also have access to credentials, internal APIs, source code, customer records, or local development environments. One compromised repository, maintainer account, or dependency, and a harmless-looking productivity tool becomes an entry point for a broader incident.

Start review with provenance and scope: who maintains the project, how long it has existed, whether releases are signed or reviewed, whether dependencies are pinned. Then read the entire `SKILL.md`, the setup instructions, the installation scripts, and the configuration examples. Don't stop at the marketing description. While reading, look for:

- requested permissions
- network destinations
- shell commands
- credential handling
- filesystem access
- instructions that tell the agent to bypass safeguards or conceal actions from users

Automated screening makes a useful first pass. Agent Skills Hub indexes more than 186,000 GitHub repositories, grades skills against 11 red-flag categories, including credential harvesting, data exfiltration, and `curl | sh` installers, and refreshes every 8 hours. Such a service can help teams spot suspicious patterns at scale. A score should support human review, not replace it. Context matters. A clean result is no guarantee that a skill is safe.

Approvals should be lightweight, with a named owner for each decision. Low-risk skills need a repository review, a permission check, and a test in a sandbox. Anything that can reach production systems, secrets, customer data, or financial operations goes through security and needs explicit approval. Use least-privilege tokens, isolated runtimes, restricted network access, and separate credentials for testing. Log agent actions and monitor unusual outbound requests, file access, and command execution.

Have an exit plan, too. Know how to uninstall a skill, revoke its credentials, remove cached data, and identify the systems it may have touched. Reassess extensions when their owners, dependencies, permissions, or installation methods change. None of this takes long. A few minutes of scrutiny before installation can keep an agent's trusted access from turning into an avoidable security incident.

The goal is not to block experimentation. Agent extensibility should operate like any other software dependency: discoverable, reviewable, limited in scope, and observable in production.
