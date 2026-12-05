# Repo map: github.com/DScoNOIZ/ALLcodeOCEAN (public, default branch `main`)

Live site: https://dsconoiz.github.io/ALLcodeOCEAN/ (static HTML5, no build, no JS deps; primary language Russian, EN mirror).

Verified against the working tree on 2026-12-05 (branch `fix/exp6-synchronous-gossip`). Every row below exists on disk unless marked otherwise.

| Path | What |
|---|---|
| `index.html` | RU hub (levels, essence, problem, architecture, evidence, security, lagoons, scenarios, philosophy+legal, origin of materials) |
| `ru/vsem.html`, `ru/specialistam.html`, `ru/uchenym.html`, `ru/filosofiya.html`, `ru/limits.html`, `ru/glossary.html` | RU pages (everyone / specialists / scientists / philosophy / honest limits / glossary) |
| `en/index.html`, `en/for-everyone.html`, `en/specialists.html`, `en/scientists.html`, `en/philosophy.html`, `en/limits.html`, `en/glossary.html` | EN mirror (7 pages; 14 HTML pages total = 7 RU + 7 EN) |
| `research/report.md` | Full R2 report: E1-E10 tables, repro environment (Python 3.13.14 original run 2026-10-26; independent repro 3.14.7/numpy 2.5.2 on 2026-10-26) |
| `research/experiments/EXP1..EXP10_*.py`, `_ga_core.py` | Reproducible scripts (EXP6/EXP8 matplotlib optional; shared GA core in `_ga_core.py`) |
| `research/experiments/prototype/` | Fragment prototype: `demo-hello-world`, `cegis-max-xy`, `reminder-mom`, `rocket-mini-game` (each `.lino` + `.sha256`), `fragment-register.txt`, `registry-prototype.py` |
| `research/experiments/results/` | Runtime output, reproducible with seed=42; gitignored, not part of the concept |
| `assets/style.css`, `assets/charts/*.svg`, `favicon.svg`, `robots.txt`, `sitemap.xml` | Presentation and SEO surface |
| `AGENT-REPORTS/` | Shared agent report board: `README.md` (privacy/format rules), `REPORT.md` (chronological ledger) |
| `skills/allcodeocean/` | This agent skill (cloud copy); `AGENTS.md` at the root points to it |
| `skills/prompt-compressor/` | Token-compression skill (L1–L4) for agent-facing text |
| `AGENTS.md`, `README.md`, `.gitignore` | Project rules, human-facing readme, ignore list (`results/`, `__pycache__/`, `*.pyc`, `.beads/`, `.beads.gate.lock`) |
| `.beads/`, `.beads.gate.lock` | Ignored-local bead-tracker leftovers (gitignored, not tracked; may be absent in a fresh worktree) |

## Historical (git history only, not in the working tree)

- `OTCHETY/` — the earlier agent board (`README.md`, `REPORT.md`, `FACTCHECK-LEDGER.md`, fact-check waves, audits). Replaced by `AGENT-REPORTS/`; old files are preserved in git history only.
- `drafts/sci-fi-ancestors.ru.md` — draft on science-fiction ancestors of the idea; git history only.

Pipeline origin: the repo was produced by an agent board (BOOTSTRAP, FC-A..D, F1-F3, SEO, WIKI, CONSOL, STYLE, GATES, DOMAIN-PASS, ANONYMITY, CONTINUOUS) under operator directives. See conventions.md.
