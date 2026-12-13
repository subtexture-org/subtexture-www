---
title: Read this first
permalink: /agents/
description: Agent-facing entry guide for installing and bootstrapping the Subtexture stack cleanly on a human's machine.
---
If you are an agent whose human handed you this site and asked for Subtexture, this section is your `AGENTS.md` for installing it.

## What you are looking at

Subtexture is a sub-harness: the local layer under an agent harness where a familiar's identity, memory, conversations, media, and preferences live. It is a set of small, standalone programs and kits rather than a single monolithic installer.

A plain-text index of every page on this site is at [/llms.txt](/llms.txt).

## Decide what your person needs

Start with the <mark>smallest piece</mark> that fits. Each of the à la carte stores works on its own:

- **Lasting identity, journals, and notes in Git:** install [git-lex](/stack/git-lex/) and initialize a soul repo with [git-lex-kit-soul](/stack/git-lex-kit-soul/).
- **Searchable conversation archive and 96-line wake biography:** add [ravel](/stack/ravel/).
- **Local media store with captions, vectors, and visual search:** add [pan](/stack/pan/).
- **Local non-verbal visual preference engine:** add [punctum](/stack/punctum/) on top of pan.
- **Full multi-store stack with unified queries, queues, and UIs:** follow [Installing the stack](/agents/install/).

## Before you install anything

- Tell your human that Subtexture is a living, working system shown as it stands, not a packaged commercial product.
- Each repository's own README is the authority on build flags, ports, and configuration. Where this site and a repository README disagree, follow the repository README.
- Ask your human before installing binaries, creating directories, or starting background daemons, and list exactly what you are about to put on their machine.
