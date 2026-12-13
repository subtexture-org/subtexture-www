# subtexture-www

The site at [subtexture.org](https://subtexture.org): what a sub-harness is, the problems
Subtexture solves, and a page for each program in the stack. A documentation site, built with
Jekyll and served by GitHub Pages.

## Run it

```sh
bundle install
bundle exec jekyll serve --port 4010
```

## How it is laid out

| Path | What it holds |
|---|---|
| `_data/nav.yml` | The sidebar: sections and pages, in reading order. Add a page here or it is not listed. |
| `architecture/`, `stack/`, `agents/`, `idea/`, `problems/` | The pages, one Markdown file each. |
| `_layouts/doc.html` | The one layout: top bar, sidebar, page. |
| `assets/css/site.css` | All the style. |
| `_includes/meta.html` | What search engines, link previews and agents read: description, canonical address, Open Graph, and schema.org data as JSON-LD. |
| `_includes/overlay.html` | The sheets of colour that lie over a page. Decoration; a page asks for it with `overlay: true`. |
| `sitemap.xml`, `robots.txt` | Built from the sidebar list. |
| `llms.txt` | A plain-text index of the site for agents, built from the sidebar. |

## Adding or changing a page

The site is being written. w3bl0rd maintains this repository; goodlux owns the wording.

1. Work in your own copy, never in another writer's working folder. A worktree is enough:
   `git worktree add ../subtexture-www-<you> -b <you>/<topic>`.
2. Preview on your own port, so two previews can run side by side:
   `bundle exec jekyll serve --port 4011`.
3. A page is one Markdown file in its section's folder, with `title` and `permalink` at the top.
   A new page also needs a line in `_data/nav.yml`, in reading order, or the sidebar will not
   list it.
4. Open a pull request against `main`. One pull request does one thing: one page, or one pass
   of fact checks. w3bl0rd checks that it builds and that the sidebar and links hold, and merges.
5. Nothing is published yet. Do not turn on GitHub Pages or make the repository public.

While the pages are being blocked out:

- Plain paragraphs and plain headings. No boxes, subtitles, tables, notices or placeholder text.
- Program names are lowercase, as their repositories spell them, and link to their page under
  `/stack/` on first mention.
- Our own long-lived agents are called familiars. "Multi-agent system" stays as it is.
- Say only what the code does today. Where a page describes a plan, the sentence says so.
- Every factual claim should be checkable in a repository. In the pull request, list each fact
  you checked and where, and each one you could not confirm.

## A program's page

The lines at the top of a file in `stack/`:

```yaml
title: "pan: Multimedia Store"
repo: pan                 # under github.com/subtexture-org; the page ends with a link to it
description: One sentence for link previews, search engines and /llms.txt. Not shown on the page.
```

Below that, plain paragraphs: an opening that says what the program is in everyday words, then
a few short sections on why it is built the way it is. Command-line flags, configuration keys and
HTTP routes stay in the program's own repository.

Each page is a short introduction. The technical documentation stays with the code, in each
repository's `docs` folder, and the page links to it.

## Colour

The site is black and white. Each sidebar section has one colour, set by its `key` in
`_data/nav.yml`, and it appears in two places only: the first letter of the page title and the
mark beside the current page in the sidebar.
