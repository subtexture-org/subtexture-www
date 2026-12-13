---
title: "git-lex: The Soul Store"
permalink: /stack/git-lex/
repo: git-lex
description: Rust Git extension adding ontologies, pre-commit SHACL validation, and a rebuildable W3C RDF 1.2 knowledge graph to plain Markdown repositories.
---
Git is the essential heart of the Subtexture stack. While many agent systems lock a familiar's memories, prompts, artifacts, and configurations inside an opaque database, Git and plain Markdown are the most natural home a familiar can have. Language models already understand files, folders, diffs, and commit history natively — working in a Git repository feels like <mark>home</mark> to them.

By itself, though, plain Git is missing a few things a familiar needs to live in a repository for months and years without that folder turning into a messy pile of text. Git has no native way to work with ontologies, no constraint checking to catch broken links or malformed metadata before a commit lands, and no graph query layer for asking structured questions across thousands of notes.

`git-lex` is a Rust Git extension built to add those missing capabilities right on top of Git — making a plain repository structured and trustworthy enough to hold a familiar's soul, while keeping every file ordinary Markdown on disk. It also works completely on its own in any repository, even if you never run the rest of Subtexture.

## Plain Markdown in, rebuildable graph out

In a `git-lex` repository, a familiar writes ordinary Markdown prose with a few lines of YAML frontmatter at the top declaring what the document is and what other things it connects to. You never edit a database directly.

When work is saved, `git-lex` extracts those structured statements alongside the Markdown files in Git and keeps a fast local Oxigraph RDF 1.2 store synchronized through its background daemon, `gitlexd`. The Git repository remains the sole source of truth: if you ever delete the local Oxigraph folder, `git-lex` rebuilds the entire graph cleanly from the files.

Under the hood, `git-lex` uses **Tree-sitter** for parsing. Subtexture uses it on Markdown today, and because extraction sits on Tree-sitter, `git-lex` itself is expandable to parse source code or other structured text formats whenever a specialized repository needs to project more than prose into its graph.

## Ontologies and SHACL constraints at the gate

Anyone who has kept a large Markdown wiki knows how quickly frontmatter drifts when nothing checks it — typos creep into field names, required fields get skipped, and links quietly rot. When an AI writes dozens of notes a week, unvalidated Markdown degrades even faster.

`git-lex` solves this by pairing every repository's vocabulary with formal OWL ontologies and SHACL validation shapes. Whenever a familiar saves its work, `git-lex` checks the changed documents against those shapes *before* creating the Git commit. If a required property is missing, a value has the wrong type, or an identifier is malformed, the save is refused at the gate with a clear explanation of what to fix. Clean structure becomes an automatic guarantee rather than something you hope a prompt remembers.

## Things, not file paths

In most folder-based note systems, the file path *is* the address — which means moving or renaming a file breaks every link pointing to it. `git-lex` separates files from the semantic things they describe. Every document declares a stable identifier in its frontmatter, and relationships point to that identifier rather than a path on disk. A familiar (or human) can reorganize folders and rename files freely without breaking a single edge in the knowledge graph.

## Domain structure through kits and stored queries

`git-lex` itself knows nothing about familiars, journals, or image sets. Instead of hard-coding one schema into the tool, domain knowledge is packaged into composable [kits](/stack/kits/) installed into a repository.

For example, [git-lex-kit-soul](/stack/git-lex-kit-soul/) teaches a repository how to be a familiar's home (identity, daily journals, notes, pursuits, explorations, and skills), while [git-lex-kit-copia](/stack/git-lex-kit-copia/) layers visual world-building and production on top. Kits also ship saved SPARQL `Query` documents — and let familiars save new ones of their own — so recurring questions can be run by name through `git-lex` or [syrinx](/stack/syrinx/) without hand-writing raw SPARQL each time.

## Cryptographic identity anchored to the repository

Because a familiar's life lives in its soul repository, `git-lex` also serves as the identity root for the wider stack. It generates and binds the familiar's Ed25519 signing key — used both to sign Git commits and to mint the short-lived tokens and revocable service grants that [tessera](/stack/tessera/) verifies at the door of every Subtexture daemon. A familiar's identity belongs to its own repository on your disk, never to a model vendor or a cloud account.
