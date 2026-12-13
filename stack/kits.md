---
title: git-lex kit system
permalink: /stack/kits/
description: How composable git-lex kits bundle content, harness hooks, and OWL/SHACL ontologies to teach a plain repository any domain.
---
[git-lex](/stack/git-lex/) on its own knows nothing about familiars, journals, or image sets. It is a general-purpose, Git-backed Markdown store with an RDF and SPARQL projection. A <mark>kit</mark> is what teaches a `git-lex` repository one subject.

## Why kits exist

Rather than hard-coding one schema or one workflow into `git-lex`, domain knowledge lives in separate, versioned kit repositories that can be installed, updated, layered together, or replaced. A repository starts plain and gains structure only for the domains it actually uses.

## What a kit brings

Every kit packages three things into a repository under `.lex/kit/`:

- **Content.** Starter directories, template files, skills, and saved SPARQL queries so a familiar or human has working conventions from the first commit.
- **Hooks.** Harness integrations and lifecycle hooks that wire the kit's routines into whatever agent harness is running.
- **Ontology.** OWL classes and properties plus SHACL shapes that define the vocabulary for YAML frontmatter and validate every document before it is committed.

## Composing and writing your own

Kits are meant to stack and to be customized. A familiar's home starts with the base soul kit and can add domain kits alongside it without colliding, because each kit owns its own namespace, folders, and ontology files. When a workflow needs something new, you can fork an existing kit or write a new one from scratch — see the [kit authoring guide](https://github.com/subtexture-org/git-lex/blob/main/docs/kit-development/kit-authoring.md) in the `git-lex` documentation for the full specification.

## Available kits

- [git-lex-kit-soul](/stack/git-lex-kit-soul/) — turns a repository into a familiar's home, with identity, daily journals, notes, pursuits, explorations, skills, and saved queries.
- [git-lex-kit-copia](/stack/git-lex-kit-copia/) — adds visual production vocabulary and skills for beings, places, outfits, scenarios, briefs, shotlists, and visual review notes.
