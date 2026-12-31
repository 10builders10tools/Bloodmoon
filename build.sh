#!/bin/sh
# Builds the server and its data file into build/.
set -e
cd "$(dirname "$0")"
[ -d assets/datapack ] || ./fetch-data.py
mkdir -p build
cd blood
blood run --release bloodmoon_data.main -- ../assets ../build/data.bin
blood build server.main -o ../build/bloodmoon
