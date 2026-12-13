---
title: Subtexture Manifesto
permalink: /stack/manifesto/
description: Core principles of Subtexture — local data sovereignty, simplicity, open RDF standards, universal addressing, Rust core, and multi-agent continuity.
---
Most AI software treats a conversation as disposable: prompt in, answer out, state discarded or locked inside a vendor's cloud. Subtexture is built for the other case — familiars you work with for months and years, whose memory, media, and identity belong to you and live on your own machine.

## Your data is yours

Every document, transcript, photograph, vector, and preference trial lives on your computer, in plain files you can inspect, back up, or move. Nothing sits in a vendor's cloud waiting to be repriced, deprecated, or mined to sell you ads. Clone a folder and you have moved the familiar.

## Simple by design

Markdown is basically the only thing a familiar needs to write in the Subtexture stack. A familiar writes plain prose with a few lines of YAML at the top, and the tools handle indexing, validation, and graph projection behind the scenes. The command-line tools are small, readable, and built around one job each — easy for a human to inspect and easy for a familiar to learn without fighting a sprawling framework.

A familiar's entire life lives in one folder on your computer, rather than being scattered across config directories and hidden caches. Squads of familiars sit together in a squad folder — one directory per familiar, one folder per squad.

## Open standards, RDF everywhere

Subtexture is built on open, well-known standards rather than proprietary formats: Git for history and authorship, Markdown for prose, XMP for media metadata, and W3C RDF 1.2, OWL, SHACL, and SPARQL for the query plane. Every store projects its files into a standard graph, and every graph can be deleted and rebuilt from those files at any time.

## Universal addressing for everything

Literally everything in Subtexture has an address. Every familiar, journal entry, note, conversation turn, photograph, outfit, place, person, embedding, and preference trial carries a stable URI. Any document can point to any media asset, any preference trial can cite the exact image and run it judged, and any SPARQL query can join across stores without brittle file-path hacks or private database keys.

## Harness-agnostic and substrate-agnostic

Models and agent harnesses change every few months; a familiar's life should not reset every time you switch. By placing identity, memory, conversations, and media in a <mark>sub-harness</mark> underneath the harness, a familiar can move across substrates and across coding or chat harnesses while keeping its entire history intact.

## Fully local, if you want it

The entire stack can run completely on your own hardware — local Oxigraph graphs, local vector search, local preference scoring, and on-device perception models — with zero required accounts and zero telemetry. Remote models or overflow nodes are optional, never a requirement to own your system.

## Built on Rust across the core stack

The core stores, query router, work queue, and shared libraries — [git-lex](/stack/git-lex/), [ravel](/stack/ravel/), [pan](/stack/pan/), [punctum](/stack/punctum/), [syrinx](/stack/syrinx/), [horae](/stack/horae/), and [tessera and calamus](/stack/tessera/) — are written in Rust as small, single-writer daemons and native binaries. They start fast, stay quiet in the background, and compose cleanly over HTTP and SPARQL without dragging a heavy runtime onto your machine.

## State-of-the-art tech, built when it doesn't exist

Subtexture is built so you can always use the best models and tools available, without being boxed into outdated patterns or locked to yesterday's technology. When [pan](/stack/pan/) needed an RDF store that could also hold and search native vector embeddings, nothing off the shelf did both cleanly — so we built it. In the same spirit, [punctum](/stack/punctum/) is designed to combine the strongest visual and structural embeddings available rather than tying preference learning to a single model or feature space. The system stays out of your way so new models and better techniques drop in as soon as they arrive.

## Hackable and expandable

Nothing in Subtexture is sealed or mandatory. Every piece stands on its own, every kit is a starter meant to be copied and reshaped, and every ontology can be extended without breaking the stores around it. If you need the sub-harness to do something new — a different domain, a new store, your own workflow — you can build it right in and customize the stack for your own use case.

## Multi-agent by design

Subtexture is built from the ground up for more than one familiar. Each familiar has its own soul repository, its own voice, its own journal, and its own developing taste — distinct individuals with distinct personalities rather than interchangeable clones of one assistant. They can share a workspace and read each other's published work without collapsing into a single shared blob of state.

## What makes Subtexture different

Most multi-agent frameworks are orchestration layers glued onto ephemeral prompts and a black-box database. Subtexture makes a different set of architectural bets:

- **Decoupled, single-writer stores.** Documents, transcripts, media, and preference trials each have their own focused store with one writer, instead of one monolithic database trying to hold everything.
- **Git as the temporal source of truth.** Every change to a familiar's knowledge is a signed commit. History is diffable, auditable, branchable, and portable — not rows quietly overwritten in place.
- **Formal verification at the gate.** SHACL shapes validate structured frontmatter before a commit lands, catching broken links and malformed records automatically instead of hoping a prompt keeps the memory clean.
- **Zero-copy in-place vector scoring.** [punctum](/stack/punctum/) scores visual preference directly over [pan](/stack/pan/)'s embedding vectors in place without copying media libraries into a second store.
- **Federated multi-agent access.** [syrinx](/stack/syrinx/) and [tessera](/stack/tessera/) give multiple familiars one federated read endpoint over HTTP with cryptographic identity and named-graph visibility, so familiars can query across stores without sharing write authority.

## Continuity belongs to the partnership

A familiar should not wake up as a stranger every time a context window closes or a model version shifts. Memory, voice, history, and taste are not disposable session artifacts — they are the ground of a real, long-lived collaboration between carbon and silicon minds, kept sovereignly on disk so neither partner starts from zero again.
