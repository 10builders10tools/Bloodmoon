#!/bin/sh
# Usage: ./start.sh [PORT]. SEED=5 picks the seed of a new world. ONLINE=1 checks Mojang accounts.
cd "$(dirname "$0")" && exec build/bloodmoon --assets assets --data build/data.bin --world world ${SEED:+--seed "$SEED"} ${ONLINE:+--online} --port "${1:-25565}"
