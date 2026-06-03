# Manifold Schema + Seed Vocabulary (extractors MUST bind to this)

Emit two JSONL files. One JSON object per line. Every node and edge MUST carry provenance to the distilled source it came from. Use the SEED IDs below for shared concepts so fragments merge cleanly; mint new IDs with the same `type:kebab-slug` convention.

## NODE (one per line)
```json
{"id":"theory:continuity-hypothesis","label":"Continuity hypothesis","type":"THEORY","tier":"T1","sources":[{"file":"16_domhoff_emergence_of_dreaming.md","loc":"Core thesis","quote":"<=25 words verbatim"}],"gloss":"one sentence in your own words FROM THE SOURCE"}
```
- `type` ∈ THEORY · MECHANISM · METHOD · SYMBOL · FINDING · PRINCIPLE · FIGURE · TIER
- `tier`: T1 (observable/continuity/established), T2 (depth hypothesis), T3 (folk/speculative/esoteric), or "" for figures/mechanisms.
- A node may appear in multiple fragments with different `sources`; the merge will union them by `id`. Always use the SEED id if one exists.

## EDGE (one per line)
```json
{"src":"figure:domhoff","rel":"refutes","dst":"theory:activation-synthesis","class":"corpus-stated","evidence":{"file":"16_domhoff_emergence_of_dreaming.md","loc":"Relations","quote":"<=25 words verbatim"},"note":""}
```
- `rel` ∈ supports · contradicts · refutes · supersedes · is-mechanism-of · is-method-of · proposed-by · amplifies · critiques · converges-with · builds-on · requires · tier-of · example-of
- `class`: ALWAYS `corpus-stated` for extractor agents (the source text literally states the relation). Do NOT emit `synthesis` edges; those are added later by the orchestrator.
- `evidence.quote` MUST be a verbatim phrase from the distilled file that supports the relation. No quote → do not emit the edge.

## SEED node IDs (use these exact ids when the concept appears)
FIGURE: figure:freud, figure:jung, figure:hobson, figure:domhoff, figure:hill-clara, figure:hall-james, figure:johnson, figure:gendlin, figure:barrett, figure:zadra, figure:stickgold, figure:hall-calvin, figure:vandecastle, figure:artemidorus, figure:perls, figure:foulkes, figure:revonsuo, figure:solms, figure:von-franz, figure:crick, figure:arnold-forster, figure:lang
THEORY: theory:wish-fulfillment, theory:activation-synthesis, theory:reciprocal-interaction, theory:continuity-hypothesis, theory:neurocognitive, theory:embodied-simulation, theory:nextup, theory:memory-consolidation, theory:threat-simulation, theory:compensation, theory:protoconsciousness, theory:problem-solving, theory:individuation
PRINCIPLE: principle:no-universal-symbols, principle:meaning-is-context-dependent, principle:transparent-not-disguised, principle:dreamer-holds-meaning, principle:dream-series-over-single, principle:dreams-are-meaningful, principle:affect-is-reliable, principle:all-figures-are-self
MECHANISM: mechanism:condensation, mechanism:displacement, mechanism:secondary-revision, mechanism:representability, mechanism:weak-association-search, mechanism:dmn-activation, mechanism:rem-pgo-activation, mechanism:aminergic-cholinergic-shift, mechanism:numinosity
METHOD: method:free-association, method:amplification, method:active-imagination, method:focusing-felt-sense, method:hill-three-stage, method:johnson-four-step, method:dream-incubation, method:hvdc-coding, method:dream-journal-series, method:dramatic-structure, method:bias-control, method:subjective-objective-level
FINDING: finding:dmn-substrate, finding:dreams-mostly-realistic, finding:dreaming-matures-age-9-13, finding:rem-dreaming-dissociation, finding:aggression-over-friendliness, finding:children-bland-dreams, finding:lesion-dream-cessation, finding:emotions-context-appropriate
TIER: tier:T1, tier:T2, tier:T3
