#!/bin/sh
# Runs the website's simulators unchanged. usage: rerun_browser_simulators.sh <website checkout> [part ...]
set -e
SITE=$(cd "$1" && pwd); shift
HERE=$(cd "$(dirname "$0")" && pwd)
OUT="$HERE/../data/steering-swarm/reruns"
TMP=$(mktemp -d)
"$SITE/node_modules/.bin/esbuild" "$HERE/rerun_browser_simulators.ts" --bundle --platform=node --format=esm \
  --alias:\$lib="$SITE/src/lib" --outfile="$TMP/bundle.mjs" --log-level=warning
# velocity change from low Earth orbit, from depot_model.orbit_table()
export CORRECTED=${CORRECTED:-'{"sun_earth_l4":4.1,"sun_earth_l5":4.0,"helio_1au":3.2,"helio_0p7au":6.6,"helio_0p5au":11.0,"sun_mercury_l1":15.2}'}
for p in ${@:-dynamics orbit coordination depots}; do node --max-old-space-size=6000 "$TMP/bundle.mjs" "$p" "$OUT"; done
rm -r "$TMP"
