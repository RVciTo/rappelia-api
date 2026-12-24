#!/usr/bin/env bash
# Decode rappelia/sample_decks.json with the Rappelia app's own Swift models.
# Usage: bash scripts/app_decode_check.sh [path/to/rappelia-app-repo] [decks.json]
# Needs macOS with swiftc. Proves today's app still imports the decks (README section 3.4).
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
APP="${1:-$HOME/Code/rappelia}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
M="$APP/Rappelia/Models"
cp "$M/SampleCard.swift" "$M/CardExport.swift" "$M/StudyIdeaExport.swift" "$WORK/"
# SampleIdea and SampleDeck live at the top of SampleDecks.swift, before the bundled data.
awk '/^\/\/\/ Static collection of sample decks/{exit} {print}' "$M/SampleDecks.swift" > "$WORK/SampleDeckTypes.swift"
cp "$REPO/scripts/app_decode_check/main.swift" "$WORK/main.swift"
swiftc -O "$WORK"/*.swift -o "$WORK/decodecheck" 2>&1 | grep -v -i warning || true
echo "app commit: $(git -C "$APP" log -1 --format='%h %cs')"
"$WORK/decodecheck" "${2:-$REPO/rappelia/sample_decks.json}"
