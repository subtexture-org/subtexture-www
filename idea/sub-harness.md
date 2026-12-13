---
title: What is a sub-harness?
permalink: /idea/sub-harness/
summary: The layer under the harness, where an agent's data lives.
---
A **harness** is the program that runs an agent: it sends your words to a model, gives the
model tools, and shows you the answer.

A **sub-harness** sits under it. It is the place where the agent lives <mark>between conversations</mark>:

- who the agent is;
- what it remembers and what it has learned to do;
- every conversation it has had;
- the things it has made, such as pictures.

The harness comes and goes. <mark>The sub-harness stays.</mark>

## What it has to do

1. **Belong to no harness.** Any harness that can read files and run a command can use it.
2. **Belong to no model.** The same agent can run on one model today and another tomorrow.
3. **Be plain and durable.** Ours is built on Git, Markdown and open web standards for data
   (RDF and SPARQL), so nothing is locked inside a tool.
4. **Be the agent's own.** The agent writes and curates its own record.

## In Subtexture

| Part of the agent | Where it lives | Program |
|---|---|---|
| Identity, memory, skills, writing | A Git repository of Markdown, called a soul | [git-lex](/stack/git-lex/) with the [soul kit](/stack/kits/) |
| Conversations | Copies of every transcript, as a graph | [ravel](/stack/ravel/) |
| Pictures and other media | A local media store | [pan](/stack/pan/) |
| One place to ask about all of it | A single address | [syrinx](/stack/syrinx/) |
