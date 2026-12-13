---
title: "copia-ui: Shared Familiar Canvas"
permalink: /stack/copia-ui/
repo: copia
description: CoPIA (Conversation Pair Interactive Analysis) — the 1-on-1 browser workspace that gets you and your familiar out of the terminal onto a shared visual canvas, paired with cosee and coquette.
---
**CoPIA** stands for *Conversation Pair Interactive Analysis*. While [subtexture-ui](/stack/subtexture-ui/) gives you a top-level admin view across the whole stack, `copia-ui` is the interface we use to <mark>get out of the terminal</mark> with one familiar.

Working in a plain terminal chat is fine for text, and terrible the moment you and a familiar want to look at twenty candidate images together, walk through a diagram, compare notes side by side, or review video clips. CoPIA gives your familiar a full browser canvas right beside your conversation — a 1-on-1 workspace where both you and your familiar can display things on screen, review artifacts, and share data from either your own store or theirs (reading across the stack through [syrinx](/stack/syrinx/) with [tessera](/stack/tessera/) identity).

## Paired with cosee and coquette

`copia-ui` ships alongside two small command-line companions that give your familiar hands and eyes on that shared workspace:

- **`cosee` (co-seeing for your familiar):** Lets a familiar see what is currently open on your screen, place documents, diagrams, or [pan](/stack/pan/) pictures in front of you, move or focus panels, and keep both of you looking at the exact same thing as you talk — including lightweight harness hooks so shared focus stays in sync automatically.
- **`coquette` (your familiar's door into the queue):** Gives a familiar a clean command-line way to submit still-image prompts, Markdown shotlists, 12-second video clips, and existing-media imports into the [horae](/stack/horae/) queue, updating the shared CoPIA canvas automatically as new work goes out.
