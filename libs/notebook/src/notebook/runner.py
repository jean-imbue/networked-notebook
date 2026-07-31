"""Roam-style networked notebook: outliner notes with wiki-links, block references, daily notes, backlinks, and a graph, plus content pulled in from Slack, Google Docs, and Notion.

Services run from /mngr/code (the repo root). Conventions:

- Persistent state (anything written and read across runs -- cursors,
  caches, snapshots, user records): read and write it under ``DATA_DIR``
  (defined below), never a hardcoded ``runtime/notebook/`` at the call
  site. ``DATA_DIR`` defaults to ``runtime/notebook/`` but honors the
  ``NOTEBOOK_DATA_DIR`` env var, so an editing agent can point a throwaway
  instance at a *copy* of the data instead of the live store (see the
  update-service skill). Do NOT use ``Path(__file__)``-based paths for
  state -- the bug to avoid is one process writing to
  ``/mngr/code/runtime/...`` while another reads from
  ``/mngr/code/libs/<pkg>/runtime/...``.
- Static assets shipped alongside this file (templates, default
  configs, bundled JSON): ``Path(__file__).parent / "assets/..."`` is
  fine and is the right pattern.
- Listen port: bind ``PORT`` (defined below), which defaults to this
  service's assigned port but honors the ``NOTEBOOK_PORT`` env var, so
  an editing agent can boot a throwaway instance on a *spare* port
  alongside the live one (see the update-service skill). Never hardcode
  the port at the ``run_simple`` call.

This is a synchronous Flask app served by the threaded Werkzeug server.
The system_interface proxy at ``/service/notebook/`` rewrites absolute
paths in served HTML and installs a scoped service worker that prepends
the prefix to the page's own fetches, so the app can serve at ``/`` and
still work behind the proxy. Use ``flask_sock`` if you need WebSockets.
"""

import os
from pathlib import Path

from flask import Flask, Response
from werkzeug.serving import run_simple

# Persistent state for this service lives under DATA_DIR. It defaults to
# ``runtime/notebook/`` but is overridable via the ``NOTEBOOK_DATA_DIR`` env var so a
# throwaway instance can run against a *copy* of the data while editing --
# see the update-service skill. Always read/write state through DATA_DIR;
# never hardcode ``runtime/notebook/`` at a call site, or the override is
# bypassed. A writing call site should ``DATA_DIR.mkdir(parents=True,
# exist_ok=True)`` before writing.
DATA_DIR = Path(os.environ.get("NOTEBOOK_DATA_DIR", "runtime/notebook"))

# Listen port. Defaults to this service's assigned port but is overridable via
# the ``NOTEBOOK_PORT`` env var so an editing agent can boot a throwaway
# instance on a spare port next to the live one (see the update-service skill).
# Never hardcode the port at the ``run_simple`` call, or the override is bypassed.
PORT = int(os.environ.get("NOTEBOOK_PORT", "8085"))

app = Flask("notebook", static_folder=None)


# Throwaway preview mock used to confirm the look-and-feel before the real
# routes are built. Served statically from the bundled asset.
MOCK_HTML = (Path(__file__).parent / "assets" / "mock.html").read_text(encoding="utf-8")


@app.route("/")
def index() -> Response:
    return Response(MOCK_HTML, mimetype="text/html")


@app.route("/health")
def health() -> Response:
    return Response('{"status": "ok"}', mimetype="application/json")


def main() -> None:
    run_simple(
        "127.0.0.1", PORT, app, threaded=True, use_reloader=False, use_debugger=False
    )


if __name__ == "__main__":
    main()
