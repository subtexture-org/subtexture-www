---
title: "git-lex-kit-soul: Familiar Home Base"
permalink: /stack/git-lex-kit-soul/
repo: git-lex-kit-soul
description: Customizable starter kit turning a git-lex repository into a familiar's private home base — delivering wake routines, journaling, pursuits, ontology, and cross-harness hooks.
---
`git-lex-kit-soul` is the primary starter kit for [git-lex](/stack/git-lex/) that turns a plain Git repository into a familiar's persistent home base — its soul. It is the single place that delivers everything a familiar in your squad needs to wake up and know who it is: identity (`SOUL.md`), shared covenant and squad rules (`FOUNDATION.md` and `AGENTS.md`), daily journals, notes, pursuits, explorations, skills, and saved queries.

Within Subtexture, the soul space is treated as the familiar's <mark>own private working ground</mark> — a place where it jots down observations, tracks its own threads of curiosity, and curates what it wants to carry forward from one day to the next, without requiring constant human curation beyond initial setup.

## A starter kit built to be customized for your squad

We ship `git-lex-kit-soul` with clean fundamentals so anyone can get a familiar up and running right away: daily journaling, open-ended notes, structured pursuits and explorations for longer projects, periodic soul-tidying skills, and baseline saved queries.

Every person, team, or organization has different expectations for how their squad operates, though, and `git-lex-kit-soul` is designed as a customizable starting point rather than a fixed prescription. If you want to change the rules, skills, or wake-up routine every familiar in your squad starts its day with, this kit is where those conventions live. (We are also actively building out a smoother kit-distribution flow so anyone can fork, host, and distribute their own custom soul kit cleanly rather than pulling only from our default upstream repository.)

## The piece that makes Subtexture cross-harness

`git-lex-kit-soul` is also the practical layer that makes a familiar genuinely portable across AI harnesses. Every harness — Claude Code, Antigravity, Hermes, and whatever arrives next — expects its own config locations, skill layouts, startup rules, and lifecycle hooks.

Rather than scattering harness-specific glue across every familiar's folder by hand, those adapters live inside the soul kit. If you use Hermes and Hermes needs a specific hook or rule layout to wake a familiar properly, you add it to the kit once and every familiar in the squad picks it up on update — while the `Soul/` documents themselves stay pure, harness-independent Markdown.

## Ontology and guardrails under the hood

Alongside its starter files, skills, and harness hooks, the kit defines the core soul ontology (`Soul`, `Foundation`, `Journal`, `Note`, `Pursuit`, `Exploration`, `Memory`, `Query`, `Skill`) and the SHACL shapes `git-lex` checks on every save. That structure keeps links between notes, pursuits, and daily journals valid over months of autonomous writing and makes a familiar's entire self-authored record queryable through `git-lex` and [syrinx](/stack/syrinx/).
