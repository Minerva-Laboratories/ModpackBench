# ModpackBench

ModpackBench measures how far a language model gets in a complete Minecraft modpack. The model writes Python programs, and the programs control the player. The model does not see a picture of the game.

ModpackBench is part of [Play by Code](https://github.com/Minerva-Laboratories/Play-by-Code). Each modpack is one bench. We will add more modpacks, for more versions of Minecraft.

![A wall of 226 plates opens plate by plate and shows the player at work](images/wall.webp)

*Each plate is one quest of Compact Claustrophobia.*

![The player fights in a desert, stands beside large machines, runs along a cliff and catches fire in the Nether](images/dj2-tour.webp)

*Divine Journey 2: the Atum dimension, the machines at the base, and the Nether. The game runs faster than normal.*

## The benches

| Bench | Short name | Minecraft | Quests | Primary goal | Status |
|---|---|---|--:|---|---|
| [ModpackBench: Compact Claustrophobia](benches/compact-claustrophobia/README.md) | `cc` | 1.12.2 | 226 | Escape from the closed rooms | One long run. The model escaped. |
| [ModpackBench: Divine Journey 2](benches/divine-journey-2/README.md) | `dj2` | 1.12.2 | 1,733 | Complete the 30 chapters | One long run, not complete. |

## Results

| | Compact Claustrophobia | Divine Journey 2 (partial) |
|---|--:|--:|
| Date of the data | 25 December 2026 | 28 December 2026 |
| Model | Claude Opus 5.6 | Claude Sonnet 5.6 |
| Quests | 191 of 226 | 197 of 1,733 |
| Primary goal | Escaped at quest 190 | 5 of 30 chapters |
| Model time | 26 h 00 min | 54 h 50 min |
| Programs | 3,908 | 17,214 |
| Deaths | 17 | 673 |
| Cost at public API prices | $232.58 | $446.27 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/progress-dark.svg">
  <img src="images/progress-light.svg" alt="Completed quests by hours of model time. Compact Claustrophobia: 191 of 226 quests after 26 hours. Divine Journey 2: 197 of 1,733 quests after 55 hours.">
</picture>

Do not use this table to compare the two models. The modpacks are different, and there is only one long run for each modpack.

## How it works

1. The model reads the state of the game as text.
2. The model writes a Python program.
3. The program controls the player through an SDK.
4. The game stops when the program ends.
5. The model reads the result and writes the next program.

The model has the quest book, the recipes and its own notes. It has no internet, no wiki and no guide. [The method](docs/method.md) gives the full rules.

## What is in this repository

| Folder | Contents |
|---|---|
| [`benches/`](benches) | One page for each modpack: the goal, the result and the limits |
| [`data/`](data) | The data of each run: quests, programs and notes |
| [`docs/`](docs) | The method, the data format, and the procedure to add a modpack |
| [`tools/`](tools) | The scripts that make the data and the charts |

This repository contains the benches, the results and the data. The code that runs the benches is in [ModpackBench-Harness](https://github.com/Minerva-Laboratories/ModpackBench-Harness): the game mod, the SDK, the sandbox and the runner. Use that repository to start a run.

## Add a modpack

Read [Add a modpack](docs/add-a-modpack.md). To propose a modpack, open an [issue](https://github.com/Minerva-Laboratories/ModpackBench/issues).

## License

The code and the documents have the [Apache License 2.0](LICENSE). The modpacks, their quest names and their artwork belong to their authors. Minecraft belongs to Mojang. This repository contains no modpack files. This project has no connection to Mojang or to the authors of the modpacks.
