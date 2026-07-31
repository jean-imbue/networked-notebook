---
title: Networked Notebook
description: Roam-style networked notebook: an outliner with wiki-links and block references, a dense knowledge graph, backlink pages, and content pulled in from Slack and Google Docs as linkable nodes
thumbnail: inspiration-networked-notebook.svg
format: v1
---

# Networked Notebook

This file is the manifest for the **Networked Notebook** inspiration (slug:
`networked-notebook`). It is the one document a future agent reads to understand,
present, and adapt this inspiration. If you are an agent in a mind that was
created from this inspiration, this file is your script: read all of it, then
follow "How to adapt it" below.

## What it is

A Roam-style personal notebook for people who think by connecting ideas rather
than filing them into folders. You write in an outliner -- everything is a
nested bullet -- and you link ideas inline with `[[wiki-links]]` and reference
individual bullets with `((block references))`. Every link is bidirectional, so
each page automatically grows a **Backlinks** section (its "linked references")
showing every other place that mentions it, and a **force-directed graph** view
renders the whole web of pages and concepts so you can see clusters and bridges
at a glance. What sets it apart from a plain notes app is that outside content
is pulled in as first-class, linkable nodes: messages from **Slack** and
documents from **Google Docs** appear inline as cards you can link to like any
other note, each keeping a "view original" of the raw record and an "open in
source" jump back to the real message or doc. The result, when running, is a
single web page: a left sidebar of pages and sources, a center outliner you type
into, a backlinks panel, and a toggle to the graph -- one connected knowledge
base that spans your own notes and the conversations and docs they came from.

## How it works

The snapshot includes these paths (each is a repo-root-relative path copied
from the original mind onto a clean default-workspace-template base):

- `libs/notebook`

`libs/notebook` is the entire app: a small synchronous **Flask** web service
(`notebook.runner`) plus the bundled front-end it serves. The whole UI --
outliner, `[[wiki-link]]` rendering, `((block reference))` handling, the
backlinks / linked-references panel, the d3 force-directed graph, and the pulled-in
Slack and Google Docs cards -- lives in a single self-contained HTML asset
(`libs/notebook/src/notebook/assets/mock.html`) that the runner serves at `/`.
The service exposes just two routes today: `/` (the app) and `/health`.

At runtime it is a supervised background service like the base's `browser` and
`system_interface`. The `[program:notebook]` block in `supervisord.conf` runs
`uv run notebook` on **port 8085**, first calling
`scripts/forward_port.py --url http://localhost:8085 --name notebook` to register
the port with the workspace UI; the system_interface proxy then surfaces it as a
tab at **`/service/notebook/`** (the proxy rewrites absolute paths and installs a
scoped service worker, so the app can serve from `/` and still work behind the
prefix). The port and the on-disk data location are both env-overridable
(`NOTEBOOK_PORT`, `NOTEBOOK_DATA_DIR`, defaulting to `runtime/notebook/`) so an
editing agent can boot a throwaway instance beside the live one. The root
`pyproject.toml` registers `libs/notebook` as a uv workspace member and adds
`notebook` to the workspace dependencies.

**Current state -- this is a design prototype.** The look-and-feel is fully
built and interactive, but it is served entirely from the bundled HTML mock
driven by hardcoded sample content (the `NODES`/outline data baked into
`mock.html`). There is no persistence layer, no live editing that survives a
reload, no real link/backlink engine computing over stored content, and no live
Slack or Google Docs connection -- the pulled-in cards are sample data. Turning
those mocks into real features is the adaptation work described under "Holes".

## Prerequisites

Activation requirements: what the adopting agent must SET UP -- and must
INITIATE ITSELF during setup, before asking how to adapt -- for this
inspiration to run against the new user's own accounts/data. One line per
requirement, in this machine-readable form (greppable by `requires_`):

The prototype as shipped boots and renders with no external access at all (it
serves sample data). The requirements below apply only once the adopting agent
builds out the live Slack and Google Docs pull-in -- both integrations would call
their services through latchkey, which brokers the user's own session credentials,
so no API tokens are stored by this app:

- requires_permission: slack-api / slack-read-all (user-approved; adopting agent
  initiates this via a latchkey permission request during setup -- needed to read
  the user's Slack messages, channels, and permalinks to pull them in as nodes)
- requires_permission: google-docs-api / google-docs-read-all (user-approved;
  adopting agent initiates this via a latchkey permission request during setup --
  needed to read the user's Google Docs to pull them in as nodes)
- requires_secret: none (credentials are brokered per-request by latchkey from the
  user's own session; the app stores no tokens or API keys)

## How to adapt it

Instructions for the NEXT agent -- the one adapting this inspiration into a
new mind. This is the `use-inspiration` skill's template path; in short:

1. Read this entire file first, especially "Prerequisites" and "Holes"
   below -- Prerequisites are your SETUP agenda, Holes are your ADAPTATION
   agenda.
2. Present the inspiration to the user in plain, non-technical language: what
   it is, what it does, and what it needs from them (name the Prerequisites).
3. Ask whether they want to use the same connectors (e.g. their own Slack).
   If YES: ACTIVATE FIRST -- initiate every `requires_permission` line NOW
   via a latchkey permission request (see the `latchkey` skill; the request
   opens the approval/login flow in the minds app), wire up any
   `requires_secret` values, start the services, and get the app showing
   THE USER'S OWN DATA. Done for a data-backed app means the user can open it
   and see their own data -- NOT that a service starts or an endpoint returns
   200. Then tell them it is live and to take a look.
4. Only AFTER that (or immediately, if they chose different connectors -- the
   swap is then the first adaptation) ask: "How do you want to adapt it?"
5. Work through each hole interactively, one at a time. Translate each into
   plain language, ask for a decision only when you genuinely need one, and
   resolve the obvious ones yourself.
6. When done, append a dated entry to "Adaptation history" below (never
   rewrite earlier entries) and commit.

## Holes

This is a design prototype: the UI is real and complete, but everything behind
it is mock. Each bullet below is an adaptation gap to build out.

- **No persistence.** Pages and blocks exist only as hardcoded sample data baked
  into `mock.html`; nothing is stored and nothing survives a reload. A working
  replacement is a data store for pages and blocks (e.g. SQLite or a JSON/file
  store under `NOTEBOOK_DATA_DIR`, which the runner already resolves) plus
  server routes to read and write it, with the front-end fetching from those
  routes instead of the inline `NODES` array.
- **The outliner is read-only display.** You cannot actually type, create, nest,
  or edit bullets and have it persist. A working replacement is real editing --
  keyboard-driven bullet create/indent/outdent/reorder writing back to the store
  -- plus `[[link]]` and `((block ref))` autocomplete as you type.
- **Links, backlinks, and the graph are computed from sample data.** The
  bidirectional links, the per-page "linked references" panel, and the
  force-directed graph are all derived from the baked-in mock, not from real
  content. A working replacement computes them server-side (or on load) from the
  persisted pages/blocks so they reflect what the user has actually written.
- **Slack and Google Docs pull-in is mock.** The source cards, their "view
  original" raw records, and their "open in source" links are sample content;
  there is no live connection. A working replacement authorizes each service via
  latchkey (see Prerequisites), fetches the user's real messages/docs, stores the
  raw record durably (so re-processing needs no refetch) alongside a back-reference
  to the origin (Slack permalink / Google Doc URL), maps each into a linkable
  node, and keeps them in sync on a schedule -- rendering the raw record in its
  native form (the Slack message, the doc) behind the "view original" affordance.

## Adaptation history

Each mind that adapts this inspiration appends one dated entry below. Earlier
entries are never rewritten.
