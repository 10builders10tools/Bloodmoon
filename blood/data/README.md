# bloodmoon_data

Game data for a Blood server: a generator that reads `assets/` and writes one binary file, and a small typed API over it.

## Generate

`assets/datapack` must be present. It is not committed, `fetch-data.py` downloads it.

    blood run --release bloodmoon_data.main -- ../assets data.bin

The output depends only on the assets. Do not edit it and do not commit it.

## Use

    let game = bloodmoon_data.load("data.bin")?          // needs std.sys.Fs, fails Bad
    let game = bloodmoon_data.decode(bytes)?             // same, from memory

`game.data` holds plain vectors (see `types.blood`). Block, item, entity type, sound and biome ids are vector indices, and `states` is indexed by the state id, numbered as in pumpkin-data.

| Call | Answer |
| --- | --- |
| `block_id`, `item_id`, `sound_id(name)` | id, names without `minecraft:` |
| `block_of(state)` | block id |
| `property_values(state)` | value index of each of the block's properties |
| `state_of(block, values)` | state id |
| `fluid_of(state)` | fluid id |
| `State.side_solid(direction)` | 0 down, 1 up, 2 north, 3 south, 4 west, 5 east |
| `tag(registry, name)`, `has_tag(registry, name, id)` | index into `data.tags`, membership |
| `packet_id(clientbound, phase, name)` | packet id |

Lookups answer `.None` for ids and names that do not exist. `load` rejects a truncated file and any reference that points outside its table.

## Why a binary file

Generated `.blood` source was tried with the state table alone, without strings, items or tags, on a debug toolchain: `blood check` took 0.5 s for 4,000 states and 2.9 s for 35,000, `blood test` 0.8 s and 5.0 s. That cost would be paid by every build of everything that uses the data, and the names, lists and tags do not fit constants. The binary file is 1.5 MB and generating it with `blood run --dev`, build included, took 4 s. Load time of a release build has not been measured (`timing.blood` prints it).

## Not included

Suffocation and spawn predicates, loot tables, experience, instruments, visual and support shapes, shape offset math, item components other than stack size, damage, food and remainder, biome features and carvers, entity attributes, sounds, attachments and spawn rules, packet aliases, translations, particles, effects, enchantments and worldgen.
