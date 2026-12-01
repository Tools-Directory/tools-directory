#!/usr/bin/env sh
# Tools Directory API: list the tools, read one tool's inputs, run it.
# No key and no signup. Docs: https://directory.milunir.com/docs/
set -e

API="${API_BASE:-https://api.tools-directory.workers.dev}"

echo "== Tools =="
curl -s "$API/v1/tools"
echo

echo "== Inputs of case-converter =="
curl -s "$API/v1/tools/case-converter"
echo

echo "== Run case-converter =="
curl -s -X POST "$API/v1/tools/case-converter" \
  -H 'Content-Type: application/json' \
  -d '{"inputs":{"text":"the lord of the rings","case_style":"title"}}'
echo
