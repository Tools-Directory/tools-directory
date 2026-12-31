<div align="center">

<a href="https://directory.milunir.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="Tools Directory" width="340">
  </picture>
</a>

<h3>Free everyday tools as a JSON API and a remote MCP server</h3>

<p>Run text, developer, math and conversion tools from your code or your AI agent.<br>
Same code as the web pages, so the API and the page always agree. <b>No key. No signup.</b></p>

[![MCP server](https://img.shields.io/badge/MCP-remote%20server-6E56CF?style=flat-square)](#connect-an-ai-agent-mcp)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-6BA539?style=flat-square&logo=openapiinitiative&logoColor=white)](openapi.json)
[![No API key](https://img.shields.io/badge/API%20key-not%20needed-2EA44F?style=flat-square)](#quick-start)
[![Tools](https://img.shields.io/badge/tools-88%20live-0A7CFF?style=flat-square)](#tools)
[![CORS](https://img.shields.io/badge/CORS-open-555?style=flat-square)](#endpoints)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

<p>
  <a href="https://directory.milunir.com/"><b>Website</b></a> &nbsp;·&nbsp;
  <a href="https://directory.milunir.com/docs/"><b>Docs</b></a> &nbsp;·&nbsp;
  <a href="https://directory.milunir.com/docs/api-reference/"><b>API reference</b></a> &nbsp;·&nbsp;
  <a href="https://directory.milunir.com/docs/mcp-setup/"><b>MCP setup</b></a> &nbsp;·&nbsp;
  <a href="https://directory.milunir.com/tools/"><b>All tools</b></a>
</p>

<a href="https://cursor.com/en/install-mcp?name=tools-directory&config=eyJ1cmwiOiJodHRwczovL2FwaS50b29scy1kaXJlY3Rvcnkud29ya2Vycy5kZXYvbWNwIn0%3D"><img src="https://cursor.com/deeplink/mcp-install-dark.svg" alt="Add to Cursor" height="32"></a>
&nbsp;
<a href="https://insiders.vscode.dev/redirect/mcp/install?name=tools-directory&config=%7B%22name%22%3A%22tools-directory%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.tools-directory.workers.dev%2Fmcp%22%7D"><img src="https://img.shields.io/badge/VS_Code-Install_MCP_server-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="Install in VS Code" height="32"></a>

</div>

<br>

```bash
curl -X POST https://api.tools-directory.workers.dev/v1/tools/case-converter \
  -H 'Content-Type: application/json' \
  -d '{"inputs":{"text":"the lord of the rings","case_style":"title"}}'
# → "The Lord of the Rings"
```

---

## Contents

- [Why use it](#why-use-it)
- [Quick start](#quick-start)
- [Connect an AI agent (MCP)](#connect-an-ai-agent-mcp)
- [Tools](#tools)
- [Endpoints](#endpoints)
- [Limits and errors](#limits-and-errors)
- [Data feeds and attribution](#data-feeds-and-attribution)
- [Examples](#examples)
- [FAQ](#faq)
- [License](#license)

## Why use it

| | |
| --- | --- |
| **Zero setup** | No key, no account, no SDK. One HTTPS call. |
| **Same answer as the page** | Each call runs the exact code behind the tool's web page. |
| **Agent ready** | A remote MCP server: one MCP tool per site tool, with typed inputs. |
| **Typed inputs** | Every tool publishes a JSON Schema with types, limits and defaults. |
| **Always current** | New tools appear in the API and the MCP server on the day they are published. |
| **Works anywhere** | Open CORS (`Access-Control-Allow-Origin: *`), so it works from a web page too. |

## Quick start

**1. List the tools**

```bash
curl https://api.tools-directory.workers.dev/v1/tools
```

**2. Read one tool's inputs** (a JSON Schema)

```bash
curl https://api.tools-directory.workers.dev/v1/tools/case-converter
```

**3. Run it**

```bash
curl -X POST https://api.tools-directory.workers.dev/v1/tools/case-converter \
  -H 'Content-Type: application/json' \
  -d '{"inputs":{"text":"the lord of the rings","case_style":"title"}}'
```

The main answer is in `result.stats.primary.display`: **The Lord of the Rings**. It is the same tool as the [Case Converter](https://directory.milunir.com/text-tools/text-formatting/case-converter/) page.

<details>
<summary><b>JavaScript</b></summary>

```js
const res = await fetch("https://api.tools-directory.workers.dev/v1/tools/case-converter", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ inputs: { text: "the lord of the rings", case_style: "title" } }),
});
const { result } = await res.json();
console.log(result.stats.primary.display); // The Lord of the Rings
```

</details>

<details>
<summary><b>Python</b></summary>

```python
import json, urllib.request

req = urllib.request.Request(
    "https://api.tools-directory.workers.dev/v1/tools/case-converter",
    data=json.dumps({"inputs": {"text": "the lord of the rings", "case_style": "title"}}).encode(),
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(req) as r:
    print(json.load(r)["result"]["stats"]["primary"]["display"])  # The Lord of the Rings
```

</details>

## Connect an AI agent (MCP)

A remote MCP server over streamable HTTP. No key, no install.

```text
https://api.tools-directory.workers.dev/mcp
```

<details open>
<summary><b>Claude Code</b></summary>

```bash
claude mcp add --transport http tools-directory https://api.tools-directory.workers.dev/mcp
```

</details>

<details>
<summary><b>Claude (web or desktop)</b></summary>

Open **Settings → Connectors → Add custom connector** and paste the address above.

If your Claude Desktop setup only reads `claude_desktop_config.json`, use [`mcp/claude_desktop_config.json`](mcp/claude_desktop_config.json). It bridges with the community `mcp-remote` package and needs Node.

</details>

<details>
<summary><b>Cursor</b></summary>

Click **Add to Cursor** above, or add this to `~/.cursor/mcp.json` ([file](mcp/cursor-mcp.json)):

```json
{
  "mcpServers": {
    "tools-directory": { "url": "https://api.tools-directory.workers.dev/mcp" }
  }
}
```

</details>

<details>
<summary><b>VS Code</b></summary>

Click **Install in VS Code** above, or add this to `.vscode/mcp.json` ([file](mcp/vscode-mcp.json)):

```json
{
  "servers": {
    "tools-directory": { "type": "http", "url": "https://api.tools-directory.workers.dev/mcp" }
  }
}
```

</details>

<details>
<summary><b>ChatGPT</b></summary>

Where your plan allows custom connectors (developer mode), add a connector with the address above and no authentication.

</details>

<details>
<summary><b>What the agent sees</b></summary>

- One MCP tool per site tool. The name is the slug with underscores: `case-converter` becomes `case_converter`.
- Each description ends with the tool's web page, so the agent can send the user there.
- Results come as text plus `structuredContent` with the same `stats` as the JSON API.
- Methods: `initialize`, `ping`, `tools/list`, `tools/call`. One message per request.
- Discovery file: [`/.well-known/mcp.json`](https://directory.milunir.com/.well-known/mcp.json). Registry entry: [`mcp/server.json`](mcp/server.json).

</details>

## Tools

<!-- tool-count:start -->
**88 tools** are live today, in 7 categories, with new ones added every day.
<!-- tool-count:end -->

The table below lists each category. The full list, with every tool and its slug, is in **[TOOLS.md](TOOLS.md)**. Both refresh every day. The newest list is always [`GET /v1/tools`](https://api.tools-directory.workers.dev/v1/tools).

<!-- tool-table:start -->
| Category | Tools | A few to try |
| --- | ---: | --- |
| [Developer Tools](https://directory.milunir.com/developer-tools/) | 20 | [Base64 and Base-N Encoder and Decoder](https://directory.milunir.com/developer-tools/encoders-decoders/base64-and-base-n-encoder-and-decoder/), [Credit Card Validator](https://directory.milunir.com/developer-tools/generators-validators/credit-card-validator/), [CSS Flexbox Generator](https://directory.milunir.com/developer-tools/css-generators/css-flexbox-generator/) |
| [Text Tools](https://directory.milunir.com/text-tools/) | 18 | [ASCII Art Generator](https://directory.milunir.com/text-tools/fancy-text/ascii-art-generator/), [Case Converter](https://directory.milunir.com/text-tools/text-formatting/case-converter/), [Duplicate Remover](https://directory.milunir.com/text-tools/text-formatting/duplicate-remover/) |
| [Math Calculators](https://directory.milunir.com/math-calculators/) | 17 | [Area and Perimeter Calculator](https://directory.milunir.com/math-calculators/geometry/area-and-perimeter-calculator/), [Binomial Theorem and Pascal Triangle](https://directory.milunir.com/math-calculators/number-tools/binomial-theorem-and-pascal-triangle/), [Distance and Midpoint Calculator](https://directory.milunir.com/math-calculators/geometry/distance-and-midpoint-calculator/) |
| [Date Time Tools](https://directory.milunir.com/date-time-tools/) | 12 | [Age Calculator](https://directory.milunir.com/date-time-tools/date-calculators/age-calculator/), [Business Days Calculator](https://directory.milunir.com/date-time-tools/date-calculators/business-days-calculator/), [Calendar Converter (Hijri, Gregorian, Julian, Hebrew)](https://directory.milunir.com/date-time-tools/calendars/calendar-converter-hijri-gregorian-julian-hebrew/) |
| [Color Tools](https://directory.milunir.com/color-tools/) | 10 | [Color Blindness Simulator](https://directory.milunir.com/color-tools/color-converters/color-blindness-simulator/), [Color Contrast Checker (WCAG)](https://directory.milunir.com/color-tools/color-converters/color-contrast-checker-wcag/), [Color Converter](https://directory.milunir.com/color-tools/color-converters/color-converter/) |
| [Unit Converters](https://directory.milunir.com/unit-converters/) | 10 | [Area Converter](https://directory.milunir.com/unit-converters/common-converters/area-converter/), [Bra Size Calculator](https://directory.milunir.com/unit-converters/size-converters/bra-size-calculator/), [Clothing Size Converter](https://directory.milunir.com/unit-converters/size-converters/clothing-size-converter/) |
| [Car Calculators](https://directory.milunir.com/car-calculators/) | 1 | [Power Converter (W, kW, HP, PS)](https://directory.milunir.com/car-calculators/engine-calculators/power-converter-w-kw-hp-ps/) |
<!-- tool-table:end -->

Browse every tool on the site: **[All tools →](https://directory.milunir.com/tools/)**

## Endpoints

Base address: `https://api.tools-directory.workers.dev` · All answers are JSON · Full spec: [`openapi.json`](openapi.json)

| Method | Path | What it does |
| --- | --- | --- |
| `GET` | `/` | API info. |
| `GET` | `/v1/tools` | Every published tool: `slug`, `name`, web page `url`, `description`. |
| `GET` | `/v1/tools/{slug}` | One tool: `inputs` (JSON Schema), `outputs`, and `modes` where the tool has them. |
| `POST` | `/v1/tools/{slug}` | Run the tool. Body: `{"inputs": {...}}`. Fields you leave out take the page's default. |
| `POST` | `/mcp` | Remote MCP server (JSON-RPC over streamable HTTP). |

<details>
<summary><b>The answer, field by field</b></summary>

```json
{
  "ok": true,
  "tool": "case-converter",
  "result": {
    "stats": {
      "primary": { "value": "…", "display": "…", "label": "…" }
    },
    "text": "…",
    "steps": ["…"],
    "warnings": []
  },
  "data": null
}
```

- `result.stats.primary` is the main answer. `value` is the raw value. `display` is formatted the way the page shows it.
- Other keys in `stats` are the secondary results listed in the tool's `outputs`.
- `table` is the table the page shows, when the tool has one (up to 500 rows). Otherwise it is `null`.
- `steps` is the working. `warnings` are notes the page would show.
- `data` is set when the tool used a data feed (see below).

</details>

## Limits and errors

- No key and no signup.
- 60 requests a minute per address.
- About 2,000 requests a day per address (best effort).
- Request bodies up to 64 KB, JSON only.

Every answer has `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset` headers, plus `-Day` versions of each. A 429 also has `Retry-After`.

An error has `ok: false` and an `error` object with `code`, `message` and, for input errors, `field`.

| Code | Status | What to do |
| --- | --- | --- |
| `invalid_input` | 400 | An input is missing, out of range or of the wrong type. `field` names it. |
| `unknown_tool` | 404 | No tool with that slug. `GET /v1/tools` lists them. |
| `rate_limited` | 429 | Wait `Retry-After` seconds. |
| `unavailable` | 503 | The tool list could not be loaded. Wait `Retry-After` seconds and try again. |
| `internal` | 500 | Our fault. Try again later. If it keeps happening, tell us which tool and inputs. |

On the MCP server, input errors come back as a tool result with `isError: true` and the same message, so the agent can correct itself.

Need more than the limits allow? Run the tool in the browser from its web page, or contact us through the site. Details: https://directory.milunir.com/docs/limits-and-errors/

## Data feeds and attribution

A few tools use data that changes: exchange rates and metal prices. When a tool used a feed, the answer's `data` object names the feed, the date of the values and the attribution:

```json
"data": {
  "feed": "fx",
  "date": "2026-11-28",
  "attribution": { "text": "Rates By Exchange Rate API", "url": "https://www.exchangerate-api.com" }
}
```

If you show a result that used a feed:

- Show `attribution.text` as a link to `attribution.url` near the result. The data providers make this a condition of free use, and so do we.
- Show `data.date` with the result.
- Remember these are reference rates, not the rate a bank or card will give you.

Details: https://directory.milunir.com/docs/data-feeds/

## Examples

Ready-to-run scripts in [`examples/`](examples/). Each one lists the tools and runs one.

| File | Needs |
| --- | --- |
| [`curl.sh`](examples/curl.sh) | curl |
| [`javascript.mjs`](examples/javascript.mjs) | Node 18+ (built-in `fetch`) |
| [`python.py`](examples/python.py) | Python 3.8+, standard library only |

## FAQ

<details>
<summary><b>Is it really free? Do I need a key?</b></summary>

It is free, and there is no key and no signup. Fair-use limits apply; see [Limits and errors](#limits-and-errors).

</details>

<details>
<summary><b>Do I get the same result as the web page?</b></summary>

Yes. Each call runs the same code as the tool's page, with the same defaults, rounding and checks.

</details>

<details>
<summary><b>How do new tools show up?</b></summary>

When a tool is published on the site, it appears in `GET /v1/tools` and in the MCP server's tool list on the same day. Nothing changes on your side.

</details>

<details>
<summary><b>I need more than the limits allow.</b></summary>

Use the tool in the browser from its web page, or write to us through the [contact page](https://directory.milunir.com/contact/).

</details>

## License

The examples and docs in this repository are under the [MIT License](LICENSE). The API, the MCP server and the tools are a service of Tools Directory. They are not covered by this license; their use is governed by the [Terms of Use](https://directory.milunir.com/terms/), which set out the fair-use limits and how free access may change.

---

<div align="center">

**[Tools Directory](https://directory.milunir.com/)** · Free tools that run in your browser, and from your code.

If this saves you time, a star helps other developers find it.

</div>
