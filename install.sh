#!/usr/bin/env bash
# Design System Stack — one-shot installer
# Installs 4 AI-agent skills globally:
#   1. extract-design-system      (PRIMARY — token extraction)
#   2. design-system-patterns     (PRIMARY — token hierarchy, theming, variants)
#   3. awesome-design-systems     (COMPLEMENTARY — catalog of 185 shipped systems)
#   4. animated-landing-workflow  (APPLIED WORKFLOW — Claude Design + tool pipeline)
# Compatible with Claude Code, Cursor, Warp, Cline, Amp, Antigravity, OpenCode, and any skills.sh-compatible agent.

set -euo pipefail

echo "→ Installing Design System Stack (4 skills, global scope)..."
echo

echo "1/4 → arvindrk/extract-design-system (PRIMARY)"
npx skills add arvindrk/extract-design-system@extract-design-system --global --yes

echo
echo "2/4 → wshobson/agents@design-system-patterns (PRIMARY)"
npx skills add wshobson/agents@design-system-patterns --global --yes

echo
echo "3/4 → pato-gonzalez/design-system-stack@awesome-design-systems (CATALOG)"
npx skills add pato-gonzalez/design-system-stack@awesome-design-systems --global --yes

echo
echo "4/4 → pato-gonzalez/design-system-stack@animated-landing-workflow (APPLIED WORKFLOW)"
npx skills add pato-gonzalez/design-system-stack@animated-landing-workflow --global --yes

echo
echo "✓ Install complete. Verifying:"
npx skills list --global | grep -E 'extract-design-system|design-system-patterns|awesome-design-systems|animated-landing-workflow' || {
  echo "✗ Verification failed — expected all 4 skills in 'npx skills list --global'"
  exit 1
}

echo
echo "✓ All 4 skills installed globally. Try prompting your AI agent with:"
echo "  → \"Extract the design tokens from shopify.com\""
echo "  → \"Set up a theme switcher with light/dark/system modes\""
echo "  → \"Show me 3 fintech design systems with voice & tone guidance\""
echo "  → \"Help me build an animated landing page for a fintech product\""
