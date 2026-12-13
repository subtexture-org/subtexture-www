---
title: A memory that outlives the model
permalink: /problems/memory/
summary: What an agent has learned should come with it to the next model and the next harness.
---
## The problem

A model starts every conversation <mark>knowing nothing</mark> of the last one. Harnesses add memory, each in
its own way, and that memory stays behind when you change harness.

## Our answer

- **Memory is <mark>Markdown in Git</mark>.** A journal, notes, skills and the agent's description of itself
  are plain files in its own repository.
- **The files are also a graph.** A few lines at the top of each file say what kind of thing it
  is and what it relates to. git-lex turns those into a graph that can be queried.
- **A kit gives it shape.** The soul kit supplies the folders, the vocabulary and the waking
  routine, so an agent on any harness starts its day by reading what it wrote the day before.

Read more: [git-lex](/stack/git-lex/), [kits](/stack/kits/).
