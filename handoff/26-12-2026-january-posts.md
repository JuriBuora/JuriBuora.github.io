# January 3-4 source-backed posts

## Scope and queue

Owner requested distinct recent work in the approved narrative style, one post per day after the existing queue. The queue ended at Day 326, January 2. Added only Day 327, January 3, and Day 328, January 4. No labs: these stories do not require a separate exercise. All 328 Blog dates pass the repository date guard.

## Sources and claim limits

- Day 327, An Undo Button for Something I Hadn't Done: maintenance-report undo ownership, source commit `4e796c25aff57879a55c651a7c1c33f0a8c27a7f`, `scripts/hermes-evening-reconcile.sh` and `tests/test_evening_reconcile.sh`. A report offered an unrelated revert; no evidence it was executed. Fake-agent/disposable-repository suite: 42 checks passed, 0 failed. Later unattended nightly execution remains unverified and is explicitly not claimed in the article.
- Day 328, Teaching a Stop Button Which Program Was Mine: ComfyUI process selection, source commit `41197e6f45aee770085923bfe34db4511d40d848`, `scripts/comfyui-stop.sh` and `tests/test_comfyui_stop.sh`. Controlled target, same-arguments/wrong-folder lookalike, and unrelated stale-PID process: OK. Tests stop only disposable stand-ins. No full application shutdown under load or adversarial identity guarantee is claimed; inspection/signalling race remains explicit.
- Executed both existing source tests from an isolated export of source HEAD `a9b87bac`; did not stop production services or invoke paid/model APIs.
- Full Blog/Lab topic search and comparison with queue found no existing post on either concrete mechanism. Day 210 concerns document-selection rotation; Day 293 concerns abandoned backup locks; Day 326 concerns dry-run state writes. Those stories are not retold.

## Style, privacy and mirrors

Applied `handoff/BLOG_REWRITE_STYLE.md`: first-person plain English, explain projects and terms, story-specific headings, required short summaries, factual limits. No internal comments or appended editorial timestamps in the posts. Privacy scan positive controls caught comments/private paths; both articles clean. Removed an unsupported personal-habit formulation before committing.

Exact named Obsidian Vault resolved through current configuration and two January mirror witnesses. Created only the two new files in its existing January folder; byte-verified both. All 328 Blog and 49 Lab sources have at least one byte-identical vault copy (377 total). Existing divergent duplicates preserved.

## Validation and delivery

- Content commit: `5ac7e7d013c30244125654829f2e84a230507c0d`, pushed to canonical `my-blog`; remote ref and both remote file bytes verified.
- Strict Jekyll normal and `--future` builds passed. Normal output excludes both new routes; future output includes both. Final wording also rebuilt with `--future`.
- Canonical Pages run: https://github.com/JuriBuora/JuriBuora.github.io/actions/runs/52007710396 — succeeded.
- Public checks: both future canonical HTML URLs and companion JSON URLs return 404; current Day 319 returns 200. Live companion manifest has 319 Blog posts, latest Day 319, no 327/328.
- Read-only release check: all 15 recently due posts live on both sites. Always-on Ubuntu timer active, next half-hour scheduled, last service result success/status 0. Scheduler unchanged. Future release itself cannot be observed before the dates arrive.
- Companion normal deployment https://github.com/JuriBuora/juribuora-cyber-site/actions/runs/52007743658 — build and deploy succeeded at companion HEAD `08b823b8bd415109aac48ea337256938b6051400`.
- Detached companion preview: `SYNC_TODAY=2027-01-04 npm run build` fetched upstream by commit and generated all 328 Blog posts, 49 Labs, 16 portfolio pieces and 10 reports. Both built JSON bodies exactly match the final canonical Markdown bodies and dates. No fallback to a stale snapshot. `npm test`: 21 test files, 83 tests passed.
- Actual release helper boundary checks: January 2 includes neither new post; January 3 includes only 327; January 4 includes 327 and 328. Normal public deployment rechecked afterwards: all four future HTML/JSON URLs 404, manifest still 319 Blog posts.
- Detached preview worktree removed; main companion source and generated snapshots untouched. Nonblocking dependency/build warnings were observed; no dependency changes were made.

## Boundaries and continuation

No Desktop artifacts; no private documents, private messages, credentials, or unrelated changes read or committed. Existing observation-log dirt preserved; only an acknowledgement checkpoint appended and left outside this task's commits. Other writers may update the companion main branch; no companion source edits are required.

Next operational step: existing half-hour server scheduler releases each post when its date arrives (Europe/Rome). No manual action required now. Future-date release itself remains a future event; current source, date filter, builds, live holdback and scheduler health were checked. Do not rewrite or redate existing posts or re-run passing source fixtures without a new reason.

26-12-2026 22:01
