#!/bin/sh
# Writes the ZIP OpenAI's plugin portal takes (hpp-io/somaro-skill#3):
# plugin.json, skills/, README.md, LICENSE and icon.png, and nothing else.
#   .github/scripts/package-openai.sh [out.zip]
set -eu
cd "$(dirname "$0")/../.."
v=$(python3 -c 'import json;print(json.load(open("plugin.json"))["version"])')
out=${1:-somaro-openai-$v.zip}
rm -f "$out"
zip -qrX "$out" plugin.json skills README.md LICENSE icon.png
echo "$out"
