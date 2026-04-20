#!/usr/bin/env python3
"""Parse the upstream awesome-design-systems README table into structured JSON.

Usage (from repo root):
    curl -s https://raw.githubusercontent.com/alexpate/awesome-design-systems/master/README.md -o ads-readme.md
    python3 tools/parse.py ads-readme.md > ads-entries.json

Then run `python3 tools/build.py ads-entries.json` to regenerate the reference files.
"""
import re, json, sys

if len(sys.argv) < 2:
    print("usage: parse.py <path-to-upstream-readme.md>", file=sys.stderr)
    sys.exit(1)

readme_path = sys.argv[1]
readme = open(readme_path).read()
lines = readme.split('\n')

entries = []
link_re = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

for line in lines:
    if not line.startswith('|'):
        continue
    if '---' in line or ('Components' in line and 'Voice & Tone' in line):
        continue
    cells = [c.strip() for c in line.split('|')][1:-1]
    if len(cells) < 5:
        continue
    name_cell, comp, voice, kit, src = cells[0], cells[1], cells[2], cells[3], cells[4]
    m_name = link_re.search(name_cell)
    if not m_name:
        continue
    name = m_name.group(1).strip()
    url = m_name.group(2).strip()
    src_links = link_re.findall(src)
    src_url = src_links[0][1] if src_links else None
    entries.append({
        'name': name,
        'url': url,
        'components': '👍' in comp,
        'voice_and_tone': '👍' in voice,
        'designers_kit': '👍' in kit,
        'source_code': src_url,
    })

print(f'Parsed {len(entries)} entries', file=sys.stderr)
json.dump(entries, sys.stdout, indent=2, ensure_ascii=False)
