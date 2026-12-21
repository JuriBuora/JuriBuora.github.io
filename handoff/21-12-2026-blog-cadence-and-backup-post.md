# Blog cadence correction and Day 290 publication

Target: publish distinct recent work and correct multiple Blog posts sharing an
editorial day, preserving series order and existing links.

COMPLETE. Canonical content commit 81ecac8 pushed to my-blog. Day 290 reviews
Linux-to-Mac backup restore filesystem semantics and growth-aware verification
coverage. Sources: ai-agent-laptop commits
64d1c183840e613d859bb969a290c5e146062230 and
16f1cea7e604bbd66de992cb9c493ca1506e4761; scripts/hermes_mac_backup.py,
tests/test_hermes_mac_backup.py and docs/HERMES_BACKUPS.md.
These are defensive restore/integrity checks, with no private backup data read.
No live disk-image restore, private contact test, paid model call or source-repo
mutation was performed. No separate Lab was warranted.

Deduplication: Day 214 covered generic encrypted off-host restore work; no earlier
post covered case-distinct filenames on a Mac restore destination or the rotating
content-verification budget. One integrated new article covers these related fixes.

Audit covered all 289 existing Blog posts: only November 20 had duplicate dates,
Days 284-286. Editorial dates corrected: 284 November18, 285 November19, 286
unchanged November20. Day289 moved from December21 to December19 to leave the
new Day290 on December21, two days apart. These are editorial archive corrections,
not assertions that the recorded source work or tests ran on those dates. Article
bodies were preserved, apart from the new Day290. Historical gaps remain when no
distinct evidenced work exists; do not invent entries to manufacture continuity.

Three static Jekyll redirects preserve the former dated links (284/285 Nov20 and
289 Dec21). Companion /blog/N routes remain stable. AGENTS.md records at most one
Blog post per editorial day, chronological Day order and a 1-2 day target when
material supports it. scripts/check-blog-dates.py enforces unique matching dates
and Day order, including existing timestamp syntax, locally and in Pages CI.

Validation:
- Five selected unittest cases passed: DeepSliceTests (four), and mocked failed
  detach cleanup. No real volume mounted. Existing mounted restore tests reviewed
  only; article says so explicitly.
- Date guard passed all290; synthetic fixtures accepted legacy timestamps and
  refused duplicate dates and reversed Day order.
- Normal Jekyll build passed. Local four changed article routes and three old
  redirects exist. No editorial/source/timestamp comment in public new Markdown.
- Exact old mirror bytes checked before three authorized vault corrections;
  Day290 created atomically in established December z DAILY folder. All339
  canonical Blog/Lab files have an exact mirror in named Obsidian Vault. Historical
  divergent duplicate Lab notes preserved.
- Canonical workflow50819352157 success, including date guard.
- Companion workflow50819381106 success, including build and tests.
- Live four changed articles HTTP200 on both sites; companion JSON bodies match
  canonical Markdown exactly, corrected dates/source paths match. Three old dated
  URLs HTTP200 and point to corrected URLs. Public manifest290 posts, unique dates.

Public post: https://juribuora.com/blog/290
Canonical: https://juribuora.github.io/blog/2026/12/21/day-290.html
Runs:
https://github.com/JuriBuora/JuriBuora.github.io/actions/runs/50819352157
https://github.com/JuriBuora/juribuora-cyber-site/actions/runs/50819381106

Foresight cadence card completed with source-scope, collision, redirect, mirror
and live deployment proofs. Observation checkpoint appended under file lock;
inherited dirty skill-observations/log.md excluded from commits. Companion repo
unchanged. Existing obsolete local codex/fix-blog-publishing branch preserved.
No task work remains; future articles must be grounded in fresh distinct work.
No memory registry updated. Final handoff-only commit skips CI because it changes
no deployed article or build configuration. This handoff is mirrored on Desktop.

21-12-2026 16:47
