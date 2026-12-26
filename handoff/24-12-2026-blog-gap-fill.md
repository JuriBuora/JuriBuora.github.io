# Blog gap 26 November to 24 December filled

Request (Juri, 24-12-2026): publish as many job-relevant posts as possible from work since the last post, no repeats, and use the dates to fill the November-December gap.

Done
- 27 new posts: Days 289-311 (26-11 to 18-12, one per day), 313 (20-12), 315-317 (22 to 24-12). Post dates are never earlier than the work described.
- Old Day 289 (19-12) is now Day 312 and old Day 290 (21-12) is Day 314, same dates and text. The date guard needs days to rise with dates. Three redirects cover the old Jekyll addresses. On juribuora.com, /blog/289 and /blog/290 now show different articles.
- Commit a311fdb on my-blog; companion snapshot 873c002 on main. Obsidian mirror: all 45 November-December posts byte-identical when checked; the two renamed notes matched the repo before the rename.

Sources: commits and handoffs of ai-agent-laptop, juri-model, home-nvr, blackout-siren, webcheckup and the private Hermes fork. "Re-ran while writing this up" in a post means a run on 24-12 from a clean export of HEAD with a temporary home. Other counts come from the original commit or handoff.

Checks: date guard OK (317 posts); jekyll build --strict_front_matter OK (needs LANG=en_US.UTF-8 in this shell); private name/host/path scan 0 hits with a working positive control; companion build and 82 tests pass; all 29 Jekyll URLs return 200 with the right day; three redirects point to the new addresses.

juribuora.com: all 29 post files are byte-identical to the build, all 29 /blog pages return 200, Day 298 checked by eye.

Not used yet (24-12 work, no free past date): alert path that was dead and nobody knew, SSH key limited to one command, AI traffic rerouted by a launcher, drift check over all deployed files, canned auto-reply detection, video-check timeout label.

Do not redo: topic selection, renumbering. No new lab was written; Lab 49 is still the last one.

24-12-2026 14:48

## Six scheduled posts (Juri asked for them)

Days 318-323, dated 25 to 30 December 2026, commit 643328d. Topics: dead alert path, SSH key limited to one command, AI traffic rerouted by an app, drift check of all deployed files, automatic email replies, video check timeout label. The "not used yet" topics above are therefore used.

- Release: `juribuora-site-release.timer` on ubuntu-server, every 30 minutes, starts a build when a due post is missing. GitHub schedules are the backup. The Mac LaunchAgent is not installed; the companion README was corrected on 24-12.
- Checked: hidden today (404), all six appear in a future-dated Jekyll build, companion sync shows 318 posts for 25-12 and 323 for 30-12, Obsidian copies identical.
- Not yet observed: the first real release, 25-12.
- Next free number is Day 324, next free date 31-12-2026.

24-12-2026 15:20

## All 323 posts rewritten for general readers

Juri approved the style on 24-12-2026 after three before/after samples. Every post, Day 1 to Day 323, was rewritten one by one from its old text. Dates, addresses, file names and tags are unchanged. Titles changed; every post now has a `summary`.

- Style rules: `handoff/BLOG_REWRITE_STYLE.md`. Tool: `scripts/apply-post-rewrite.py` (also writes the Obsidian copy). Ledger: `handoff/blog-rewrite-ledger.json`, 323 of 323.
- The old texts are in Git history, before the first `docs: rewrite` commit. Last rewrite commit: 956777e.
- Checked: date guard OK; 323 Obsidian copies byte-identical; no duplicate titles or summaries; strict future-dated Jekyll build OK.
- juribuora.com deploy failed once: `src/test/bootstrap.test.tsx` was tied to the old wording of Day 243. The test now compares the page with its own shell. 82 tests pass. The release of Days 318-323 was rehearsed with `SYNC_TODAY=2026-12-30`: build and tests pass.
- An edit to an old post does not start a juribuora.com build. The server timer only looks for missing new posts. Run the deploy workflow by hand or wait for the early-morning run.
- Older copies of four notes (Days 4, 6, 16, 31) are in the Obsidian `.trash` folder. Left alone.
- The rewrites were checked against the old posts, not against the original evidence again. Everyday comparisons in the openings are illustrations.
- Labs (`Labs/_posts`) were not part of this request and keep the old style.

24-12-2026 20:30

## Days 324-326 scheduled (26-12-2026)

Dated 31-12, 01-01, 02-01. Topics: Hermes v1.1.1 upgrade, Baileys 7.3.0 test device (27 drops vs 2, counted from the live log over the same bytes), dry run that wrote state. Sources: ai-agent-laptop handoffs of 25-12 and commit 15e8c587.

- Dropped topic: "memory review ran once a month". The live agent.log shows seven background reviews from 7 to 23 December, so the claim in the 24-12 handoff does not hold.
- Next free number is Day 327, next free date 03-01-2027.

26-12-2026 12:20
