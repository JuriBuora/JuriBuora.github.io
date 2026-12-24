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
