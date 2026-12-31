#!/bin/sh
# Usage: ./start.sh [PORT]. SEED=5 picks the seed of a new world.
cd "$(dirname "$0")" && exec build/bloodmoon --assets assets --data build/data.bin --world world ${SEED:+--seed "$SEED"} --port "${1:-25565}"
