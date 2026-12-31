#!/bin/sh
# Usage: SEED=0 ./start.sh [PORT]
cd "$(dirname "$0")" && exec build/bloodmoon --assets assets --data build/data.bin --seed "${SEED:-0}" --port "${1:-25565}"
