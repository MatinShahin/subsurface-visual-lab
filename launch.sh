#!/usr/bin/env sh
# Subsurface Visual Lab launcher · developed by Matin Shahin · MIT
# Usage: ./launch.sh        (hub)
#        ./launch.sh 3      (tool 03)
DIR="$(cd "$(dirname "$0")" && pwd)"
set -- "$@"
TOOLS="01-gas-well-liquid-loading 02-co2-plume-storage 03-hydrogen-salt-cavern 04-geothermal-doublet 05-waterflood-buckley-leverett 06-nodal-analysis 07-drilling-mud-window 08-monte-carlo-volumetrics 09-matrix-acidizing 10-hydraulic-fracturing 11-sucker-rod-pump 12-esp-electrical-submersible-pump 13-gas-lift-unloading 14-skin-stimulation-selector 15-how-well-logging-works 16-how-seismic-acquisition-works"
FILE="$DIR/index.html"
if [ -n "$1" ]; then
  i=1; for t in $TOOLS; do [ "$i" = "$1" ] && FILE="$DIR/tools/$t/index.html"; i=$((i+1)); done
fi
if command -v xdg-open >/dev/null 2>&1; then xdg-open "$FILE"
elif command -v open >/dev/null 2>&1; then open "$FILE"
else echo "Open this file in your browser: $FILE"; fi
