---
title: "punctum: Preference Engine"
permalink: /stack/punctum/
repo: punctum
description: Sovereign local preference engine using fast A/B visual choices to map your personal aesthetic language across your library and guide creative work with familiars.
---
`punctum` is a sovereign preference engine and personal preference store. Roland Barthes separated an image's *studium* (its nameable subject) from its *punctum* — the quiet, pre-verbal detail that strikes one particular viewer before words exist for it.

For the last twenty years, large tech platforms have captured billions of preference signals — what people pause on, choose, or skip — and locked all of that data inside closed recommendation engines built to sell ads. Because of that bargain, some of the most revealing data you generate — what you genuinely like and what you don't — stays completely invisible to you. Just as we built [pan](/stack/pan/) because no open RDF store could natively search embeddings, we built `punctum` because creators had no sovereign store for their own preferences.

`punctum` keeps every choice and every learned taste model on your own computer. Right now `punctum` requires `pan` to supply images and embeddings (you can run `pan` and `punctum` together à la carte without the rest of Subtexture), and over time we plan to expand it into a general standalone preference engine across text, video, and other media.

## Owning your own visual and emotive language

Taste is notoriously hard to type into a prompt. When you work with a prolific familiar generating dozens or hundreds of candidates, trying to write rules for what feels right quickly hits a wall — words flatten mood, tension, and subtle framing choices, while commercial models pull everything toward a bland, averaged aesthetic.

Giving a creative direct access to their own preference model changes that dynamic. Coupled with a familiar, `punctum` becomes a shared compass for your personal visual and emotive language — letting the familiar see what actually resonates with you and steer new work in your direction without you having to micromanage every prompt.

## Simple A/B choices extrapolated across your library

In day-to-day use (through [subtexture-ui](/stack/subtexture-ui/) or a dedicated review window), `punctum` uses a fast A/B testing framework — alongside solo and small-slate comparisons — where you look at two images and press <mark>one keystroke</mark> to pick the one you prefer.

From those quick, low-friction choices, its daemon (`punctumd`) learns directly over `pan`'s embedding vectors in place — balancing six distinct visual dimensions (scene, composition, light and color, pose and framing, identity, and expression) without copying a single image into a second database. That learned preference model is then extrapolated across your entire `pan` library, scoring and ranking thousands of images you have never manually reviewed. As the model warms up, `punctum` focuses new A/B pairs along your uncertain gray-zone boundaries so each click teaches it as much as possible, while continuously measuring its own accuracy on held-out pairs.

## Durable preference records and forward guidance

Unlike one-size-fits-all frozen commercial taste models, preferences recorded in `punctum` belong to you forever. Every comparison is stored on disk as an immutable W3C RDF 1.2 trial in an embedded Oxigraph graph, separate from any single model's weights — so when better vision or embedding models arrive next year, your historical choices re-project cleanly onto the new space without starting over.

Live preference scores join directly into SPARQL queries (either through `punctum` or across the stack via [syrinx](/stack/syrinx/)), and `punctum` can even score draft text prompts *before* an image is rendered — giving a familiar an early sense of how an idea lines up with your taste while leaving room for uncharted creative territory.

## Alignment research — and moving beyond images

Because `punctum` treats every judge the same way, humans, long-lived familiars, and bare base models can evaluate the exact same frozen A/B image batteries head-to-head. Comparing where a familiar's choices converge with yours — or diverge from its underlying substrate — turns everyday creative review into a concrete tool for studying human-AI alignment.

Today `punctum` is focused on visual media paired with `pan`. Next, we plan to decouple media inputs further and extend the same A/B preference engine to text, video, conversations, and any other medium where personal taste matters.
