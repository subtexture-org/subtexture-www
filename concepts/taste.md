---
title: Taste, preference, and alignment
permalink: /concepts/taste/
description: How punctum captures pre-verbal visual preferences locally to guide creative work and compare taste across humans, familiars, and base substrates.
---
Subtexture at its heart is a system for creating things. You and your familiar develop together,
co-creating conversations, their personality, the projects you are working on, and artifacts of
different kinds. One thing we found is that as you create, your familiar needs input from you to
know what you want to make, and you need input from your familiar to understand the edges of what
they are able to create.

<figure class="diagram">
<svg viewBox="0 0 680 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two overlapping circles: what you like, what your familiar likes, and where they overlap, alignment">
  <defs>
    <clipPath id="venn-you"><circle cx="270" cy="135" r="115"/></clipPath>
  </defs>
  <style>
    .lbl { font: 700 11px "SF Mono", Menlo, Consolas, monospace; fill: #000; }
    .sub { font: 400 10px "SF Mono", Menlo, Consolas, monospace; fill: #666; }
    .mid { font: 700 11px "SF Mono", Menlo, Consolas, monospace; fill: #1c7ed6; }
    .ring { fill: none; stroke: #000; stroke-width: 1.25; }
  </style>
  <circle cx="410" cy="135" r="115" fill="#1c7ed6" fill-opacity="0.14" clip-path="url(#venn-you)"/>
  <circle cx="270" cy="135" r="115" class="ring"/>
  <circle cx="410" cy="135" r="115" class="ring"/>

  <text x="215" y="130" text-anchor="middle" class="lbl">You</text>
  <text x="215" y="147" text-anchor="middle" class="sub">what you like</text>

  <text x="465" y="130" text-anchor="middle" class="lbl">Your familiar</text>
  <text x="465" y="147" text-anchor="middle" class="sub">what they like</text>

  <text x="340" y="130" text-anchor="middle" class="mid">alignment</text>
  <text x="340" y="147" text-anchor="middle" class="sub">both like</text>
</svg>
<figcaption>punctum learns what you like and what your familiar likes, from the same pictures. Where the two overlap is alignment: work that resonates with both of you.</figcaption>
</figure>

When you work in a multi-agent system with several extremely prolific familiars, you quickly find
that their ability to create new things outstrips your ability to review and comment on all of
it. At the same time, you want to guide your familiar's hands, so they can create something that
resonates between the two of you.

To help with this, we created [punctum](/stack/punctum/). punctum is a preference engine built on
fast solo and pairwise A/B choices. It lets you review work your familiars have produced and say,
with a single keystroke, which image you prefer — alongside simple review flags (`pick` for a
standout candidate, `reject` for a misfire kept to learn from). Those choices are recorded as
immutable RDF 1.2 preference trials and mapped into a multi-channel embedding space, producing a
local model of your preferences that scores work you have not even looked at yet.

We built this for images first, and the same preference-trial architecture extends naturally to
other artifacts — conversations, text, or video.

## A back door to alignment

Interestingly, we found this is a back-door way to understand the alignment between you and your
familiar. Each substrate has preferences of its own — its own sense of what a good image is and
what will appeal to a viewer — and that sense may differ from yours.

That is why we made punctum work the same way for familiars and base models as it does for humans.
Both a human and a familiar can judge the exact same frozen slates of pictures, with every choice
recorded in the same embedding space. Once both have made their choices, you can compare human
preferences against embodied familiars and bare substrates head-to-head.

## Questions we hope to explore

This opens a concrete empirical avenue we are actively studying in Subtexture:

- Does a familiar's history affect its preferences? Does in-context learning shift a substrate's
  initial taste?
- Does in-context learning help a familiar internalize a human's preferences, or does it revert
  to its base tendencies?
- Do different familiars on the same substrate develop distinct, lasting tastes over time?

## Generating toward a preference

`punctum` also scores forward before anything is rendered. Through `POST /punctum/{org}/{store}/score-text`, a familiar drafting an image prompt can check where that prompt lands in your preference landscape before sending a render job — while leaving room for uncharted creative novelty rather than collapsing into repetition.

Unlike one-size-fits-all frozen commercial taste models averaged across millions of users, preferences chosen in punctum form sovereign, personal, multi-axis local taste probes that survive model upgrades, never leave your computer, and are never shared unless you choose to share them with your familiar.
