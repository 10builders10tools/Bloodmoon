<p align="center">
  <img src="docs/Bloodmoon.png" width="440" alt="Bloodmoon">
</p>

<p align="center">
  <a href="https://github.com/anomalyco/blood"><img alt="Blood" src="https://img.shields.io/badge/Blood-B30B32?style=for-the-badge"></a>
</p>

# Bloodmoon

Bloodmoon is a private Minecraft server written in Blood and built by Blood's own compiler. This is version 0.0.5, for Minecraft Java Edition 26.4.1.

The goal is to keep anarchy gameplay unrestricted apart from flight and speed hacks.

## What works

- Joining and flying around
- Overworld terrain with water, biomes and light
- A render distance of 8 chunks

Breaking and placing blocks, inventories, saving, mobs, trees, caves, commands and the other dimensions are not in this version. Players are not checked against Mojang's login servers and traffic is not encrypted, so keep it on your own machine or network.

## Build and start

You need Linux, [Blood](https://github.com/anomalyco/blood) 0.0.25, Clang 16 or newer and Python 3.

    ./build.sh
    ./start.sh

The first build downloads the Minecraft server from Mojang to get its data. The server listens on `127.0.0.1:25565`. Use `SEED=5 ./start.sh 25566` for another seed and port.

## Layout

| Folder | What it holds |
|---|---|
| `blood/server` | Connections, players and sending the world |
| `blood/worldgen` | Terrain, biomes and surfaces |
| `blood/solar` | Light |
| `blood/vascular` | Network packets |
| `blood/data` | Blocks, items and other game data |
| `assets` | Extracted Minecraft data |

Run the tests with `blood test` inside `blood/`.

## License and credits

Bloodmoon is based on [Pumpkin](https://github.com/Pumpkin-MC/Pumpkin), a Minecraft server in Rust, and keeps its [GPLv3 license](LICENSE). See the [data notice](assets/NOTICE.md) for third-party data.
