# Contributing

The README table is the catalog. Edit it directly.

## Adding a tool

1. Put a row in the section that matches the tool's main job, near similar tools. Fill in Tool,
   What it does, Replaces (Wiz) and Notes; leave Status, Last release, Last commit and Stars empty:
   `| [Name](https://github.com/owner/repo) | What it does | KSPM |  |  |  |  | Notes |`
2. **Link the GitHub repo** in the Tool cell when there is one (not the homepage). That link is what
   the status script follows.
3. Run `scripts/update-status.py` to fill the empty columns (or let Monday's workflow do it).
   Set Status by hand only for `deprecated` (maintainers point to a successor) or `managed`
   (an AWS service, no GitHub link).
4. Mark it:
   - **Bold + ⭐** only if we'd recommend it to anyone with an AWS/EKS stack in week one.
   - ~~Strike through~~ archived, deprecated or superseded tools, and name the replacement in Notes.
5. Put caveats in **Notes**: paid features, licence traps (AGPL), heavy resource use, EKS Auto Mode /
   Bottlerocket compatibility.
6. If the tool answers a common question, add it to [docs/decision-guide.md](docs/decision-guide.md).

## Keeping it current

The [update-status workflow](.github/workflows/update-status.yml) runs every Monday (and on demand
from the Actions tab). It refreshes Status, Last release, Last commit and Stars, rewrites links for
repos that moved, bumps the "last checked" date, and commits the result to `main`.

To run it locally (needs `gh auth login` or `GH_TOKEN`; standard library only):

```sh
scripts/update-status.py --dry-run   # show status changes, write nothing
scripts/update-status.py             # update README.md
```

What still needs a human: when a tool turns `archived` (the run prints a warning), strike it
through and name a replacement in Notes. A tool turning `stale` is worth a look but doesn't have
to go; some finished tools stay useful.

## Rules

- Free to use is the bar: open source, or an AWS service with a free or cheap tier. No
  commercial-only products.
- Link the upstream repo or official docs only.
- Keep it generic: nothing that describes a specific organization's infrastructure, accounts or
  known weaknesses. This repo is meant to be public.
