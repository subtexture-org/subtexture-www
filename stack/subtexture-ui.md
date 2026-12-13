---
title: "subtexture-ui: Stack Console"
permalink: /stack/subtexture-ui/
repo: subtexture-ui
description: Top-level admin and multi-store browser interface for viewing stack telemetry, browsing familiars' pan libraries, inspecting ravel memory shapes, and checking git-lex repositories.
---
You can think of `subtexture-ui` as the <mark>top-level admin view</mark> of everything happening across Subtexture — one browser window looking out over the whole squad, its stores, and its background activity.

`subtexture-ui` is currently an active work in progress. Rather than opening separate dashboards for every program, this is the single place you open when you want to check the pulse of the system or browse across stores: seeing how many captions or background jobs ran over the past few hours, flipping through which images live in which familiar's [pan](/stack/pan/) library (including fast visual culling and [punctum](/stack/punctum/) preference review), inspecting the shape of different familiars' [ravel](/stack/ravel/) memory timelines, or checking the state of [git-lex](/stack/git-lex/) repositories.

## Built to scale down as cleanly as it scales up

Because every store in Subtexture can be used à la carte, `subtexture-ui` only lights up the sections you actually run. If you are using `pan` on its own as a photo library — or running a full multi-agent squad with every store and model router active — the interface adapts quietly so a human partner can see everything the familiars see in one place.
