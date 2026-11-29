# Link ecosystem — borrow map (deep-foundation / link-foundation / linksplatform)

Verified 2026-10-29 by live fetching (GitHub READMEs, npm tarball metadata, Habr full texts).
Why this matters: an ecosystem reviewer answered the ALLcodeOCEAN concept with
"we already did this at github.com/deep-foundation" — this atom is the calibrated reply,
and the concrete borrow list if the prototype phase starts.

## Relationship verdict (evidence-based)

| Dimension | deep-foundation ecosystem | ALLcodeOCEAN |
|---|---|---|
| Vision rhetoric | "make all software on the planet compatible via Deep system" (org README) | planetary ocean of code — same ambition |
| Unit granularity | links as "minimal units of meaning"; packages contain links (Habr 656879) | fragments/plankton, content-addressed |
| Assembly | humans assemble from packages "in one click"; central PostgreSQL/Hasura | swarm of agents assembles under Φ + MDL — NOT present there |
| Network model | centralized server; site dead; stalled ~2024 (deeplinks last push 2024-10; Habr badge "for sale") | DHT/gossip/CRDT — NOT present there |
| Trust | runtime execution, jsonschema data validation | executable tests as trust + reputation + stake — NOT present there |

Overlap = data-model layer + vision rhetoric. Mechanism delta (evolutionary swarm assembly, MDL,
decentralized trust) is untouched by them. Broad credit is due regardless: same-family ideas
published 2021-2024 (also CC0).

## Borrowable kit (all Unlicense, verified)

| Artifact | Where | Standalone? | Use for us |
|---|---|---|---|
| links-notation (Lino) parser | link-foundation/links-notation; npm 0.27.x; impls in 8 languages incl. Rust/Python/JS | YES — no server, no Deep | text interchange format for fragment manifests; human-editable, lossless round-trip |
| doublets-rs | linksplatform/doublets-rs; crates.io `doublets` 0.10.x, ~78k downloads, active 2026 | YES — mem-mapped links store, no server | local fragment-registry storage kernel (links file), if SQLite is deemed not-link-native |
| deep-package tarball shape | any `@deep-foundation/*` npm tarball: package.json + deep.json (data[] link-insert DSL, dependencyId refs) | YES as a FORMAT (mirror, not run — their runtime is stale) | ready-made declarative shape for plankton manifests without inventing one |
| deep-theory (README, RU) | github.com/deep-foundation/deep-theory | doc only | required credit in analogues (links theory, set-theoretic) |

Non-borrow (stale or opaque): deeplinks/Hasura stack (210 open issues), deepcase/react UI,
capacitor-* packages (server-bound), platform-rs (LGPL-2.1, incompatible with CC0 cleanliness;
superseded by doublets-rs).

## Local prototype of the same family (verified live by GLM 2026-10-29)

`meta-language` (agent-memory workspace, Rust+JS parity project of the link-foundation family):
self-describing links network, .lino serialization, sha256 source registers, executable
requirement-ledger discipline ("no skipped tests or plans presented as evidence").
Status: crates/npm published, ~870 test files; formal acceptance (issue-195) FAIL 80/461
(`meta-language/docs/issue-195-requirement-ledger.md:10`, local HEAD `cdf2bbd`, re-checked
2026-11-29; the earlier figure tied to commit 5bdf99dc on 2026-10-16 is not verifiable
in the local clone) — treat as prototype, not as proven infra.

## If prototype phase 1 starts (roadmap item 10), the thin-slice stack

1. Manifest: fragment = `.lino` block (interface, tests, resource profile) + sha256 (content address).
2. Store: doublets-rs `.links` file OR plain SQLite — decide by prototype metric, not by ideology.
3. Verifier: existing EXP9 CEGIS toy + EXP10 MDL pressure scripts (seed 42) as first executor layer.
4. Baseline to beat: plain LLM generation on the same curated corpus (roadmap item 3).
