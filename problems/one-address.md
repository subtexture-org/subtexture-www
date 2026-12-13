---
title: One question, many stores
permalink: /problems/one-address/
summary: An agent's data lives in several stores. Asking about it should not mean knowing all of them.
---
## The problem

Writing is in one store, conversations in another, media in a third. Each has its own program
and its own address. A question such as "which pictures came from this conversation?" crosses
all of them.

## Our answer

- **syrinx is <mark>one address</mark>** that answers questions about one agent across all its stores. It
  only reads, and it keeps no copy of the data.
- **calamus prepares each query**, so that the stores agree on what a name means.
- **tessera checks the caller** at every store.

Read more: [syrinx](/stack/syrinx/), [calamus](/stack/calamus/), [tessera](/stack/tessera/).
