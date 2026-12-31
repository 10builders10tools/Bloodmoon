#!/bin/sh
# Usage: ./start.sh [PORT]. SEED=5 picks the seed of a new world. ONLINE=1 checks Mojang accounts.
# GAMEMODE=survival is for players who have not played before.
cd "$(dirname "$0")" && exec build/bloodmoon --assets assets --data build/data.bin --world world ${SEED:+--seed "$SEED"} ${ONLINE:+--online} ${GAMEMODE:+--gamemode "$GAMEMODE"} --port "${1:-25565}"
