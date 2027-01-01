<p align="center">
  <img src="docs/Bloodmoon.png" width="440" alt="Bloodmoon">
</p>

<p align="center">
  <a href="https://github.com/anomalyco/blood"><img alt="Blood" src="https://img.shields.io/badge/Blood-B30B32?style=for-the-badge"></a>
</p>

# Bloodmoon

Bloodmoon is a Minecraft server written in Blood and built by Blood's own compiler. This is version 0.0.41, for Minecraft Java Edition 26.4.1.

The goal is to keep anarchy gameplay unrestricted apart from flight and speed hacks (no anticheat needed to preserve performance).

## What works

- Flying around and building together in one creative world
- Seeing each other move, hold and wear things
- Inventories, crafting, chests and other containers, and items that lie on the ground
- Overworld terrain with caves, ores, trees, water, biomes and light
- Saving the world and its players in `world/`
- Protection against seed crackers: every world has its own secret, so the same seed gives other land than in the official game. Keep `world/level.dat` private.
- A render distance of 8 chunks
- Redstone as in the official game: dust, torches, repeaters, comparators, pistons, rails, tripwire, doors and the other parts, saved with the world
- Water and lava flow as in the official game, fill and empty with buckets, wash plants and dust away and carry items
- Sand, gravel, concrete powder, anvils and the dragon egg fall
- Crops, stems, sugar cane, cactus, bamboo, kelp and vines grow, grass spreads, leaves decay, farmland dries and ice and snow melt
- Hoppers, droppers and dispensers move items, items press plates and tripwire, crafters craft and pistons push blocks, items, mobs and players
- Day and night
- Chat, and messages when players join and leave
- Experience as vanilla: orbs from mobs a player killed, from mined ores and from furnaces (paid when you take the result or break the furnace), levels and the bar, seven points a level dropped on death. Orbs and levels are saved. There is no experience from fishing or trading.
- The enchanting table (bookshelves, three offers from a seed kept for each player, lapis and levels), the anvil (combining, repairing, renaming, its cost and wear) and the grindstone (taking enchantments off for experience). A falling anvil hurts what it lands on and wears down. Pointed dripstone does not fall yet.
- What enchantments do: the protections, sharpness, smite, bane of arthropods, knockback, fire aspect, looting, sweeping edge, efficiency, silk touch, fortune, unbreaking, mending, the bow ones, feather falling, respiration, aqua affinity, depth strider, thorns and the two curses. Not yet: blast protection against knockback, fire protection shortening a burn, and the ones for fishing, crossbows, tridents and maces.
- Shields: a quarter second to come up, they stop hits, arrows (which bounce off) and blasts from the half circle in front, wear, and an axe lowers them for five seconds.
- Potions: brewing stands with every recipe of the datapack, fuel and hoppers on all faces, splash and lingering potions, and tipped arrows. Mobs keep effects and are saved with them, dispensers throw potions, clouds are colored and saved, water puts out fire, campfires and candles.
- Status effects on players, from food, milk, honey, suspicious stew, drinkable potions and `/effect`, saved with the player. Splash and lingering potions, brewing and tipped arrows are not in, mobs have no effects, and a few effects only show their icon (luck, health boost, the trial and raid ones). Others see invisibility and glowing but no particles, and monsters still see an invisible player.
- Beds: they set the spawn point, you sleep in them at night, and the night is skipped once every player has slept (the vanilla default). Monsters nearby, a block on the bed or a bed already taken keep you out, damage wakes you, and dying brings you back beside your bed while it is there. Beds do not explode in other dimensions, as there are none yet.
- Commands with tab completion and the official messages: `/gamemode` (and F3+F4), `/give`, `/clear`, `/time`, `/tp`, `/kill`, `/summon` (the mobs below), `/spawnpoint`, `/setworldspawn`, `/say`, `/list`, `/help`, `/seed`, `/xp` (and `/experience`), `/effect`, `/op`, `/deop`, `/save-all`, `/stop`. Operators are kept in `ops.json` in the folder the server runs from. Nobody is one at first: type `op YourName` into the server's terminal, which may run every command
- Survival: mining with tools, block drops, health, hunger, eating, damage from the world, death and respawn
- Pigs, cows, sheep, chickens, zombies, skeletons, spiders, creepers, cave spiders (from mineshaft spawners, with a poisonous bite), endermen, slimes, witches, squid, cod, salmon, rabbits and wolves from spawn eggs or on their own (animals with new land, monsters in the dark, squid and fish in water, by vanilla's caps and biome lists): hit them, kill them for their loot, and they are saved with the land. They wander, climb steps, swim, keep clear of drops and fire, and look at players. Zombies and skeletons hunt survival players and burn in the sun, skeletons shoot arrows, spiders climb, leap and leave players alone in the light, creepers blow up and take the blocks with them, endermen chase whoever looks at them, teleport, hate water and carry blocks off, slimes hop in swamps by moonlight and in slime chunks and split when they die, witches throw potions and drink their own. Squid and fish swim, and flop and suffocate on land; fish school, can be scooped up in a water bucket and let out again, and those stay. Rabbits hop, come in the colors of their land, run from players and monsters, breed and eat grown carrots. Wolves are tamed with bones, sit or follow and catch up, wear a dyed collar, heal on meat, breed, and fight for their owner. Animals flee when hurt and follow their food, and mobs push each other
- Minecarts go on rails: they follow curves and slopes, gather and lose speed, start and stop on powered rails, press detector rails, are shaken out by powered activator rails, push each other, mobs and players, carry a rider who steers them off from standing and gets off by sneaking, and are saved with the land. Mobs do not get into them. Chest minecarts hold items and drop them when broken, and mineshafts have them with their loot on rails
- The Nether: a second dimension saved with the overworld, reached through obsidian frames lit with flint and steel or a fire charge. Players wait four seconds (none in creative), coordinates scale by eight, an existing portal is used or a new one built, and items, mobs and carts go through. Water boils away there, lava runs faster and further, beds blow up and respawn anchors work. Not yet: Nether mobs, and the fire of those blasts; ridden carts, thrown eggs and potions and lingering clouds stay behind at a portal, fire that spreads does not open a frame, and a command only reaches players in the same dimension, the console only the overworld
- Animals breed as vanilla: feed two of a kind and they court, have a young one and rest five minutes, with experience for it. The young follow their parents, grow up in twenty minutes and sooner when fed. Sheep can be shorn and dyed, graze their wool back and pass their colours on, cows give milk, chickens lay eggs, and thrown eggs may hatch. Ages, love, wool and colours are saved. There are no chicken, cow or pig variants, no name tags or leads, spawn eggs on animals make no young, and none appear naturally as babies.
- Hoes, axes, shovels, shears, honeycomb, bone meal and flint and steel used on blocks
- TNT: lit by redstone, fire, flint and steel, dispensers, flame arrows and other explosions; blasts push things and destroy items on the ground
- Bows, and arrows from players and dispensers that stick, can be picked up and are saved
- Players hitting each other, with weapons, cooldown, critical and sweeping attacks and knockback
- Online mode: Mojang accounts are checked, traffic is encrypted and players have their skins

Only blocks and containers that players changed are saved, so land nobody touched can change with a new version. The other commands and the other dimensions are not in this version. Dispensers shoot nothing but arrows, and crafters leave out the recipes the game works out itself, such as fireworks and map copies.

## Build and start

You need Linux, [Blood](https://github.com/anomalyco/blood) 0.0.28, Clang 16 or newer and Python 3.

    ./build.sh
    ./start.sh

The first build downloads the Minecraft server from Mojang to get its data. The server listens on `127.0.0.1:25565`. Use `SEED=5 ./start.sh 25566` for another port and, in a new world, another seed.

New players start in creative. `GAMEMODE=survival ./start.sh` (or `--gamemode survival`) has them start in survival instead; players who have played before keep their mode.

## Online mode

Without it, anyone who can reach the server can join under any name, so keep such a server on your own machine or network. `ONLINE=1 ./start.sh` (or `--online`) asks Mojang about every player who joins and encrypts the connection, which needs the system's root certificates. A player has another id than in offline mode, so their saved position and inventory do not carry over.

The TLS and cryptography libraries of Blood, and the AES here, are not audited.

## Layout

| Folder | What it holds |
|---|---|
| `blood/server` | Connections, players and sending the world |
| `blood/worldgen` | Terrain, caves, ores and trees |
| `blood/placing` | How blocks face and connect |
| `blood/inventory` | Items, windows and recipes |
| `blood/marrow` | World files |
| `blood/solar` | Light |
| `blood/vascular` | Network packets |
| `blood/data` | Blocks, items and other game data |
| `assets` | Extracted Minecraft data |

Run the tests with `blood test` inside `blood/`.

## License and credits

Bloodmoon is based on [Pumpkin](https://github.com/Pumpkin-MC/Pumpkin), a Minecraft server in Rust, and keeps its [GPLv3 license](LICENSE). See the [data notice](assets/NOTICE.md) for third-party data.
