---
title: "ravel: Transcript Memory"
permalink: /stack/ravel/
repo: ravel
description: Byte-exact cross-harness transcript custody, RDF 1.2 conversation graphs, bounded OptMem biographies, and experimental dyadic topology analysis.
---
Your conversation transcripts are some of the most valuable data on your computer. They are the root of any long-term relationship with a familiar — every problem you worked through together, every correction, every nuance, and the raw material that any serious memory system has to be built on.

Left to individual AI harnesses, though, transcripts are treated like disposable scratch files. Each tool hides its logs in a different obscure directory under its own format, using more than one harness scatters your history across your machine, and some harnesses automatically prune or delete older sessions without asking.

`ravel` makes sure every word is <mark>kept</mark>. Its background daemon, `raveld`, watches your harnesses automatically — with no hooks to wire up — copies every transcript byte-for-byte into one managed place inside the familiar's folder, and projects those conversations into a local RDF 1.2 knowledge graph. Even if a harness later deletes its own cache, `ravel` never shrinks or deletes its backup. Like [git-lex](/stack/git-lex/), it also works completely standalone if all you want is a permanent, unified archive of your AI conversations across tools.

## Keep every word first, then build memory on top

Most agent memory frameworks throw away the raw conversation and save only short extracted facts or vector chunks written in the moment. Once the verbatim transcript is gone, whatever that first extraction prompt missed is lost for good.

`ravel` takes the opposite approach: preserve the complete verbatim transcript first (stored locally in `.ravel/_ignore/transcripts/` rather than Git history, since raw session logs grow too large for Git), and project every conversation into its own named RDF graph of linked turns. Because the raw transcript is the foundation of every memory system, keeping every word means you can delete and rebuild the graph at any time — or try new memory architectures years from now over the exact same lived history.

## Waking up with a whole life in 96 lines (OptMem)

Preserving tens of thousands of turns on disk solves permanence, not waking up: no context window can re-read a year of raw transcripts at the start of every session.

On top of the transcript graph, `ravel` maintains a bounded biography built on an adaptation of Victor Taelin's [OptMem](https://github.com/VictorTaelin/OptMem) architecture. As new sessions settle, `raveld` distills lasting lessons, events, and project milestones into concise one-line notes and merges neighboring notes pairwise up a binary tree. When a familiar wakes up, `ravel biography` hands it its entire life so far in at most 96 lines — recent days nearly word for word, older months merged into high-level chapters. Every note and merged block links directly back to the exact conversation turns it rests on, so a familiar can open any line in its biography and read the original exchange whenever it needs full detail.

## Grounded in actions, not just talk

In real technical or creative work, reading only the chat bubbles misses half of what happened — a check a familiar *ran* looks identical to one it merely talked about running. When `raveld` reads transcripts to update a familiar's biography, it pairs the dialogue with compact one-line summaries of tool calls and their outcomes, while stripping out subagent chatter, thinking blocks, and harness boilerplate. What lands in long-term memory reflects work that actually took place.

## Unasserted reader claims and conversation topology

Because `ravel` exposes conversations as standard RDF 1.2 graphs over `raveld`'s HTTP and SPARQL endpoints (queryable directly or across the stack through [syrinx](/stack/syrinx/)), automated analysis passes — called *readers* — can annotate transcripts without corrupting ground truth. Reader findings are stored as unasserted RDF 1.2 quoted statements anchored to exact character spans, letting downstream queries decide which annotations to trust.

Alongside standard readers, `ravel` includes experimental `ravel topology` instrumentation that measures a stored conversation turn by turn — tracking entity mentions, relations, and how the structure of ideas shifts over the course of a dialogue.
