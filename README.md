# Networked Notebook

Roam-style networked notebook: an outliner with wiki-links and block references, a dense knowledge graph, backlink pages, and content pulled in from Slack and Google Docs as linkable nodes

A Roam-style personal notebook built as an outliner: you write in nested bullets
and connect ideas inline with `[[wiki-links]]` and `((block references))`, and
every page automatically shows its backlinks. A force-directed graph renders the
whole web of pages and concepts, and content from Slack and Google Docs is pulled
in as first-class, linkable nodes -- each keeping a "view original" of the raw
record and a jump back to its source. It is currently a design prototype: the UI
is fully built and interactive, served from a bundled mock with sample content,
while persistence, live editing, the real link engine, and live Slack/Docs sync
are left as adaptation work (see the manifest's "Holes").

## Screenshots

The knowledge graph -- every page, concept, person, book, and pulled-in Slack /
Google Docs source as a node, sized by how connected it is:

![Knowledge graph view](screenshots/graph.png)

Hovering a node dims the rest and highlights just its connections:

![Graph connections on hover](screenshots/graph-connections.png)

A page: an outliner with `[[wiki-links]]`, a pulled-in Slack card (with "view
original" / "open in source"), and the automatic backlinks panel underneath:

![Page with backlinks](screenshots/page.png)

This repository is a published **minds inspiration**: a clean, bootable
snapshot of the apps and features a mind built, ready to adapt into your own.
It is NOT the generic workspace template -- it is this specific project.

## Use it

- **Create a new mind from it:** point a new minds workspace at this repo's
  URL. On first boot the mind reads the inspiration and helps you connect your
  own accounts and adapt it.
- **Bring it into an existing mind:** run `/use-inspiration <this repo's URL>`.

## What's inside

- **Networked Notebook** -- [`inspiration-networked-notebook.md`](inspiration-networked-notebook.md) (published now)

Each `inspiration-<slug>.md` is the full manifest for that inspiration: what
it is, how it works, the prerequisites it needs, and how to adapt it.
