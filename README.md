<div align="center">

![Oneirograph](assets/social.png)

# Oneirograph

**A grounded knowledge graph of how humans interpret dreams.**

*166 concepts · 396 relations · 18 sources · zero ungrounded*

[**▶ Explore the interactive manifold**](https://bogdanalra.github.io/oneirograph/) · [Read the topology](manifold/topology.md) · [Sources](BIBLIOGRAPHY.md)

</div>

---

Every dream app is a dictionary: *snake = betrayal*, full stop. **Oneirograph is the inverse.** It wires 166 concepts and 396 relationships, drawn from 18 primary sources spanning Artemidorus, Freud and Jung through Hobson, Domhoff and modern sleep neuroscience, into one navigable topology. A symbol's meaning here isn't *looked up*; it's *traversed*. Walk out from any image and the graph routes you to the one thing 1,800 years of the field agree on: **there are no universal symbols.**

The structure is the argument. A flat dictionary would let "snake" sit there with a fixed meaning attached. In the manifold, `symbol:snake` is a node whose only edges lead to `principle:no-universal-symbols` and the lens that labels it folklore. **You physically cannot reach a dictionary answer by walking the graph.**

## Why a graph, not a dictionary

The whole field, across traditions that otherwise agree on nothing, converges on one point: *a dream symbol's meaning is context-dependent, not universal.*

- **Artemidorus** (2nd c.): the same image means different things by the dreamer's trade, status, and custom.
- **Freud** (1900): meaning emerges from the dreamer's own associations — "the whole content of the dream is certainly not to be interpreted symbolically."
- **Modern content analysis** (Hall/Van de Castle, Domhoff): blind study of thousands of dream reports finds *no evidence* for universal symbol meanings.

Even the four folk dream-dictionaries in the corpus disprove their own premise — they flatly contradict each other (flying is "marital calamity" in one and an "excellent omen" in two others). Oneirograph encodes that convergence as the graph's backbone (`convergence:anti-dictionary`, its most-connected principle).

## Explore it

The [**interactive visualization**](https://bogdanalra.github.io/oneirograph/) is a single self-contained HTML file (no build step, no dependencies). Drag to pan, scroll to zoom, hover any node for its source quote, click to isolate its neighborhood, filter by **tier** (evidence weight), by **kind of knowledge**, or trace a single **lens** through the web.

![A frame from the live manifold](assets/cover.png)

## What's inside

```
manifold/
  nodes.jsonl     166 concepts, each typed + tier-weighted + provenance-stamped
  edges.jsonl     396 typed directed relations
  topology.md     the human-readable map (dimensions, lenses, debates, convergences)
  audit.md        the provenance gate (0 ungrounded)
  SCHEMA.md       node/edge vocabulary
  build.py        re-runnable merge + audit
index.html        the interactive observatory (the viz)
data.js           the graph, bundled for the viz
```

**Node types** — `THEORY` `MECHANISM` `METHOD` `SYMBOL` `FINDING` `PRINCIPLE` `FIGURE`, plus a synthesis layer of `LENS` `DEBATE` `CONVERGENCE`.
**Edge types** — `supports` `contradicts` `refutes` `supersedes` `is-mechanism-of` `is-method-of` `proposed-by` `amplifies` `critiques` `converges-with` `builds-on` `requires` `tier-of`, plus `groups` `in-debate` `in-convergence`.

## The grounding guarantee

This is the part that matters. The graph was built **from the corpus alone, not from a language model's training priors:**

- Every corpus node and edge carries a **verbatim source quote** with its file. The audit gate reports **0 of 151 nodes and 0 of 297 edges ungrounded.**
- The **`class`** field draws the line between what the books *say* (`corpus-stated`, 297 edges) and how they *interconnect* per the author's reading (`synthesis`, 99 edges — lenses, debates, convergences, tier placements). Nothing is blurred.
- **No neural embeddings.** A vector layout would smuggle pretrained knowledge in through geometry. The topology is explicit typed edges only, every one traceable to text.

## How it was built

18 sources → distilled by reader agents into structured notes (provenance on every claim, "from this text only") → extracted into a typed graph against a shared vocabulary → merged, deduplicated, and audited → an organizing synthesis layer added on top, clearly fenced off. The full pipeline is in [`manifold/build.py`](manifold/build.py) and the [topology map](manifold/topology.md).

## The shape that emerged

- **Hubs:** Jung (37 links, the center of gravity), wish-fulfilment (33, the most-contested node), no-universal-symbols (25, the backbone).
- **8 lenses:** freudian · jungian · clinical-experiential · somatic-focusing · continuity-neurocognitive · neuroscience-function · creativity · folk-divinatory.
- **3 convergences:** anti-dictionary · continuity · dreamer-authority.
- **4 live debates** (surfaced, never silently resolved): transparent-vs-disguise · dream-function · rem-vs-forebrain · who-interprets.

## Build it yourself

```bash
python3 manifold/build.py    # re-merges fragments → nodes.jsonl, edges.jsonl, audit.md
python3 -m http.server 8000  # then open http://localhost:8000
```

## Sources & license

18 sources spanning ~1,800 years of dream interpretation — see [**BIBLIOGRAPHY.md**](BIBLIOGRAPHY.md). Code is MIT ([LICENSE](LICENSE)). On quotations and copyright, see [**NOTICE.md**](NOTICE.md): this repository contains **no full text** of any copyrighted work — only short, attributed provenance quotations as scholarly citation.

<div align="center"><sub>Built from the corpus, not from priors.</sub></div>
