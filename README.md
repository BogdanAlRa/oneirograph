<div align="center">

![Oneiro — dream interpretation for Claude](assets/social.png)

# Oneiro — Dream Interpretation for Claude

**A Claude skill that *reads* your dream instead of looking it up in a dictionary.**

*Grounded in 18 sources, from Freud to modern sleep science · not a single "snake = betrayal" in sight*

</div>

---

Paste a dream, get a real interpretation. Most dream tools are dictionaries: *teeth falling out = anxiety*, full stop. **Oneiro is the opposite.** It interprets your dream the way the actual field does, by reading it against your waking life and your own associations, tier-labeled by how much evidence stands behind each reading, and it refuses the one move the whole field rejects: assigning a fixed, universal meaning to a symbol.

It's a [Claude Code](https://claude.com/claude-code) skill. Drop it in, describe a dream, and it walks you from what's *observable* about the dream to grounded hypotheses, always handing the meaning back to you.

## Install

```bash
git clone https://github.com/BogdanAlRa/oneiro-dream-interpretation-for-claude.git \
  ~/.claude/skills/oneiro
```

That's it. The skill auto-activates in Claude Code when you talk about a dream.

## Use

Just describe a dream:

> *"I keep dreaming my teeth are crumbling and falling out."*

Oneiro won't say "that means anxiety." It will observe the dream, ask what's going on in your waking life and what the image brings up for *you*, give you the best-evidenced reading first, offer the depth-psychology angles as labeled hypotheses, and end with a question. Real interpretation converges over a couple of exchanges; it is never a one-shot decode. See [**SKILL.md**](SKILL.md) for the full method.

## Why it's different

The whole field, across traditions that agree on nothing else, converges on one point: **a dream symbol's meaning is context-dependent, not universal.**

- **Artemidorus** (2nd c.): the same image means different things by the dreamer's trade and circumstances.
- **Freud** (1900): meaning comes from the dreamer's own associations, not a symbol table.
- **Modern content analysis** (Hall/Van de Castle, Domhoff): blind study of thousands of dreams finds *no evidence* for universal symbols.

The four folk dream-dictionaries even disprove themselves by flatly contradicting each other. Oneiro is built on that convergence, so it can't hand you a clichéd lookup.

## What it's grounded in

18 sources spanning ~1,800 years (full list in [**BIBLIOGRAPHY.md**](BIBLIOGRAPHY.md)): the public-domain canon (Freud, Jung, Artemidorus, Arnold-Forster, Lang), clinical method (Hill, Hall, Johnson, Gendlin, *Man and His Symbols*), and modern science (Hobson, Domhoff, Antrobus & Bertini, Zadra & Stickgold, the Hall/Van de Castle coding system). Their knowledge is distilled into a graph where **every concept and relation carries a verbatim source quote** — nothing from a language model's training priors.

## Bonus: explore the knowledge behind it

If you want to *see* what the skill knows, there's an [**interactive visualization**](https://bogdanalra.github.io/oneiro-dream-interpretation-for-claude/) of that grounded graph (166 concepts, 396 relations). It's just a way to browse the sources, the skill is the point.

![A frame from the knowledge visualization](assets/cover.png)

## License

Skill, method, and visualization are MIT ([LICENSE](LICENSE)). On quotations and copyright, see [NOTICE.md](NOTICE.md): this repo contains **no full text** of any copyrighted source, only short attributed citations.

<div align="center"><sub>Reads your dream. Doesn't look it up.</sub></div>
