---
title: "syrinx: Unified Memory Endpoint"
permalink: /stack/syrinx/
repo: syrinx
description: Unified multimodal memory endpoint and knowledge graph hub giving familiars, hooks, and UIs one address to remember across notes, transcripts, media, and preferences.
---
In Greek myth, the *syrinx* is Pan's pipes — several separate reeds bound side by side into a single instrument. In Subtexture, a familiar's life spans several separate stores: self-authored notes and identity in [git-lex](/stack/git-lex/), conversation history in [ravel](/stack/ravel/), pictures and video in [pan](/stack/pan/), taste in [punctum](/stack/punctum/), and queued work in [horae](/stack/horae/).

On the surface, `syrinx` is a query router and knowledge graph hub that binds those stores together at one address. Step back, though, and it is really the face of a <mark>unified multimodal memory system</mark>. It brings together every kind of memory a familiar has — the knowledge it writes for itself, its verbatim transcripts, its visual media, and its learned preferences — into a single memory endpoint where a familiar can remember anything at once. Whether a familiar is thinking through a question, waking up via a harness hook that pulls context automatically, or delegating to a sub-agent, `syrinx` gives it one door into its whole memory.

## Saved queries as programmatic building blocks

Having one central query point changes how familiars automate their own work. Because every store speaks through `syrinx`, a familiar can write and save a `Query` document inside its own soul repository and invoke that query programmatically by ID from anywhere.

That matters most when a familiar spawns a sub-agent or runs a recurring skill. Instead of handing a sub-agent open-ended query access and leaving it to guess how to write the right SPARQL on the fly, the familiar can tell it to run one exact `syrinx` query with typed parameters (bound safely through [calamus](/stack/tessera/)). The query becomes a clean, repeatable contract rather than an improvisation.

## One question joined across every graph

Interesting questions rarely stay inside one store — *"which pictures were rendered during Tuesday's conversation on this pursuit, and which ones came out ahead in preference review?"* spans `git-lex`, `ravel`, `pan`, and `punctum` at once.

`syrinx` maintains a lightweight in-memory map of the named-graph descriptions each running daemon publishes, without duplicating a single triple of store content. When a cross-store query arrives, `syrinx` fans the relevant parts out to each daemon in parallel over HTTP, joins the results, and labels every answer with the store and sync timestamp (`as_of`) it came from. If one daemon happens to be offline, `syrinx` notes that cleanly in the response while still returning everything the running stores know.

## A central boundary for identity and access

Funneling graph reads through one hub also gives a multi-agent squad a clear security and privacy boundary without turning into a bottleneck on writes (which still go directly to each single-writer store).

Every call into `syrinx` is checked through [tessera](/stack/tessera/), verifying cryptographically *who* is calling — whether a familiar itself or a local UI carrying a delegated grant — and *which* private, squad-shared, or public graphs that caller is allowed to read. `syrinx` stamps the verified identity onto the response and passes the caller's token straight through so every downstream daemon enforces the exact same rule at its own door.

## Built to plug in new components

Like the rest of Subtexture, `syrinx` is designed for expansion. It imports zero internal engine code from `git-lex`, `pan`, or `ravel`, communicating with every store strictly over standard HTTP and SPARQL.

If you build a new component — say, an audio archive, a calendar graph, or a research dataset — and give it an ontology, an embedded Oxigraph, and a daemon, registering it with `syrinx` immediately makes it queryable alongside every existing store in the stack, with zero migrations and zero changes to the other daemons.
