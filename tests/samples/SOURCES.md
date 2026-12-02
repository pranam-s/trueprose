# SOURCES.md — human-written calibration corpus

All samples were fetched live on **2026-12-02** to calibrate the
`trueprose` shape/lexicon meter. The sample texts are third-party and
personal work, so this folder ships their provenance (fetch them yourself
from the URLs) and the measured statistics, not the texts. Numbers below
are post-header-strip word counts (the meter's own count, excluding the
provenance comment).

| file | genre | source URL | author | words | fetched |
|---|---|---|---|---|---|
| readme-disque.md | README | https://github.com/antirez/disque/blob/master/README.md | Salvatore Sanfilippo (antirez) | 1876 | 2026-12-02 |
| readme-redis.md | README | https://github.com/redis/redis/blob/6.2.6/README.md | Salvatore Sanfilippo (antirez) + contributors | 1436 | 2026-12-02 |
| readme-ripgrep.md | README | https://github.com/BurntSushi/ripgrep/blob/master/README.md | Andrew Gallant (BurntSushi) | 1061 | 2026-12-02 |
| changelog-ripgrep.md | changelog | https://github.com/BurntSushi/ripgrep/blob/master/CHANGELOG.md | Andrew Gallant (BurntSushi) | 1074 | 2026-12-02 |
| changelog-sqlite.md | changelog | https://www.sqlite.org/releaselog/3_51_0.html | SQLite developers (D. R. Hipp et al.) | 496 | 2026-12-02 |
| changelog-mastodon.md | changelog | https://github.com/mastodon/mastodon/blob/main/CHANGELOG.md (5.0.0 section) | Gargron, ClearlyClaire, Mastodon contributors | 1268 | 2026-12-02 |
| blog-jvns.md | blog | https://jvns.ca/blog/2026/07/17/learning-about-running-sqlite/ | Julia Evans | 868 | 2026-12-02 |
| blog-drewdevault.md | blog | https://drewdevault.com/blog/Introducing-sneakernet/ (2026-11-23) | Drew DeVault | 843 | 2026-12-02 |
| blog-danluu.md | blog | https://danluu.com/bug-blind/ | Dan Luu | 2837 | 2026-12-02 |
| docs-sqlite.md | docs | https://www.sqlite.org/howtocorrupt.html | D. Richard Hipp / SQLite team | 2525 | 2026-12-02 |
| docs-postgres.md | docs | https://www.postgresql.org/docs/current/routine-vacuuming.html (24.1–24.1.4) | PostgreSQL Global Development Group | 1736 | 2026-12-02 |
| short-hn-tptacek.md | HN comment | https://news.ycombinator.com/item?id=50718134 | tptacek (Thomas Ptacek) | 231 | 2026-12-02 |
| short-hn-tptacek-sctp.md | HN comment | https://news.ycombinator.com/item?id=50694438 | tptacek (Thomas Ptacek) | 122 | 2026-12-02 |
| short-ml-alfke.md | mailing list | https://www.mail-archive.com/sqlite-users@mailinglists.sqlite.org/msg119547.html | Jens Alfke | 216 | 2026-12-02 |

Notes on selection / authenticity:
- All authors are long-established individual humans with decades of public
  writing history; none of these texts are AI-assisted corporate boilerplate.
- Redis README pinned to tag 6.2.6 deliberately: the current redis/redis
  README (post-2024, Redis Ltd.) is heavily rewritten corporate/AI-adjacent
  prose and was rejected as a sample.
- Svelte CHANGELOG was rejected: it is machine-assembled from changesets PR
  bullets, not hand-written prose.
- rachelbythebay.com RSS and lore.kernel.org (Anubis anti-bot wall) were
  unreachable during collection; blog target met via jvns/danluu/drewdevault.
- HN comment bodies came from the hn.algolia.com API v1 (`comment_text`,
  HTML entities decoded); mailing-list post from mail-archive.com plain HTML.
- Prose-only crops: site nav, install command dumps, and (for danluu) the
  appendices/footnotes were dropped. Link URLs were flattened to citation
  text in changelog-ripgrep and readme-ripgrep; wording untouched otherwise.
- Meter shape/punctuation numbers in meter-results.md are computed on
  provenance-stripped copies (header comment adds ~20 words, 1 semicolon,
  and 2 spurious `--` from the `<!--`/`-->` delimiters).
