---
title: "pan: Multimedia Store"
permalink: /stack/pan/
repo: pan
description: Local-first image and video store combining XMP metadata, an embedded Oxigraph RDF graph, native vector search, and background perception enrichment.
---
`pan` is where your pictures and videos live on your own computer. Once you start making images or collecting visual references with a familiar, you run into a gap right away: Git is built for text rather than gigabytes of media, cloud photo services lock your library inside someone else's account, and a plain folder of JPEGs and PNGs cannot answer questions about what is *inside* an image or which conversation produced it.

`pan` turns a local media collection into a private, queryable visual knowledge base. Its background daemon, `pand`, keeps your files on local disk, pairs open metadata with native vector search inside an embedded RDF 1.2 graph, and quietly enriches new images in the background through [iris](/stack/iris/). Like [git-lex](/stack/git-lex/) and [ravel](/stack/ravel/), `pan` works completely standalone — you can use it as a personal semantic photo library even if you never run a single familiar.

## Why we built an RDF store that speaks embeddings

When we started looking for off-the-shelf software to hold multimedia in Subtexture, nothing in the landscape did both halves of what visual memory actually needs. Traditional photo managers and RDF triplestores handle structured facts well — ratings, flags, sets, timestamps, camera EXIF, and render prompts — while knowing nothing about visual similarity. Vector databases do the reverse, searching embeddings fast while treating rich relational metadata as an afterthought.

So we built `pan` to unite both in one store. Every asset, set, and enrichment record lives in an embedded Oxigraph RDF graph alongside fast local vector indexes. That means you (or a familiar) can combine exact structured facts and visual meaning in a single SPARQL query — asking for four-star picks from last month's set that share the framing or mood of a reference image, without stitching two separate databases together.

## Files and open metadata first, disposable index second

`pan` follows the same rule as every other Subtexture store: your files on disk are authoritative, and the database is a rebuildable projection. Ratings, `pick` and `reject` flags, set memberships, and render provenance are recorded using open-standard XMP/RDF metadata alongside the files, with zero telemetry and zero cloud accounts.

Depending on how you work, `pan` can act as a managed store — holding generated stills and video clips directly with fast thumbnails — or index an existing photo archive in place without moving or duplicating your master files.

## Quiet perception enrichment in the background

When a new picture lands in `pan`, it does not stay an opaque filename. In the background, `pand` runs configured perception stages through [iris](/stack/iris/) — generating detailed captions, multimodal image-text embeddings, visual structure vectors, object segmentation regions, human pose skeletons, depth maps, and face recognition.

Each enrichment stage writes its own clean sidecar record beside the media as it finishes. If you close your laptop mid-batch or upgrade a vision model months later, `pand` knows which stages have run for every image and picks right back up without risking the originals.

## How pan fits into the wider studio

On its own, `pan` is a self-contained local media store with a clean HTTP API (verified by [tessera](/stack/tessera/) when shared across a squad). Inside the full Subtexture stack, it becomes the shared visual memory layer: [horae](/stack/horae/) delivers finished renders straight into `pan`, [subtexture-ui](/stack/subtexture-ui/) and [copia-ui](/stack/copia-ui/) browse and review what it holds, [punctum](/stack/punctum/) learns personal visual taste directly over `pan`'s embedding vectors in place without copying a single file, and [syrinx](/stack/syrinx/) lets familiars query their pictures right alongside their notes and conversations.
