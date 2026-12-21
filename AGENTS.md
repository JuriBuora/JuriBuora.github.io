# Cybersecurity Blog Mirror Policy

`Blog/_posts/` and `Labs/_posts/` are canonical. Every new or revised
canonical Markdown file must be mirrored into the vault named exactly
`Obsidian Vault`, resolved each run from
`/Users/juribuora/ai-agent-laptop/config/obsidian-vaults.json`.

- Reconcile before reporting content work complete; include untracked local
  drafts in the source inventory.
- Keep Obsidian copies byte-identical to their canonical source files.
- Reuse the established monthly `z DAILY` Blog archive and the per-lab
  `LABS/.../notes/` structure.
- Create missing mirrors atomically. Never overwrite, move, or delete an
  existing Obsidian note: report a byte-different file as a conflict.
- Do not substitute `Juri Personale`, `RAG`, or `AI Agent Inbox` for the main
  vault.
- Juri authorizes immediate publication of all new blog posts and labs (20 November
  2026). After validation and mirroring, commit, push, deploy and verify both
  sites without asking again. Date newly published posts for immediate release;
  do not leave them scheduled unless Juri asks.
- Never put internal drafting/source notes, editorial queue notes, or appended
  timestamp comments in public post Markdown. Keep provenance in handoffs.
- When Juri explicitly requests an editorial correction, apply it to the exact
  corresponding Obsidian mirrors after checking their old bytes match the
  canonical source. Preserve and report independently modified notes.

- Publish at most one Blog post per editorial date, preserving Day order. Aim
  for one new article every one or two days when distinct, evidenced work exists.
  Run `python3 scripts/check-blog-dates.py` before publishing. Retain redirects
  when an authorized date correction changes an existing public URL.

15-09-2026 06:49

20-11-2026 22:15

21-12-2026 15:12
