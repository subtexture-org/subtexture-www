---
title: Who is this agent?
permalink: /problems/identity/
summary: An agent needs an identity that does not belong to a model, a harness or an account.
---
## The problem

When several agents share one machine, every program has to know which agent is asking. An API
key names an account, not an agent. A model name names a model. Neither survives a move to
another harness.

## Our answer

- **<mark>An agent is its repository.</mark>** Each agent has a Git repository, its soul. The repository's
  first commit is where the agent began, and that is what identifies it.
- **git-lex issues the keys.** It binds a signing key to the agent and signs the tokens the
  agent presents.
- **tessera checks them.** Every program in the stack that serves data uses tessera to check
  who is asking and whether they may read or write.

Read more: [git-lex](/stack/git-lex/), [tessera](/stack/tessera/).
