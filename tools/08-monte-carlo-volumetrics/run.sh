#!/usr/bin/env sh
# Uncertainty · Monte Carlo Volumetrics - Subsurface Visual Lab · developed by Matin Shahin · MIT
DIR="$(cd "$(dirname "$0")" && pwd)"
FILE="$DIR/index.html"
if command -v xdg-open >/dev/null 2>&1; then xdg-open "$FILE"
elif command -v open >/dev/null 2>&1; then open "$FILE"
else echo "Open this file in your browser: $FILE"; fi
