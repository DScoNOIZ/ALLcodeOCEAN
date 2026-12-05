# Known issues (findings from the 2026-10-26 review). Status key: PREPARED = fix written and validated on a separate branch, awaiting maintainer approval (not yet in the repo); OPEN-DECISION = author's call; OPEN = needs work; FIXED = merged into main (with commit/PR ref). Statuses refreshed against working tree on 2026-11-29.

## Issue status index (derived from the rows below; checked 2026-11-29)

| ID | Status | Owner | Next action |
|---|---|---|---|
| A1 | FIXED | agent | none (PR #2 merged) |
| A2 | FIXED | agent | none (PR #2 merged) |
| A3 | FIXED | agent | none (PR #2 merged) |
| A4 | FIXED | agent | none (PR #2 merged) |
| A5 | FIXED | agent | none (PR #2 merged) |
| A6 | FIXED | agent | residual EN calque "Torrent-for-code" in the D7-kept sentence (`en/for-everyone.html:67`); wording is the author's call |
| A7 | FIXED | agent | none (PR #2 merged) |
| A8 | FIXED | agent | none (RU duplicates removed on branch) |
| A9 | FIXED | agent | none (verified 2026-11-29: RU and EN glossaries each have 44 `<dt>` terms) |
| A10 | PARTLY FIXED | agent | none in working tree; residual references only in git history (author decision: no rewrite) |
| B1 | OPEN-DECISION | author | reframe E2 headline against real 10^20 space |
| B2 | OPEN-DECISION | author | reframe E3/E10 built-in results |
| B3 | OPEN-DECISION | author | relabel "proven" claims to their actual scope |
| B4 | OPEN-DECISION | author | resolve PoW-vs-stake contradiction |
| B5 | OPEN-DECISION | author | reconcile test reputation with Rice's theorem and author-authored tests |
| B6 | OPEN-DECISION | author | address monoculture claim vs selection effects |
| B7 | OPEN-DECISION | author | add semantic index; stop equating 5.4 hops with latency |
| B8 | OPEN-DECISION | author | define spec layer, composition, common IR and glue |
| B9 | OPEN-DECISION | author | address top-model/PBFT/lagoon centralization |
| B10 | OPEN-DECISION | author | treat gossip updates/revocations as attack channel |
| B11 | OPEN-DECISION | author | address reputation gaming and stake oracle |
| B12 | OPEN-DECISION | author | distinguish program from code; substantiate scenario times |
| B13 | OPEN-DECISION | author | disclose AI/agent tooling (the "100+" count is gone: `ru/uchenym.html` says 47) |
| B14 | OPEN-DECISION | author | address fragment license compatibility |
| B15 | OPEN-DECISION | author | argue assembly vs on-the-fly LLM generation |
| B16 | FIXED (branch) | agent | none (branch fix: synchronous PULL, republished 14.10±0.54 + gossip.svg) |
| D1 | FIXED (branch) | agent | none (branch fix) |
| D2 | FIXED (branch) | agent | none (branch fix) |
| D3 | FIXED (branch) | agent | none (branch fix) |
| D4 | FIXED (branch) | agent | none (branch fix) |
| D5 | FIXED (branch) | agent | none (branch fix) |
| D6 | FIXED (branch) | agent | none (branch fix) |
| D7 | RESOLVED | operator | none (resolved 2026-11-29: kept once per language on for-everyone pages, removed from scientists/philosophy) |

## A. Unambiguous defects
| ID | Issue | Status |
|---|---|---|
| A1 | `ru/glossary.html`: `<dt>…</td>` (Amdahl) and `<td>` used instead of `<dd>` (Compromise) | FIXED (merged 2026-10-28, PR #2 `f1f5f89`; verified absent in working tree) |
| A2 | `ru/limits.html` lines ~83-86: `<li>…</td>` | FIXED (merged 2026-10-28, PR #2) |
| A3 | RU glossary typos: "клиентовwelcome", "Риissanена", "Пропускная способность / Пропускная способность (Throughput)" | FIXED (merged 2026-10-28, PR #2) |
| A4 | Duplicate RU glossary entry "Колмогоровская сложность K(x)" (kept the version with citations) | FIXED (merged 2026-10-28, PR #2) |
| A5 | Leaked internal line on scientist pages: "Справочно (факт-чек публикации): пакетов 50,5% / зависимостей 50,6%; ASCII-диапазоны токенов — 25,000-50,000 / 96-97% / 60-80% / 200-500 / ~80%." Added in commit 7575021 ("add missing numbers"); no other page or ledger entry references these numbers. Removed in RU and EN | FIXED (merged 2026-10-28, PR #2) |
| A6 | Calque "Торрент-фо-код" → "Торрент для кода" (RU), "Torrent-for-code" → "A torrent for code" (EN) | FIXED (merged 2026-10-28, PR #2). Follow-up repetition resolved 2026-11-29 by operator decision (D7): one instance per language kept on the for-everyone pages; removed from the scientists/philosophy pages. Residual 2026-12-05: the kept EN sentence still reads "Torrent-for-code" (calque; RU reads "Торрент для кода") — wording left to the author |
| A7 | Nonsense word "нашихвов" in the harmony slogan → "швов" (guess; EN mirror says "stitches") | FIXED (merged 2026-10-28, PR #2; guess flagged) |
| A8 | Same sentence repeated twice on one page (philosophy RU/EN) | FIXED: EN cleaned by PR #2; RU trailing duplicates removed 2026-11-29 (`ru/filosofiya.html:96`, `ru/uchenym.html:158`); first occurrence kept at `ru/filosofiya.html:45` |
| A9 | RU/EN glossary parity (previously 44 vs 49) | FIXED: verified 2026-11-29 that `ru/glossary.html` and `en/glossary.html` each contain 44 `<dt>` terms (no parity gap in the current tree) |
| A10 | Private file-system path in one ledger line of `OTCHETY/REPORT.md` (historical board, git history only): removed from the working tree on 2026-10-26. Git history still contains the old text (harmless local directory/user name; rewriting history is not recommended). `OTCHETY/` is absent from the current working tree; grep (2026-12-05) finds no organization-name or private-wiki-path references in the HTML pages — the remaining two-date-chain wording (glossaries, publication-date sentences) is date-only | PARTLY FIXED; residual only in git history → OPEN-DECISION (author) |

## B. Content/logic problems (not changed; author's decision)
| ID | Issue |
|---|---|
| B1 | E2 headline compares 2·10^4 evals to 10^101 although the experiment space is 10^20 and fitness is separable (see evidence file) |
| B2 | E10 and E3 results are built into the model; used on the home page as evidence |
| B3 | "Proven" labels attach to theorems/model simulations, not to the system |
| B4 | Glossary says "no energy-hungry PoW / trust without blockchain" while limits.html proposes "PoW/PoS at entry", stakes, slashing, queue-of-rights ("law in code") |
| B5 | Reputation by executable tests contradicts the site's own Rice's-theorem point; tests are authored by the fragment's author (adversary); xz backdoor hid in test files and used years of social engineering |
| B6 | "No monoculture" vs selection/preferential attachment; popular fragments win everywhere (Log4Shell pattern). Micro-granularity increases author count and trust decisions (left-pad was a micro-package; its cause was npm unpublish policy) |
| B7 | DHT gives exact-key lookup; "find fragments by class/meaning" needs a semantic index; 5.4 hops is not latency |
| B8 | Spec problem: natural-language goal → executable spec is hand-waved ("top layer model"); composition ∘ and a common IR/type system undefined; glue code ignored (assembly is a graph, not a subset) |
| B9 | Centralization remains: top-layer model operator, PBFT coordinator council (PBFT needs known membership, O(n²) messages), lagoons recreate an archipelago |
| B10 | Gossip-pushed updates/revocations are themselves an attack channel (SolarWinds-style auto-update, false revocations) |
| B11 | Citation-graph reputation is gameable (link farms); stake excludes hobbyists and needs an oracle for "maliciousness" |
| B12 | Program ≠ code: payments, notifications, hosting, accounts, compliance are not fragments; scenario times ("minutes") unsubstantiated |
| B13 | The "100+ works" count is no longer on the page: `ru/uchenym.html` (verified 2026-12-05) says 47 positions (1-40 external theory/mechanism sources, 41-47 internal working materials). Remaining: sources include Wikipedia/GeeksforGeeks/blogs; no software-ecosystem analogues cited (see analogues.md); "Origin of materials" section does not say whether AI/agent tools were used (the repo contains an agent report board and role labels such as "Исполнитель: data_analyst") |
| B14 | License compatibility of auto-assembled fragments (GPL/AGPL/MIT/proprietary) unaddressed; CC0 on the concept text does not license fragments |
| B15 | Evolutionary core vs LLM synthesis: on benchmark studies Copilot beat GP (reported 85.2% vs 77.8% solved), and a 2025 PushGP vs GPT-4o comparison found no clear winner; the site does not argue why assembly beats on-the-fly generation |
| B16 | `EXP6_gossip.py:51` push-pull generation mixing: `informed_new \|= informed_new[peers]` pulled from the same-round post-push state, so reported rounds (11.37±0.48 at n=10^5) were optimistic vs Karp's synchronous model. FIXED on branch `fix/exp6-synchronous-gossip`: `informed_new \|= informed[peers]`; republished numbers 14.10±0.54 at n=10^5 (mean/log3 n 1.35, not 1.08), chart `assets/charts/gossip.svg` updated | FIXED (branch) |

B16 — Status: FIXED (branch `fix/exp6-synchronous-gossip`) | Owner: agent | Next action: none on branch (orchestrator opens PR); republished 11.37±0.48 → 14.10±0.54 at n=10^5 (~19% optimism removed), mean/log3 n 1.08 → 1.35, `assets/charts/gossip.svg` updated

## C. Intentionally left as is
- The "harmony" slogan ("Гармония: атомы, не кирпичи…") on index/uchenym/etc.: inserted deliberately in commit e7f8678 ("per operator articulation (constraints preserved)"). A first review pass wanted to remove it everywhere; after tracing history it was kept. Only the exact in-page duplicate was removed. Tone mismatch in disclaimer/science paragraphs is a suggestion, not a defect.

## D. New findings (2026-10-29 review, agents GLM + critics)
- D1. `index.html:263` broken markup `не утекает.<  <strong>Госсектор` (stray `<`) — FIXED on branch `polish/borrow-research-2026-10-29`.
- D2. sitemap.xml had 10/14 URLs (missing ru/limits.html, ru/glossary.html, en/limits.html, en/glossary.html) and all lastmod frozen at 2026-10-26 — FIXED on the same branch: 14 URLs, per-file lastmod taken from real git commit dates (no fabricated dates).
- D3. Missing .gitignore; experiment `results/` was untracked-but-not-ignored — FIXED on the same branch (results/, __pycache__/).
- D4. GA core copy-pasted across EXP2/3/4/10 — FIXED on the same branch: shared `research/experiments/_ga_core.py` (EXP2/3/10 migrated; EXP4 left in place — its elitism uses true fitness). Output identity verified: all EXP1-EXP10 stdout re-runs bit-identical vs pre-refactor baseline (EXP9 differs only in wall-clock line).
- D5. EXP7 honesty mix: dead constant N_REPLICAS=2 vs live local N_REPS=3 vs docstring "2 реплики" vs report.md "3 реплики" — FIXED on the same branch: single live N_REPLICAS=3, docstring aligned; outputs unchanged.
- D6. EXP8 stray alias `np_log` — FIXED on the same branch.
- D7. Slogan "Торрент для кода…" repeated verbatim across pages (RU: vsem/uchenym/filosofiya + EN mirrors): looks like the harmony-slogan pattern; intent undocumented — RESOLVED by operator decision 2026-11-29: the metaphor is good and stays, but verbatim repetition must go. Kept exactly one instance per language on the for-everyone pages (ru/vsem.html:64, en/for-everyone.html:67); removed from ru/uchenym.html:50, ru/filosofiya.html:63, en/scientists.html:53, en/philosophy.html:66; surrounding paragraph text preserved (A6 follow-up).
  Status: RESOLVED; Owner: operator; Next action: none (D7 repetition removed 2026-11-29).
