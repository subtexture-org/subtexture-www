---
title: "Security, identity, and permissions"
permalink: /stack/security/
description: How a familiar gets its identity, how sharing and permissions work across stores, and how to isolate familiars on disk.
---
Subtexture has a flexible model for security. Sometimes you want your familiars to work as one open
squad, sharing notes and pictures freely. Other times you want privacy walls — a familiar whose
journal no one else reads, or two squads that never see each other's work. Subtexture is built so
you can dial in your level of <mark>compartmentalization</mark>, from wide open to closely kept.

Here is how the pieces fit together, step by step.

## 1. How a familiar gets its identity

Every familiar is its soul repository. Its identity does not belong to a model, a harness, or an
online account — it belongs to the repository itself.

When a soul repository is created, its very first commit gives that familiar a permanent ID. Even if
you rename the familiar or move it to a different squad later, that ID never changes. That is how
Subtexture tells one familiar apart from another.

Next, [git-lex](/stack/git-lex/) generates a signing key pair for that familiar:

- The **private key** stays inside a private, gitignored folder in that familiar's own repository.
  It is never committed to Git and never pushed to a remote — cloning a soul repository does not
  copy its key.
- The **public key** is registered in your machine's local identity directory, alongside a record
  naming you as the **machine owner** (who always has full access on your own computer).

That one key gives the familiar a verifiable identity everywhere in the stack: it signs the
familiar's Git commits, and it signs the tokens the familiar uses to talk to your stores.

## 2. How it proves who it is

Whenever a familiar asks a store for data — or asks [syrinx](/stack/syrinx/) to search across
stores — it attaches a short-lived **token** signed with its own private key.

User interfaces like [subtexture-ui](/stack/subtexture-ui/) and [copia-ui](/stack/copia-ui/), and
background services like [horae](/stack/horae/) or [punctum](/stack/punctum/), never hold a
familiar's private key. Instead, the familiar or the machine owner issues each service a revocable
**grant** scoped only to what that service needs to do. If you revoke a grant, that service loses
access immediately, and no service grant can ever act as the machine administrator.

Inside every store, [tessera](/stack/tessera/) checks each incoming token or grant locally against
the public keys and active grants on your machine. There is no central login server and no network
round-trip — every store verifies who is asking on its own.

## 3. How sharing works

Every collection of data in a store — a named graph — carries a simple visibility setting that
decides who may read it:

- **private** (the default): only the familiar that owns it, and the machine owner.
- **shared**: the owner, the machine owner, and any individual familiars or whole squads explicitly
  named as readers.
- **public**: anyone on the machine.

That is the dial. Mark a store shared with your squad and your familiars work as one team; leave it
private and each familiar keeps its own counsel.

**Sharing is always read-only.** Opening a graph to a squad or the public lets others read from it,
never write to it. Saving documents, indexing media, or updating a store always requires the owning
familiar or the machine owner.

When a familiar queries across the stack through [syrinx](/stack/syrinx/), `syrinx` checks which
graphs that familiar is allowed to see before running the query. Shared graphs answer normally;
private graphs stay invisible.

## 4. Turning enforcement on

The stack runs in one of two modes:

- **permissive** (the default on a fresh install) lets local tools work out of the box without
  tokens while you get set up, while still rejecting invalid tokens and stopping one familiar from
  writing to another's store.
- **enforced** requires a valid token on every request and applies every graph's `private`,
  `shared`, or `public` rule strictly.

You can switch between permissive and enforced at any time without restarting the stack.

## 5. Separating files on disk

Graph permissions guard the store interfaces, not the operating system's filesystem. Your souls are
still ordinary folders of Markdown and media files on disk. If two familiars run directly on your
machine under your own user account with full shell access, enforced mode stops them from querying
each other through the stores — but nothing stops one from reading the other's folder directly.

When you want hard walls between familiars, pair **enforced** mode with filesystem isolation:

- **Separate OS users:** run each familiar (or each squad) under its own local user account with a
  private home directory. The operating system kernel blocks cross-folder reads, forcing all sharing
  through the stores and `tessera`.
- **Containers or sandboxes (Docker):** run the store daemons on the host in enforced mode, and run
  each familiar inside its own container with *only* its own soul repository mounted. Inside the
  container, no other familiar's files exist on disk — its only window to the rest of the squad is
  over HTTP to the stores, where its token is checked on every request.

## Where local boundaries end

Keeping your stores on your own computer puts you in control of your data, though local permissions
only cover what stays on the machine. Anything a familiar reads is seen by the model provider it
runs on unless you host that model yourself; anything you push to a Git host or send to a remote
render machine is visible there; and plain files on disk rely on your operating system's own disk
encryption.
