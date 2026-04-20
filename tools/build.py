#!/usr/bin/env python3
"""Build reference files under skills/awesome-design-systems/references/ from parsed entries.

Usage (from repo root, after running parse.py):
    python3 tools/build.py ads-entries.json

Regenerates all 5 reference files in place.
"""
import json, os, sys

if len(sys.argv) < 2:
    print("usage: build.py <path-to-entries.json>", file=sys.stderr)
    sys.exit(1)

entries = json.load(open(sys.argv[1]))
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(REPO_ROOT, 'skills', 'awesome-design-systems')
os.makedirs(f'{SKILL}/references', exist_ok=True)

def row(e):
    tags = []
    if e['components']: tags.append('Components')
    if e['voice_and_tone']: tags.append('Voice & Tone')
    if e['designers_kit']: tags.append('Designers Kit')
    tag_s = ' · '.join(tags) if tags else '—'
    src = f" · [source]({e['source_code']})" if e['source_code'] else ''
    return f"- [{e['name']}]({e['url']}) — {tag_s}{src}"

with open(f'{SKILL}/references/all-systems.md', 'w') as f:
    f.write(f"# All Design Systems (alphabetical, {len(entries)} total)\n\n")
    f.write("Source: [alexpate/awesome-design-systems](https://github.com/alexpate/awesome-design-systems).\n\n")
    f.write("**Legend:**\n")
    f.write("- **Components** = contains coded patterns and examples\n")
    f.write("- **Voice & Tone** = guidance on how language should be used\n")
    f.write("- **Designers Kit** = includes Sketch/Photoshop/Figma/etc. file\n")
    f.write("- **source** = publicly viewable source code\n\n")
    f.write("> Open-source projects may not be licensed for use. Always verify license before adopting.\n\n")
    f.write("---\n\n")
    for e in sorted(entries, key=lambda x: x['name'].lower()):
        f.write(row(e) + '\n')

voice = [e for e in entries if e['voice_and_tone']]
with open(f'{SKILL}/references/with-voice-and-tone.md', 'w') as f:
    f.write(f"# Design Systems with Voice & Tone Guidelines ({len(voice)})\n\n")
    f.write("These systems publish explicit guidance on writing style, language, microcopy, and editorial voice — useful when building content guidelines for a product.\n\n")
    for e in sorted(voice, key=lambda x: x['name'].lower()):
        f.write(row(e) + '\n')

kit = [e for e in entries if e['designers_kit']]
with open(f'{SKILL}/references/with-designers-kit.md', 'w') as f:
    f.write(f"# Design Systems with Designer Kits ({len(kit)})\n\n")
    f.write("Systems that ship a downloadable Figma/Sketch/Photoshop/XD file — useful for mining component structures, auto layout patterns, and design token organization.\n\n")
    for e in sorted(kit, key=lambda x: x['name'].lower()):
        f.write(row(e) + '\n')

oss = [e for e in entries if e['source_code']]
with open(f'{SKILL}/references/open-source.md', 'w') as f:
    f.write(f"# Open-Source Design Systems ({len(oss)})\n\n")
    f.write("Systems with publicly viewable source code. Useful when you need to read production patterns (component APIs, composition, accessibility, testing).\n\n")
    f.write("> **LICENSE WARNING:** Public viewability ≠ permission to use. Always check each project's LICENSE file before copying, vendoring, or redistributing.\n\n")
    for e in sorted(oss, key=lambda x: x['name'].lower()):
        f.write(row(e) + '\n')

categories = {
    "Big Tech & Platform": [
        "Google Material Design","Apple Developer Design Guidelines","Microsoft Fluent","Fluent UI",
        "GitHub Primer","GitLab Design System - Pajamas","Shopify Polaris","AWS Cloudscape Design System",
        "Amplify UI","Adobe Spectrum","Atlassian Design System","Firefox Photon Design System",
        "Mozilla Protocol","JetBrains Ring UI","HashiCorp Helios","Vercel","Salesforce Lightning Design System",
        "Twilio Paste","HubSpot Canvas","Zendesk Garden","Contentful Forma 36","Pinterest Gestalt",
        "Uber's Base Web","Alibaba Ant Design","Semrush Intergalactic Design System","Heroku Purple3",
    ],
    "Government & Public Sector": [
        "GOV.UK Design System","U.S. Web Design Standards","French Government Design System",
        "Singapore Government Design System","Aurora (Government of Canada)","Ontario Design System",
        "NASA Web Design System","NHS.UK Service Manual","Estonia Country Design Guidelines",
        "Finland Toolbox","City of Boston Fleet","U.S. CMS.gov Design System","Barnardo’s Design System",
        "Aalto University","Scania Digital Design System","West Midlands Network Design System","USPTO UI Design Library",
    ],
    "Finance & Fintech": [
        "Monzo Tone of Voice","Mailchimp Content Styleguide","Mailchimp Patterns",
        "HubSpot Canvas","Flame Design System Santander","Latitude","MongoDB Design System",
        "Priceline Design System","Documenso Design System","Foyer Design System","Intuit Harmony",
        "Nordnet","Bulb Design System","British Gas Nucleus","Finastra Design System","BLiP",
    ],
    "Travel, Retail & Lifestyle": [
        "Backpack (Skyscanner)","Kiwi.com Orbit","Just Eat Takeaway.com PIE Design System","Alaska Airlines",
        "Appear Here Styleguide","Audi UI Kit","Porsche Design System","Decathlon Design System - Vitamin",
        "Starbucks Style Guide","Meetup Swarm","Cedar","Lost My Name Design System",
        "Ray by WeWork","Yelp Styleguide","Vimeo Design System","Duolingo","BuzzFeed Solid",
        "BBC GEL (Global Experience Language)","Financial Times Origami",
    ],
    "Enterprise & SaaS": [
        "IBM Carbon","IBM Design Language","IBM Northstar","SAP Fiori","SAP Fundamental","SAP OpenUI",
        "Oracle Alta UI","Oracle Redwood","VMware Clarity Design System","PatternFly","Workday Canvas",
        "Pluralsight Design System","Morningstar Design System","Thumbprint","Mixpanel Design System",
        "Elastic UI Framework","Strapi Design System","Pharos: JSTOR's Design System","Kaizen",
        "Seeds","Stacks – Stack Overflow","Siemens iX","Nutanix","Okta Odyssey Design System",
        "Help Scout","Rendition","Hudl Design System","Jobber","Wix Style React","NetApp Luci",
    ],
    "React / Web Component Libraries": [
        "Chakra UI","Mantine","Shadcn/ui","Radix","Shoelace","Blueprint","Hewlett Packard grommet",
        "Evergreen","Reach UI","Reshaped","Untitled UI","Welcome UI","Semi Design","Thumbprint",
        "Bumbag UI","Kalo UI","Bento DS","Braid Design System","Basis Design System","Rambler","Pusher Chameleon",
        "Aragon UI","Decentraland UI","JotaDS","KoliBri","Kontur","Mineral UI","Persona Design System",
        "CA Technologies Mineral UI","Artsy Palette","Astro UXDS","AT UIKIT","Enigma Boundless","Foundation",
        "Materialize CSS","Material Minimal","Mesosphere CNVS","Tizen CircularUI","Ubuntu Vanilla framework",
        "Uiverse","Flowbite Design System","Vue Design System","Bolt Design System","Cloudflare",
    ],
}
with open(f'{SKILL}/references/notable-by-category.md', 'w') as f:
    f.write("# Notable Design Systems — Curated by Category\n\n")
    f.write("Hand-picked groupings of the most influential / frequently-referenced systems from the full catalog. Use this file as a quick lookup when you need a reference in a specific vertical.\n\n")
    index = {e['name']: e for e in entries}
    for cat, names in categories.items():
        f.write(f"\n## {cat}\n\n")
        for n in names:
            if n in index:
                f.write(row(index[n]) + '\n')
            else:
                f.write(f"- _{n}_ — not in the catalog (check parent category for related entries)\n")

print('Reference files written to', SKILL + '/references/')
