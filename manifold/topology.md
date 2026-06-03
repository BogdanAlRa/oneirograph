# The Dream-Interpretation Knowledge Manifold

A grounded topology built from 18 distilled sources (10 full books + 8 distilled references). **166 nodes, 396 edges.** Every corpus node and edge carries a verbatim quote from the source it came from; the orchestrator's organizing layer is fenced off as `class:synthesis`. Meaning here is *position + connection*, never dictionary lookup — which is the skill's own thesis turned into structure.

Files: `nodes.jsonl` · `edges.jsonl` · `audit.md` (provenance gate) · `SCHEMA.md` (vocabulary) · `build.py` (re-runnable merge/audit).

## The dimensions (the "string-theory" framing, made concrete)
A concept is a *string*; its **vibration modes** are the readings it takes across the dimensions below. The same node (e.g. `symbol:snake`) resonates differently depending on which dimension you view it through. An *interpretation* is a **worldsheet**: a path swept across these dimensions from observed dream-features to a tiered conclusion.

1. **Lens** (8): freudian · jungian · clinical-experiential · somatic-focusing · continuity-neurocognitive · neuroscience-function · creativity · folk-divinatory.
2. **Tier** (3, the evidence weight): T1 observable/continuity · T2 depth/contested hypothesis · T3 folk/speculative.
3. **Knowledge type** (8): THEORY · MECHANISM · METHOD · SYMBOL · FINDING · PRINCIPLE · FIGURE · (+ synthesis: LENS/DEBATE/CONVERGENCE).
4. **Time** (historical): Artemidorus (2nd c.) → Freud (1900) → Jung → Hall/Van de Castle (1966) → Hobson (1977/88) → Hill/Domhoff/Zadra-Stickgold (modern).

## The three convergences (where independent sources agree — the strongest structure)
- **`convergence:anti-dictionary`** — 11 sources, across depth-psychology AND hard science, independently reject fixed-symbol decoding (Artemidorus, Freud, Jung, Hall, Johnson, Gendlin, Hill, Domhoff, Hobson, Zadra-Stickgold) + the folk books refute themselves by contradicting each other. **This is the skill's backbone.** T1.
- **`convergence:continuity`** — dreams track waking concerns (Hill, Domhoff, Hall/Van de Castle, Zadra-Stickgold). T1.
- **`convergence:dreamer-authority`** — meaning is validated by the dreamer's association or felt-sense, not an external key (Johnson, Gendlin, Hill, Jung, Hall). T1.

## The four debates (live tensions — never resolve them silently)
- **`debate:transparent-vs-disguise`** — Freud (hidden, censored) vs everyone modern (transparent). Evidence favors transparent.
- **`debate:dream-function`** — NEXTUP/memory (Zadra-Stickgold) vs no-function (Domhoff) vs threat-sim (Revonsuo) vs problem-solving (Barrett). **Unsettled — assert none.**
- **`debate:rem-vs-forebrain`** — brainstem REM (activation-synthesis) vs forebrain/DMN (neurocognitive). Lesion + developmental data favor forebrain.
- **`debate:who-interprets`** — the dreamer vs the analyst. Field consensus: the dreamer.

## Hubs (the most-connected nodes — natural entry points)
`figure:jung` (37) · `theory:wish-fulfillment` (33, the most-critiqued) · `principle:no-universal-symbols` (25) · `theory:neurocognitive` (22) · `figure:freud` (21) · `theory:activation-synthesis` (21) · `method:hvdc-coding` (19) · `theory:compensation` (16) · `method:hill-three-stage` (16) · `theory:continuity-hypothesis` (15) · `theory:nextup` (15).

## Pathways (how to traverse, not just store)
- **Interpretation** — observed dream-feature → the lenses that speak to it → tier-weighted readings → synthesis. (Lead with T1, offer T2 as hypotheses, label T3.)
- **Evidence** — a claim → the FINDING nodes that support/refute it → its tier.
- **Contradiction** — a SYMBOL → its conflicting folk meanings (`contradicts` edges) → `principle:no-universal-symbols`. Use to *defuse* dictionary expectations.
- **Convergence** — any reading → the convergence hub it belongs to → the independent sources behind it (strength via agreement).
- **Calibration** — a depth reading (T2) → the modern FINDING that downgrades it (e.g. wish-fulfillment → `finding:dreams-mostly-realistic`, prefrontal-offline → disguise weakly supported).
- **Debate** — a function/mechanism claim → its `debate:` node → the contesting theories. Surface the tension; don't pick a side the evidence hasn't.

## Grounding guarantee
- 151 corpus nodes, 297 corpus-stated edges — each with a verbatim quote + source file (`audit.md` gate: 0 ungrounded).
- 15 synthesis nodes, 99 synthesis edges — the orchestrator's organizing structure (lenses/debates/convergences/tiers/connectors), each carrying a rationale `note`, never masquerading as a corpus claim.
- `edges.jsonl` `class` field is the line between "what the books say" (`corpus-stated`) and "how they interconnect per my reading" (`synthesis`).
