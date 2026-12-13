---
title: Why not build into a harness?
permalink: /idea/why/
summary: Because a long-lived agent will outlast the harness and the model it started on.
---
It is natural to build an agent's whole world into the harness you use: its memory in that
harness's memory files, its skills in that harness's skill format, its history in that harness's
logs. It works well until you need to move.

And <mark>you will need to move</mark>. A better model arrives from a different company. A harness changes
its rules or its price. One model is better at writing and another at code.

## What gets lost when you move

- **Memory**, when it was kept in a format only one harness reads.
- **Skills**, when they were written for one harness's skill system.
- **History**, when transcripts stay behind in the old tool.
- **The agent itself**, when its character was a prompt inside one product.

## What we wanted instead

The same agent on any substrate. It will not behave identically on two models, and it doesn't
need to. What matters is that the important things it has learned are in one place that it
<mark>carries with it</mark>: its name, its journal, its skills, its conversations, its pictures.

So we put those things underneath the harness, in a layer no harness owns.
