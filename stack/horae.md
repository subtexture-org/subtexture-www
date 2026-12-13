---
title: "horae: Async Process Queue"
permalink: /stack/horae/
repo: horae
description: Squad-wide asynchronous process queue that consolidates shared GPU and model resources so familiars can fire long-running jobs and collect finished artifacts later.
---
In the middle of a conversation, a familiar often wants to run something that takes minutes rather than milliseconds. If the familiar had to block and wait every time a heavy job ran, the flow of work with a human partner would grind to a halt.

`horae` is the stack's asynchronous process queue. A familiar hands `horae` a request, <mark>moves straight on</mark> to the next thing, and collects the finished work once it lands. Today we use `horae` primarily for queuing still-image and video generation, while the architecture is built for any long-running background task that produces an artifact.

## One queue consolidating shared resources for the whole squad

`horae` is not a single-agent helper — its background daemon, `horaed`, serves the entire multi-agent squad on a machine. Heavy compute like local Apple Silicon perception or GPU render servers (routed through [iris and arke](/stack/iris/)) is a shared, finite resource. If half a dozen prolific familiars all hammered a render server at the exact same moment, jobs would time out or thrash memory.

By sitting between the squad and the heavy backends, `horae` consolidates shared compute cleanly. Every familiar can submit bursts of work whenever inspiration strikes, and `horaed` paces those jobs across the available hardware while keeping each familiar's queue, status, and history isolated to its own folder.

## Durable file receipts — even when servers are offline

Like every other component in Subtexture, `horae` treats plain files on disk as the source of truth. Each queued request starts life as a JSON file inside the familiar's `.horae/files/` folder — a permanent receipt that is never deleted — and is projected at startup into an in-memory RDF graph so a familiar can query its running, queued, or finished jobs over SPARQL through `horae` or [syrinx](/stack/syrinx/).

Because requests are written to disk first, a familiar (usually through `coquette`, shipped with [copia-ui](/stack/copia-ui/)) can enqueue work even if `horaed` or an upstream render box happens to be offline. Nothing is lost; when the daemon and model server come back up, `horaed` picks up the waiting files and runs them in order. Queued items that have not started yet can also be cancelled cleanly.

## From prompt to delivered media

For visual generation today, `horae` manages the whole handoff from request to stored asset. It dispatches still-image renders and 12-second image-to-video jobs (pulling the starting frame by ID from [pan](/stack/pan/) when a clip builds on an existing picture), holds finished files safely in a local spool until `pan` confirms receipt, and links every delivered image or clip back to its source asset and queue record.

## Delivering work on a familiar's behalf

Because queued jobs finish minutes or hours after a familiar moves on (or even after its terminal session closes), `horaed` holds the caller's verified [tessera](/stack/tessera/) token alongside each unfinished item and uses it to deliver the finished media straight into that familiar's [pan](/stack/pan/) store under the right identity — never mixing queues or deliveries across the squad. While today's pipelines focus on image renders and video clips, the same durable queue-and-delivery contract is built to expand to any asynchronous background job that produces an artifact.
