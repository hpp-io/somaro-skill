#!/usr/bin/env python3
"""Makes skills/somaro/SKILL.md from https://somaro.ai/skill.md.

The served guide tells an agent to read it again from somaro.ai; a packaged
skill carries its instructions itself, so those sentences are replaced by
ones that send the person to update the skill. Everything else is copied as
it is. If the guide's wording moved and a pattern no longer matches, this
fails and nothing is written, so a copy is never half changed.

    python3 .github/scripts/sync.py [source file or URL]

When SKILL.md changes, the patch version of every manifest goes up in the
same commit: the stores take a new version only when it is raised.
"""
import pathlib
import re
import sys
import urllib.request

SRC = sys.argv[1] if len(sys.argv) > 1 else "https://somaro.ai/skill.md"
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "skills" / "somaro" / "SKILL.md"
MANIFESTS = [ROOT / "plugin.json", ROOT / ".claude-plugin" / "plugin.json", ROOT / ".antigravity-plugin" / "plugin.json"]

if SRC.startswith("https://"):
    req = urllib.request.Request(SRC, headers={"User-Agent": "somaro-skill-sync", "Accept": "text/markdown"})
    text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
else:
    text = pathlib.Path(SRC).read_text(encoding="utf-8")

if not text.startswith("---\nname: somaro\n"):
    sys.exit("sync: the source is not somaro's skill.md")

head = re.compile(
    r"Version (?P<v>[0-9a-z-]+) of this page\. It changes: .*?What changed lately:",
    re.S)
m = head.search(text)
if not m:
    sys.exit("sync: the guide's opening paragraph was not found")
text = text[:m.start()] + (
    "Version " + m["v"] + " of this page, packaged as an agent skill\n"
    "(https://github.com/hpp-io/somaro-skill, updated from somaro.ai daily).\n"
    "When a proposal's answer has a line \"guide\", this copy is older than the\n"
    "server: tell the person, and that updating the skill brings the new one.\n"
    "In a project's notes (CLAUDE.md, AGENTS.md, a README) write the app's own\n"
    "facts (its name, its address, its date), and none of this page's commands\n"
    "or text: a copy goes stale. What changed lately:"
) + text[m.end():]

testnet = re.compile(r"Its own\s+https://dev\.somaro\.ai/skill\.md says how\.")
if testnet.search(text):
    text = testnet.sub("Use it as this page says, with\nhttps://dev.somaro.ai in place of https://somaro.ai.", text)

left = [l for l in text.splitlines() if re.search(r"read (it again|https://\S*skill\.md)", l)]
if left:
    sys.exit("sync: lines that send the agent to fetch the guide are left:\n" + "\n".join(left))

OUT.parent.mkdir(parents=True, exist_ok=True)
old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
if old != text:
    OUT.write_text(text, encoding="utf-8")
    print("SKILL.md: version", m["v"], "written")
    ver = re.compile(r'("version":\s*")(\d+)\.(\d+)\.(\d+)(")')
    seen = set()
    for f in MANIFESTS:
        if not f.exists():
            continue
        body = f.read_text(encoding="utf-8")
        if len(ver.findall(body)) != 1:
            sys.exit("sync: " + str(f) + " has no one version to raise")
        body = ver.sub(lambda v: v[1] + v[2] + "." + v[3] + "." + str(int(v[4]) + 1) + v[5], body)
        f.write_text(body, encoding="utf-8")
        seen.add(ver.search(body).group(0))
        print(f.relative_to(ROOT), "raised to", ver.search(body).group(0))
    if len(seen) > 1:
        sys.exit("sync: the manifests' versions differ")
else:
    print("SKILL.md: version", m["v"], "unchanged")
