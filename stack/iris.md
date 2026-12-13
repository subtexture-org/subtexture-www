---
title: "iris and arke: Model Routing and Switching"
permalink: /stack/iris/
description: Unified model endpoint (iris) and multi-instance switching perimeter (arke) decoupling the Subtexture stack from local, network, and cloud model backends.
---
In Greek myth, Iris is the rainbow and Arke is her twin — the wider outer bow of a double rainbow, touching more surface area high up in the clouds.

Just as [syrinx](/stack/syrinx/) gives Subtexture one unified address for every knowledge graph, `iris` and `arke` give the stack <mark>one unified endpoint</mark> for every model. `iris` is in charge of serving models through a clean, consistent interface; `arke` handles switching and routing across multiple local or cloud instances when one machine is no longer enough.

## iris: from perception stack to universal model door

`iris` began as a local perception service for "seeing" images — captioning pictures, extracting embeddings, finding objects and poses — which is how it got its name. As the stack grew, we realized that same decoupled boundary was the right place to put *any* model a store or familiar needs to call, whether that model runs locally on Apple Silicon, on another box down the hall, out in the cloud, or behind an OpenAI-compatible endpoint.

Models change faster than anything else in AI. By keeping `iris` strictly decoupled from [pan](/stack/pan/), [horae](/stack/horae/), [ravel](/stack/ravel/), and the familiars themselves, every caller talks to one straightforward HTTP call-and-response interface — complete with a live Swagger / OpenAPI endpoint that shows exactly what capabilities are plugged in right now. Under the hood, `iris` also separates its lightweight HTTP door from its model worker process (`irisd`), so heavy inference or model reloads never block traffic.

## Built to customize — bring whatever models fit your setup

Subtexture intentionally avoids prescribing which models you must run — in fact, **zero models are required** just to boot the core sub-harness. [git-lex](/stack/git-lex/), [ravel](/stack/ravel/), [syrinx](/stack/syrinx/), and the browser interfaces run with no local weights at all, and `iris` answers health checks cleanly even before a single model is configured.

From that zero-model floor, you scale up only as far as your hardware and workflow call for: starting with just two standard endpoints (any OpenAI-compatible vision/chat endpoint plus one multimodal embedding model) to unlock `pan` captions, semantic search, and [punctum](/stack/punctum/) preference learning on a laptop or Linux box; adding optional specialist perception heads (segmentation, whole-body pose, face/affect, depth, or entity extraction via ONNX Runtime or Apple Silicon MLX); and adding image or video generation backends whenever you want local rendering. Because the boundary is built around clean, pluggable adapters and standard HTTP endpoints, you can customize `iris` around your own mix of local weights or OpenAI-compatible servers without touching a single line of the stores that call it.

## arke: switching across instances and out into the clouds

As soon as you have one model serving something useful, you quickly discover it is even better to have two or three instances serving the same capability — a desktop GPU turning on when a batch starts, a second machine on your Tailscale network, or burst capacity rented in the cloud.

That wider outer arc is `arke`'s job. Callers keep talking to one local address while `arke` manages the switching behind it: discovering available backends as they come online, switching active servers from a single place, locking one heavy job per GPU at a time so cards do not thrash, and spreading queued generation or overflow perception across whatever local and cloud instances are awake. `arke` carries zero application or prompt logic of its own — just clean switching and fleet tracking across every backend you give it.

The code and full documentation live in the [iris repository](https://github.com/subtexture-org/iris) and the [arke repository](https://github.com/subtexture-org/arke).
