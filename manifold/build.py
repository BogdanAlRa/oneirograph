#!/usr/bin/env python3
"""Merge + dedup + audit the manifold fragments into nodes.jsonl / edges.jsonl / audit.md.
Grounding rule: every node needs >=1 source w/ quote; every edge needs evidence.quote.
Re-runnable. Synthesis edges (frag/S_edges.jsonl) are merged in if present."""
import json, glob, collections, os

ROOT = os.path.dirname(os.path.abspath(__file__))
frag = os.path.join(ROOT, "frag")

def load(pattern):
    for f in sorted(glob.glob(os.path.join(frag, pattern))):
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            line = line.strip()
            if not line:
                continue
            try:
                yield f, i, json.loads(line)
            except Exception as e:
                print(f"  BAD JSON {os.path.basename(f)}:{i}: {e}")

# ---- nodes: merge by id, union sources ----
nodes, dupe = {}, 0
for f, i, o in load("*_nodes.jsonl"):
    nid = o.get("id")
    if not nid:
        print(f"  node missing id {os.path.basename(f)}:{i}"); continue
    if nid in nodes:
        nodes[nid].setdefault("sources", []).extend(o.get("sources", []))
        for k in ("label", "type", "tier", "gloss"):
            if not nodes[nid].get(k) and o.get(k):
                nodes[nid][k] = o[k]
        dupe += 1
    else:
        nodes[nid] = o

# ---- edges: validate endpoints, dedup by (src,rel,dst), merge evidence ----
edges, edupe, dangling = {}, 0, []
for f, i, e in load("*_edges.jsonl"):
    s, r, d = e.get("src"), e.get("rel"), e.get("dst")
    if s not in nodes or d not in nodes:
        dangling.append((os.path.basename(f), i, s, r, d)); continue
    key = (s, r, d)
    if key in edges:
        ev = e.get("evidence")
        if ev:
            edges[key].setdefault("evidence_extra", []).append(ev)
        edupe += 1
    else:
        edges[key] = e

# ---- write graph ----
with open(os.path.join(ROOT, "nodes.jsonl"), "w") as fh:
    for n in nodes.values():
        fh.write(json.dumps(n, ensure_ascii=False) + "\n")
with open(os.path.join(ROOT, "edges.jsonl"), "w") as fh:
    for e in edges.values():
        fh.write(json.dumps(e, ensure_ascii=False) + "\n")

# ---- audit ----
deg = collections.Counter()
for (s, r, d) in edges:
    deg[s] += 1; deg[d] += 1
orphans = [nid for nid in nodes if deg[nid] == 0]
# Grounding gate: corpus nodes/edges need a quote; synthesis (orchestrator layer) needs a rationale note.
no_src = [nid for nid, n in nodes.items() if n.get("class") != "synthesis" and (not n.get("sources") or not any(s.get("quote") for s in n.get("sources", [])))]
no_ev = [k for k, e in edges.items() if e.get("class") != "synthesis" and not (e.get("evidence", {}) or {}).get("quote")]
synth = sum(1 for e in edges.values() if e.get("class") == "synthesis")
stated = sum(1 for e in edges.values() if e.get("class") == "corpus-stated")
synth_nodes = sum(1 for n in nodes.values() if n.get("class") == "synthesis")
typ = collections.Counter(n.get("type", "?") for n in nodes.values())
rel = collections.Counter(e.get("rel", "?") for e in edges.values())

A = []
A.append("# Manifold Provenance Audit\n")
A.append(f"- **Nodes:** {len(nodes)}  ({len(nodes)-synth_nodes} corpus-grounded · {synth_nodes} synthesis · merged {dupe})")
A.append(f"- **Edges:** {len(edges)}  (deduped {edupe})  | corpus-stated {stated} · synthesis {synth}")
A.append(f"- **Dangling edges dropped:** {len(dangling)}")
A.append(f"- **Nodes by type:** " + ", ".join(f"{k} {v}" for k, v in typ.most_common()))
A.append(f"- **Edges by relation:** " + ", ".join(f"{k} {v}" for k, v in rel.most_common()))
A.append(f"\n## Grounding gate")
A.append(f"- Nodes lacking a sourced quote: **{len(no_src)}** {no_src[:20]}")
A.append(f"- Edges lacking an evidence quote: **{len(no_ev)}**")
A.append(f"- Orphan nodes (no edges): **{len(orphans)}** {sorted(orphans)[:30]}")
A.append(f"\n## Most-connected nodes (manifold hubs)")
for nid, dval in deg.most_common(20):
    A.append(f"- {dval:>3}  {nid}  ({nodes[nid].get('type','?')})")
if dangling:
    A.append(f"\n## Dangling edges (endpoint undefined — review)")
    for fn, i, s, r, d in dangling[:40]:
        A.append(f"- {fn}:{i}  {s} -{r}-> {d}")
open(os.path.join(ROOT, "audit.md"), "w").write("\n".join(A) + "\n")
print("\n".join(A[:8]))
print(f"\n  wrote nodes.jsonl ({len(nodes)}), edges.jsonl ({len(edges)}), audit.md")
