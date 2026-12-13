---
title: "tessera and calamus: Identity and Query Unification"
permalink: /stack/tessera/
description: The two shared Rust libraries compiled into every Subtexture daemon — tessera for Ed25519 identity and named-graph access control, and calamus for OWL 2 QL query rewriting and typed parameter binding.
---
Unlike the other entries in the stack, `tessera` and `calamus` are not daemons you install or start. They are two small, dependency-light Rust libraries compiled directly into every core Subtexture engine — [git-lex](/stack/git-lex/), [ravel](/stack/ravel/), [pan](/stack/pan/), [punctum](/stack/punctum/), [syrinx](/stack/syrinx/), and [horae](/stack/horae/) (with [copia-ui](/stack/copia-ui/) also using `tessera`).

Together they define the shared rules that turn separate single-writer programs into <mark>one coherent stack</mark>. And because Subtexture is built to be expanded, anyone writing a new Rust store or daemon to plug into the system can drop in `tessera` and `calamus` to get identical authentication, config-path discovery, and query behavior out of the box.

## Why two shared libraries matter in a decoupled stack

When half a dozen independent programs run side by side without a central database, each daemon still has to answer two questions at its front door: *who is asking (and which graphs are they allowed to see)?* and *how should this query be prepared against our ontology before Oxigraph runs it?*

If each daemon re-implemented those rules by hand, small discrepancies in token checks, parameter escaping, or IRI shortcuts would turn into security holes and broken cross-store joins. Packaging those two jobs as pure, stateless Rust crates keeps every store independent on disk while guaranteeing they enforce the exact same contract.

## tessera: identity, grants, and graph visibility

A *tessera* was the small admission token shown at the gate of an ancient theatre. In Subtexture, `git-lex` acts as the ticket booth — generating each familiar's Ed25519 signing key and signing tokens — while every daemon checks those tokens at its own door through `tessera`.

When several familiars and browser UIs share one computer, an API key or model name cannot tell a store which familiar is knocking, and a UI or background worker should never need a copy of a familiar's private key just to display a dashboard or deliver a render. `tessera` verifies Ed25519 tokens directly against the local keyring, validates revocable delegated service grants (`grant+jwt`) so tools can act safely on a familiar's behalf, and checks `private`, `shared`, and `public` named-graph permissions on every request. For standalone users running a single tool like `pan` or `git-lex` on its own, `tessera` drops cleanly into a zero-ceremony off mode — and also supplies the shared config and state path discovery used across every Subtexture daemon.

## calamus: ontology rewriting and safe query preparation

A *calamus* is a reed — the material Pan's pipes are cut from. Every store in Subtexture has its own domain ontology (`git-lex`, `pan`, `ravel`, `horae`, `punctum`) that subclasses the shared Subtexture base ontology. Without query rewriting, either every store would have to duplicate triples under base-ontology names at write time, or callers would have to write store-specific vocabularies for every question.

`calamus` solves this at read time directly on parsed SPARQL syntax trees in memory, opening no files or sockets of its own. Before Oxigraph evaluates a query, `calamus` expands OWL 2 QL class and property hierarchies (including RDF 1.2 quoted statements) in roughly twenty milliseconds even over tens of millions of triples — giving you zero-ETL federation without data duplication. At the same time, it binds typed parameters into saved `Query` objects directly on the AST (eliminating SPARQL injection or string-pasting bugs) and resolves compact cross-store addresses like `<soul/Note/day-8>` identically across every engine.

The code and full documentation live in the [tessera repository](https://github.com/subtexture-org/tessera) and the [calamus repository](https://github.com/subtexture-org/calamus).
