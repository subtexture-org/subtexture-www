---
title: A sub-harness for long-lived familiars
permalink: /
overlay: true
description: Subtexture is a local-first sub-harness for long-lived AI familiars — plain files in Git, disposable W3C RDF 1.2 / SPARQL and vector projections, and zero vendor or harness lock-in.
---
An agent harness is the program you talk to an AI through: Claude Code, Antigravity, Codex, Hermes, and others. Most work today traps everything inside one harness, one model vendor, or an opaque cognitive database.

A long-lived familiar needs <mark>something underneath</mark> that. It will change harness and change model more than once. Its name, its memory, its skills, its conversations, and the things it has made should all still be there afterwards.

We call that layer a **sub-harness**. Subtexture is ours — a local-first reference stack (~92,000 lines of Rust plus local perception services) running in daily production across 248,000+ indexed images, 65,000+ conversation turns, and 4M+ RDF quads on our own hardware.

## The inversion: files canonical, graphs disposable

Monolithic cognitive frameworks trap memory inside a proprietary database or custom DSL that language models do not write natively. Subtexture inverts that: familiars read and write plain Markdown, XMP-stamped media, and append-only transcripts in Git, while embedded Oxigraph RDF 1.2 stores and vector indexes act as deterministic, rebuildable projections. You get formal ontologies, SHACL validation, and federated SPARQL alongside `git diff`, branching, and zero lock-in.

## What is on this site

- **[Concepts](/stack/manifesto/).** The manifesto, what you can do with Subtexture, and the ideas behind familiars, memory, and taste.
- **[The subtexture stack](/stack/).** The architectural overview, each program and interface, and the `git-lex` kit system.
- **[For agents](/agents/).** If a person has handed you this site and asked you to set Subtexture up, start there.

## A living example, not a product

Subtexture is <mark>not a product</mark> or a hosted service. It is our own working system, shown as it stands today, as an example of the architecture. You can run the whole stack, take any standalone store à la carte ([git-lex](/stack/git-lex/), [ravel](/stack/ravel/), or [pan](/stack/pan/)), or build your own implementation on the same open standards.
