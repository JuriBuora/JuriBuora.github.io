# Blog rewrite: approved style (Juri, 24-12-2026)

Approved samples: Days 12, 240, 277. Progress: `handoff/blog-rewrite-ledger.json`. Apply drafts with `scripts/apply-post-rewrite.py`.

- A stranger who opens any post at random must understand what we were doing, why, how, and learn something.
- First person, descriptive, witty, pleasant to read like a book. Simple English. Explain each term the first time.
- No fixed emoji sections. Headings tell the story. Vary the openings: not always a comparison.
- Say in a sentence what any project is (Hermes is my personal AI assistant, and so on). Use real numbers and commands.
- Never invent facts, results, feelings or events. Use the old post, commits and handoffs. Say what was not tested.
- Titles say what was done. Keep date, tags, file name and web address. Add a `summary` (the site shows it in lists).
- Keep it as long as the story deserves, about 450 to 1,050 words. Do not pad thin days.
- No names of private people, private addresses, or unpublished project names.
- Per batch: read the old post fully, draft, apply, date guard, strict build, push, check live.

24-12-2026 16:10

## Labs, case studies, reports and site pages (added 24-12-2026)

The same style covers the whole site: labs, case studies, reports, and the page texts in `juribuora-cyber-site/src/data` (Italian and English change together).

- Labs are things to follow along: what you need, the commands, the real output, what it does not cover. Test the code with `scripts/run-lab-code.py <file>` (needs Docker).
- No straight double quotes in a `summary`. Read the full output of the apply script: a refused file is only one line.
- Local Jekyll build: set `LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8`, otherwise the theme fails with "Invalid US-ASCII character".

24-12-2026 22:46
