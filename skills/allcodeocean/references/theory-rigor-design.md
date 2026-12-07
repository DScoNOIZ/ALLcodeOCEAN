# Theory rigor design — claim ledger

## Verification provenance

Backup DB session `ses_e7b5ec94bffeITHLuHYyHzPvfv` seq 975; re-checked 2026-11-29 vs tree. **MATCH 32 | STALE 8 | NOT-FOUND 17** (57 verdicts). Design ledger, **NOT proof of the concept**. No global novelty claim: adjacent projects exist (deep-foundation, linksplatform, meta-language; `link-ecosystem.md`).

## Core pattern (meta-language issue-195 + platinum-dev-loop)

`assertion | scope | expected behavior | fixtures | assertions | execution evidence | status [PENDING / VERIFIED-MODEL / VERIFIED-CONSTRUCTION / REFUTED / GAP]`

Rows in schema order; `f`=fixtures, `t`=assertions, `x`=execution evidence, `st`=status. Source: meta-language `docs/vision.md:17-57` + `docs/issue-195-requirement-ledger.md:1-14` (80/461, eabb0f26). Refs: `skills/allcodeocean/references/`; experiments: `research/experiments/` unless prefixed.

`REFUTED` strengthens; `GAP` drives next card. Missing citation → `GAP (citation not found in current repo)`, never guessed. No "proven" labels on simulations; no invented amounts; no tone escalation.

## Per-B-item ledger (citations corrected)

**B1.** GA assembly on compositional landscape (10^101 vs 10^20; ~2e4 evals) | model L=20 M=10 p_c=0.8, not universal (B15) | 30/30 at N∈{50,100,200}; fit@G=200=1.0; first-hit 38.7/25.3/20.6 | f: `results/EXP2_target.csv` (gitignored), `assets/charts/ga.svg`, `results/EXP2_output.txt:2-11`, `EXP2_GA.py:12-13,29-34`, `research/report.md:36,39,83`, `evidence-e1-e10.md:8` | t: stdout fit/first-hit | x: cited; no PNG | st: VERIFIED-MODEL.

**B2.** MDL-GA shortens 2.5x; BBH correlation 0.325 at λ=0.7 | model L=20 M=10, by construction | MDL 150.9→60.9; E3 λ=0.7: 0.325±0.109 | f: `EXP10_mdl.py`, `EXP3_epistasis.py` | t: values reproduce | x: `research/report.md:19,26,99,280`; circularity `evidence-e1-e10.md:9,16`, `known-issues.md:59` | st: VERIFIED-CONSTRUCTION (not real-world evidence; B14).

**B3.** Report claims need model-level labels; never attach "proven" to simulations | E1-E10 report table, not site | labels in report; env note at claim point | f: `research/report.md:17-26` (E1 17, E10 26); site E1 `ru/uchenym.html:54`, E10 `:140` | t: attributed Russian report labels "[ДОКАЗАНО]" / "[ПРАВДОПОДОБНО]" / "[НЕВОЗМОЖНО]" / "[ОБЩЕИЗВЕСТНО]" at `research/report.md:17,19,25,26` | x: seed=42, Python 3.13.14/3.14.7, numpy 2.4.3 at `research/report.md:6`, numpy 2.5.2 at `research/report.md:354`; EN site labels `[DOUVERD]/[PROBABLE]/[IMPOSSIBLE]/[COMMON]` not found | st: GAP (citation not found in current repo) for site-label claim; quotes are attributed report text.

**B4.** Security entry requires economic stake, not PoW | RU canonical vs frozen EN | RU stake, EN PoW/PoS | f: `index.html:179` (root RU landing; no `ru/index.html`), `ru/limits.html:77`, `en/index.html:180`, `en/limits.html:80` | t: divergence check | x: EN PoW/PoS text at 180/80 | st: GAP (divergence unresolved); remedy = EN disclaimer citing RU canonical, not EN-sync.

**B5.** Executable tests verify behavior; adversary-authored tests are not trust | author-authored tests | capability-based isolation; auditor attestations independent of author | f: `analogues.md:13` (xz backdoor CVE-2024-3094), meta-language `docs/vision.md:91-104` (line 100: "accepted text alone do not establish equivalence") | t: trust boundary declared | x: cited | st: GAP (design remedy only).

**B6.** Diversity reduces monoculture risk | design | reputation = independent verifier count + economic stake + citation graph (not link-farm-proof) | f: `analogues.md:10` (npm studies) | t: verifier count, not downloads | x: cited | st: GAP (design proposal only). Log4Shell analogue deleted: no occurrence in `analogues.md`.

**B7.** Fragment search needs semantic index beyond DHT exact-key lookup | prototype registry | manifest: interface + semantic tags; registry by interface-hash; interface match then reputation | f: `analogues.md:12` (DHT Sybil/eclipse), `prototype/registry-prototype.py:16-17,72`, `prototype/fragment-register.txt:1-6` | t: hash-only lookup confirmed | x: cited code | st: VERIFIED-CONSTRUCTION (hash-only prototype); semantic-index analogue = GAP (citation not found in current repo).

**B8.** Natural-language → executable spec undefined | design | `.lino` spec fragments; CEGIS toy loop; explicit IR = graph + glue | f: meta-language `docs/translation-rules.md:13` (template syntax), `docs/vision.md:15` (gaps; others 501,1056,1852,2002), `EXP9_cegis.py`, `research/report.md:25`, `link-ecosystem.md:37` | t: spec format declared | x: cited | st: GAP (design only).

**B9.** Full decentralization impossible without a central point | top-layer model/council | honest limit, no overclaim | f: `concept.md:11`, `ru/glossary.html:67` (PBFT locally), `analogues.md:12` (DHT Sybil/eclipse) | t: limit cited per-claim | x: cited; PBFT in meta-language `docs/vision.md` not found repo-wide | st: GAP (honest limit; external citation not found in current repo).

**B10.** Gossip updates/revocation are attack surface | registry update path | pinned hash, staged rollout; update=new row; rollback=previous row; revocation=signed row | f: `prototype/fragment-register.txt:1-6` | t: row-based updates | x: hash register cited | st: GAP (design remedy only). SolarWinds analogue deleted: no occurrence in `analogues.md`.

**B11.** Reputation and stake are gameable | citation graph / stake exclusion | independent auditor attestations; public log; per-fragment declared stake, not token economy | f: meta-language `docs/vision.md:28,35` (source register), `:3242,3271` (SHA-256) | t: attestations independent of author | x: cited; link-farm/hobbyist-exclusion analogues not found in `analogues.md` | st: GAP (citation not found in current repo for analogue fixtures).

**B12.** Program ≠ code (payments, hosting, compliance, accounts) | site scenarios concept | manifest resource profile (downloads, compute, energy) at step 6; consent before install | f: `concept.md:12`, `en/scenarios.html` | t: resource profile declared | x: cited; `ru/scenarios.html` absent | st: GAP (design remedy only).

**B13.** Literature list is 47 items (40 external + 7 internal) | honest count, not quality | claim 47 or split categories transparently | f: `known-issues.md:70`, `ru/uchenym.html:163`, `analogues.md` (no "47" count) | t: count matches split | x: cited; `concept.md:13` blank | st: VERIFIED-CONSTRUCTION (documented count only).

**B14.** CC0 project text ≠ fragment license | prototype manifests | each fragment declares `license`; registry rejects missing explicit license string | f: `legal-and-provenance.md` | t: license field present | x: cited; GPL/AGPL/MIT/proprietary claim deleted (not in `analogues.md`) | st: GAP (remedy design only; enforcement unverified).

**B15.** Evolutionary assembly not benchmarked vs LLM | curated corpus, card #1 | metric: LLM-only vs agent-assembled | f: `analogues.md:11` (generic link only), `improvement-roadmap.md:12` (prototype vs baselines) | t: metric defined | x: cited; Copilot 85.2% / GP 77.8% / PushGP/GPT-4o figures not found in `analogues.md` | st: GAP (design only).

## Design deliverables (agent-facing EN; current repo state)

- Target atom: skills/allcodeocean/references/theory-rigor-design.md (this file).
- `link-ecosystem.md`: borrow map (meta-language at 37). `analogues.md`: 2026-10-29 addendum (deep-foundation, linksplatform, meta-language).
- `known-issues.md`: A1-A8, B16, D1-D7; 2026-11-29 entry present.
- `improvement-roadmap.md`: items 1-10 unannotated; checkboxes 16-21 all `[x]`; no frontmatter/OPEN split — GAP (citation not found in current repo). Frontmatter: `SKILL.md:1-6`.
- `SKILL.md:4-5`: `last-verified: 2026-11-29`, `policy-version: 2`.
- Site: `sitemap.xml:4-57` (14 URLs, lastmod 5-57), `index.html:263`, `.gitignore:1-4` (`results/`, `__pycache__`).
- Experiments: `_ga_core.py` (imported by `EXP2_GA.py:48`), EXP7 (`EXP7_crdt.py:30`, `N_REPLICAS = 3`), EXP8 (`EXP8_amdahl.py`, clean), `research/experiments/prototype/` (no root `prototype/`): 4 `.lino`, 4 `.sha256`, `fragment-register.txt`, `registry-prototype.py`; **four** fragments: demo-hello-world, cegis-max-xy, reminder-mom, rocket-mini-game (three at `6f112e1`).
- Branch: `polish/borrow-research-2026-10-29`, local-only (remote: `master`, `sync/en-to-ru`), commit count and worktree state must be re-checked live before relying on this line (last verified: 8 commits ahead of `main`, clean at that check). No secrets; no push.
- Language: agent-facing atoms EN; historical work-log entries may contain attributed Russian quotes (`work-log.md:15` heading `## Open items`).

## Honest limits (not hidden)

No claim of: universal builder; absolute minimality (K uncomputable); guaranteed convergence (NFL); Sybil immunity; legal invulnerability; energy-cost proof; scalability. Keep in `ru/limits.html`, cited per-claim. Prototype = four demo fragments, not the planetary ocean. No global novelty claim: adjacent projects exist. `VERIFIED-MODEL` ≠ empirical proof.

## Next step (user's authority only)

Optional local review: `git merge --no-ff polish/borrow-research-2026-10-29` on `main`. No push; re-check branch state first.
