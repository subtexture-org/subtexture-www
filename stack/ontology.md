---
title: "Ontology-driven design"
permalink: /stack/ontology/
description: Subtexture is an ontology-driven system built on universal addressing, RDF 1.2, and OWL — extending cleanly to any domain through composable kits.
---
Subtexture is an <mark>ontology-driven</mark> system. What a journal entry, a picture, a transcript,
or a queued job *is*, and how each relates to the others, is written down in ontologies rather than
buried in program code. Because those ontologies use open W3C standards (RDF 1.2 and OWL), the
system extends to any kind of data and can be read from any programming language that speaks RDF.
It also speaks the same language as the ontologies already used across scientific research,
academia, and industry, so your familiars' data can sit alongside them and link directly to them.

## Universal addressing

Anything in Subtexture — a journal entry, a picture, a conversation, a queued job — can be pointed
to anywhere in your Markdown with one simple address inside angle brackets. Every reference across
every store uses the exact same shape.

**Inside your own store (short form):**

```
<namespace/Class/id>
```

When a familiar refers to something in its own store, it only needs the namespace, the class, and
the id:

- `<soul/Journal/day-12>` — a journal entry in [git-lex](/stack/git-lex/)
- `<pan/Image/k8f3m2a1>` — a picture in [pan](/stack/pan/)
- `<ravel/Session/9c4a12b0>` — a conversation in [ravel](/stack/ravel/)
- `<horae/Job/render-42>` — a queued job in [horae](/stack/horae/)

**Across familiars and squads (long form):**

```
<org/store/namespace/Class/id>
```

To point to something in another familiar's store — or in a different squad altogether — add the
`org/store` prefix: `<acme/nova/pan/Image/k8f3m2a1>`. Subtexture fills in the current store
automatically whenever you use the short form.

Under the hood, both forms expand into standard RDF IRIs. For example, `<pan/Image/k8f3m2a1>`
inside Nova's store and `<acme/nova/pan/Image/k8f3m2a1>` from anywhere else both become:

```
https://subtexture.org/acme/nova/pan/Image/k8f3m2a1
```

That lets [syrinx](/stack/syrinx/) and any external RDF tool join facts across completely separate
stores — while humans and familiars only ever have to read and write the short angle-bracket names.

## Layered ontologies

Subtexture's vocabularies live under `https://subtexture.org/ontology/` and stack in three layers,
from the shared foundation out to your own domain.

<figure class="diagram">
<svg viewBox="0 0 680 392" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Left-to-right namespace hierarchy: Subtexture base namespace on the left in deep blue, five component namespaces plus a custom component slot in medium-light blue in the center, and git-lex kit namespaces in airy pale blue branching off git-lex on the right">
  <defs>
    <marker id="arr-base" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#339af0"/>
    </marker>
    <marker id="arr-kit" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#74c0fc"/>
    </marker>
  </defs>
  <style>
    .sec      { font: 700 9px "SF Mono", Menlo, Consolas, monospace; fill: #6c7a89; letter-spacing: 0.1em; }
    .base-box { fill: #1b4965; stroke: #13364b; stroke-width: 1.5; }
    .base-lbl { font: 700 12px "SF Mono", Menlo, Consolas, monospace; fill: #ffffff; }
    .base-ns  { font: 600 10px "SF Mono", Menlo, Consolas, monospace; fill: #90e0ef; }
    .base-sub { font: 400 9.5px "SF Mono", Menlo, Consolas, monospace; fill: #cfe5f5; }

    .comp-box { fill: #d0ebff; stroke: #339af0; stroke-width: 1.35; }
    .comp-new { fill: #f1f8ff; stroke: #339af0; stroke-width: 1.35; stroke-dasharray: 5 3; }
    .comp-lbl { font: 700 11px "SF Mono", Menlo, Consolas, monospace; fill: #0b2545; }
    .comp-ns  { font: 600 10px "SF Mono", Menlo, Consolas, monospace; fill: #1971c2; }
    .comp-sub { font: 400 9.5px "SF Mono", Menlo, Consolas, monospace; fill: #495a6b; }

    .kit-box  { fill: #eef6fc; stroke: #74c0fc; stroke-width: 1.35; }
    .kit-new  { fill: #f8fbff; stroke: #74c0fc; stroke-width: 1.35; stroke-dasharray: 5 3; }
    .kit-lbl  { font: 700 11px "SF Mono", Menlo, Consolas, monospace; fill: #102a43; }
    .kit-ns   { font: 600 10px "SF Mono", Menlo, Consolas, monospace; fill: #228be6; }
    .kit-sub  { font: 400 9.5px "SF Mono", Menlo, Consolas, monospace; fill: #5c6f82; }
  </style>

  <!-- Column headers -->
  <text x="20" y="18" class="sec">BASE NAMESPACE</text>
  <text x="234" y="18" class="sec">COMPONENT NAMESPACES</text>
  <text x="474" y="18" class="sec">KIT NAMESPACES</text>

  <!-- Curved flows: Base -> 6 Components -->
  <path d="M 180 201 C 206 201, 206 56, 230 56" fill="none" stroke="#339af0" stroke-width="1.4" marker-end="url(#arr-base)"/>
  <path d="M 180 201 C 206 201, 206 114, 230 114" fill="none" stroke="#339af0" stroke-width="1.4" marker-end="url(#arr-base)"/>
  <path d="M 180 201 C 206 201, 206 172, 230 172" fill="none" stroke="#339af0" stroke-width="1.4" marker-end="url(#arr-base)"/>
  <path d="M 180 201 C 206 201, 206 230, 230 230" fill="none" stroke="#339af0" stroke-width="1.4" marker-end="url(#arr-base)"/>
  <path d="M 180 201 C 206 201, 206 288, 230 288" fill="none" stroke="#339af0" stroke-width="1.4" marker-end="url(#arr-base)"/>
  <path d="M 180 201 C 206 201, 206 346, 230 346" fill="none" stroke="#339af0" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-base)"/>

  <!-- Curved flows: git-lex -> 3 Kits -->
  <path d="M 414 56 C 442 56, 442 56, 470 56" fill="none" stroke="#74c0fc" stroke-width="1.4" marker-end="url(#arr-kit)"/>
  <path d="M 414 56 C 442 56, 442 114, 470 114" fill="none" stroke="#74c0fc" stroke-width="1.4" marker-end="url(#arr-kit)"/>
  <path d="M 414 56 C 442 56, 442 172, 470 172" fill="none" stroke="#74c0fc" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-kit)"/>

  <!-- Left: Subtexture Base Namespace -->
  <rect x="20" y="155" width="160" height="92" rx="10" class="base-box"/>
  <text x="100" y="179" text-anchor="middle" class="base-lbl">subtexture</text>
  <text x="100" y="195" text-anchor="middle" class="base-ns">subtexture: namespace</text>
  <text x="100" y="216" text-anchor="middle" class="base-sub">Thing · Set · Query</text>
  <text x="100" y="230" text-anchor="middle" class="base-sub">NamedGraph</text>

  <!-- Center: 5 Component Namespaces + Custom Component -->
  <rect x="234" y="32" width="180" height="48" rx="8" class="comp-box"/>
  <text x="324" y="47" text-anchor="middle" class="comp-lbl">git-lex</text>
  <text x="324" y="60" text-anchor="middle" class="comp-ns">git-lex: namespace</text>
  <text x="324" y="73" text-anchor="middle" class="comp-sub">documents &amp; commits</text>

  <rect x="234" y="90" width="180" height="48" rx="8" class="comp-box"/>
  <text x="324" y="105" text-anchor="middle" class="comp-lbl">pan</text>
  <text x="324" y="118" text-anchor="middle" class="comp-ns">pan: namespace</text>
  <text x="324" y="131" text-anchor="middle" class="comp-sub">media, sets &amp; vectors</text>

  <rect x="234" y="148" width="180" height="48" rx="8" class="comp-box"/>
  <text x="324" y="163" text-anchor="middle" class="comp-lbl">ravel</text>
  <text x="324" y="176" text-anchor="middle" class="comp-ns">ravel: namespace</text>
  <text x="324" y="189" text-anchor="middle" class="comp-sub">sessions &amp; turns</text>

  <rect x="234" y="206" width="180" height="48" rx="8" class="comp-box"/>
  <text x="324" y="221" text-anchor="middle" class="comp-lbl">horae</text>
  <text x="324" y="234" text-anchor="middle" class="comp-ns">horae: namespace</text>
  <text x="324" y="247" text-anchor="middle" class="comp-sub">jobs &amp; queues</text>

  <rect x="234" y="264" width="180" height="48" rx="8" class="comp-box"/>
  <text x="324" y="279" text-anchor="middle" class="comp-lbl">punctum</text>
  <text x="324" y="292" text-anchor="middle" class="comp-ns">punctum: namespace</text>
  <text x="324" y="305" text-anchor="middle" class="comp-sub">taste axes &amp; trials</text>

  <rect x="234" y="322" width="180" height="48" rx="8" class="comp-new"/>
  <text x="324" y="337" text-anchor="middle" class="comp-lbl">+ your custom component</text>
  <text x="324" y="350" text-anchor="middle" class="comp-ns">custom: namespace</text>
  <text x="324" y="363" text-anchor="middle" class="comp-sub">drop in your own store</text>

  <!-- Right: Kit Namespaces -->
  <rect x="474" y="32" width="186" height="48" rx="8" class="kit-box"/>
  <text x="567" y="47" text-anchor="middle" class="kit-lbl">git-lex-kit-soul</text>
  <text x="567" y="60" text-anchor="middle" class="kit-ns">soul: namespace</text>
  <text x="567" y="73" text-anchor="middle" class="kit-sub">Soul · Journal · Note · Query</text>

  <rect x="474" y="90" width="186" height="48" rx="8" class="kit-box"/>
  <text x="567" y="105" text-anchor="middle" class="kit-lbl">git-lex-kit-copia</text>
  <text x="567" y="118" text-anchor="middle" class="kit-ns">copia: namespace</text>
  <text x="567" y="131" text-anchor="middle" class="kit-sub">Being · Place · Outfit · Brief</text>

  <rect x="474" y="148" width="186" height="48" rx="8" class="kit-new"/>
  <text x="567" y="163" text-anchor="middle" class="kit-lbl">+ your own kit</text>
  <text x="567" y="176" text-anchor="middle" class="kit-ns">your-kit: namespace</text>
  <text x="567" y="189" text-anchor="middle" class="kit-sub">drop in any domain</text>
</svg>
<figcaption>The Subtexture base namespace feeds each component namespace — including any custom component you add — while domain kits extend git-lex with their own namespaces.</figcaption>
</figure>

### Subtexture base ontology

The base ontology sits at the root and defines the concepts used throughout Subtexture: universal
entities (`Thing`), collections (`Set`), saved queries (`Query`), named graphs (`NamedGraph`), and
shared properties like titles, descriptions, links, and timestamps.

### Component ontologies

Each core store — [git-lex](/stack/git-lex/), [pan](/stack/pan/), [ravel](/stack/ravel/),
[horae](/stack/horae/), and [punctum](/stack/punctum/) — has its own ontology that subclasses the
base to describe its domain. Because they all build on the same foundation, one question asked in
the base vocabulary can be answered across every store at once. The published definitions live
online at `https://subtexture.org/ontology/`.

### Domain-specific kit ontologies

If you have your own kind of data to track, a workflow to structure, or an existing system you want
to integrate with Subtexture, **kits** are how you add it. Subtexture ships with two starter kits —
[git-lex-kit-soul](/stack/git-lex-kit-soul/) for a familiar's home base and
[git-lex-kit-copia](/stack/git-lex-kit-copia/) for human–familiar collaboration — and you can write
your own for any domain.

See the [git-lex kit system](/stack/kits/) page for full information about domain-specific kits.
