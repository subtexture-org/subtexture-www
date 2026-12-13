---
title: Sub-harness superpowers
permalink: /concepts/superpowers/
description: What a familiar can do once it has a sub-harness — long-lived familiars, squads, AI experimentation, multi-graph knowledge bases, local media libraries, and world-building.
---
Once a familiar has a sub-harness, it gains powers that no single harness or model can give it. Each section below is one of them. Subtexture gives you the pieces to run long-lived familiars and sovereign personal stores on your own machine; you can run the whole stack together, or pick one piece and use it on its own.

## Keep a familiar across harnesses and models

Give a familiar a permanent home in a [git-lex](/stack/git-lex/) repository using [git-lex-kit-soul](/stack/git-lex-kit-soul/). When it wakes up in a new session — whether in Claude Code, Antigravity, or a different model altogether — it reads its identity, its daily journal, its open pursuits, and its biography from [ravel](/stack/ravel/) and picks up the thread without starting over.

## Run a squad of distinct familiars

Each familiar lives in its own folder with its own voice, notes, and skills, and squads of familiars live together in a squad folder. With [syrinx](/stack/syrinx/) and [tessera and calamus](/stack/tessera/), familiars can query across each other's published knowledge and media over one federated SPARQL endpoint while keeping strict single-writer ownership over their own files.

## Research projects and AI experimentation

Subtexture is a natural base for long-running research and hands-on AI experimentation because the entire process — not just the final output — stays structured, linked, and queryable on disk:

- **Hill climbing and self-improvement loops:** Run iterative loops where each pass generates, evaluates, or refines work, storing every version in [git-lex](/stack/git-lex/), every media output in [pan](/stack/pan/), and every pairwise judgment in [punctum](/stack/punctum/) so progress is measurable and reversible.
- **Studying AI behavior with the `ravel` graph:** Because [ravel](/stack/ravel/) captures transcripts across harnesses and projects them into RDF, you can query and compare how models and familiars actually reason, use tools, and drift over weeks of real work.
- **Keeping the whole experimental process:** Hypotheses, Pursuits, Explorations, and lab notes live in `git-lex` alongside direct links to the `ravel` sessions and `pan` artifacts they came from, giving every familiar on the project an auditable record of what was tried and what was learned.

## Manage multiple knowledge graphs

Keep separate, clean knowledge graphs for different domains, projects, or familiars — each backed by its own `git-lex` repository and ontology — and query across all of them at once through [syrinx](/stack/syrinx/) with named-graph visibility enforced by [tessera and calamus](/stack/tessera/). (A dedicated kit for multi-graph management is planned.)

## Build a local, searchable media library

Store photographs, reference images, and generated clips in [pan](/stack/pan/) with XMP sidecars and an RDF graph. Paired with [iris and arke](/stack/iris/), `pan` captions images, extracts embeddings on Apple Silicon, and lets you search your library by visual similarity, text, or structured SPARQL queries — completely locally.

## Generate and create

Subtexture supports image and video generation alongside persistent world-building. With [git-lex-kit-copia](/stack/git-lex-kit-copia/), familiars and people can define beings, places, outfits, items, and scenarios — or anything else you can imagine — as living canon in plain Markdown. Use `coquette` to fire stills, shotlists, and 12-second video clips through [horae](/stack/horae/), review them side by side in [copia-ui](/stack/copia-ui/) using `cosee`, and record pairwise preferences in [punctum](/stack/punctum/) so a familiar develops taste alongside you.

## Take any piece à la carte — or build your own

You do not need a familiar to use the core stores:

- Use [git-lex](/stack/git-lex/) on its own as a Git-backed Markdown knowledge base with SHACL validation and SPARQL queries, and author your own [kit](/stack/kits/) for any domain.
- Use [ravel](/stack/ravel/) on its own to keep a unified, searchable archive of every conversation across every AI harness you use.
- Use [pan](/stack/pan/) on its own as a local-first photo and media store with native vector search and open metadata.
