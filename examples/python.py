"""Tools Directory API: list the tools, then run one.

Python 3.8+, standard library only. No key and no signup.
Run: python python.py
Docs: https://directory.milunir.com/docs/
"""

import json
import os
import urllib.error
import urllib.request

API = os.environ.get("API_BASE", "https://api.tools-directory.workers.dev")
HEADERS = {"Accept": "application/json", "User-Agent": "tools-directory-example/1.0"}


def call(path, body=None):
    """GET when body is None, otherwise POST it as JSON. Returns (json, headers)."""
    data = None
    headers = dict(HEADERS)
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(API + path, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as res:
            return json.load(res), res.headers
    except urllib.error.HTTPError as err:
        # Errors still carry a JSON body: {"ok": false, "error": {...}}
        return json.load(err), err.headers


# 1. List the tools.
tools, _ = call("/v1/tools")
print(f"{len(tools['tools'])} tools:")
for tool in tools["tools"]:
    print(f"- {tool['slug']}: {tool['name']} ({tool['url']})")

# 2. Run one tool.
out, headers = call(
    "/v1/tools/case-converter",
    {"inputs": {"text": "the lord of the rings", "case_style": "title"}},
)
if not out["ok"]:
    raise SystemExit(f"{out['error']['code']}: {out['error']['message']}")

print("\nResult:", out["result"]["stats"]["primary"]["display"])
print("Requests left this minute:", headers.get("X-RateLimit-Remaining"))
