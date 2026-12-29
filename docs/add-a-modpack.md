# Add a modpack

## Requirements

A modpack must have these items:

- A quest book, or an equivalent list of goals that the game can check
- A clear end, for example an escape, a last chapter or a last boss
- A server version that starts without a graphics card

The two benches that exist use Minecraft 1.12.2 with Forge. A different version of Minecraft needs a new version of the game mod.

## Names

Use the full name of the modpack: `ModpackBench: NAME OF THE MODPACK`. Use a short name for folders and commands, for example `cc` or `dj2`.

Do not put the version of Minecraft in the name. Put it in the table of the bench.

## Procedure

1. Open an issue. Give the name, the version and the goal of the modpack.
2. Read the license of the modpack. Do not put files of the modpack into a repository.
3. Add the settings of the modpack to [ModpackBench-Harness](https://github.com/Minerva-Laboratories/ModpackBench-Harness), in the folder `packs/`.
4. Find the quests that a player cannot complete. Write down the evidence.
5. Do a short run to test the harness.
6. Do the long run. Do not change the harness during the run. If a change is necessary, write down the game tick and the reason.
7. Export the data with `tools/export_run.py`.
8. Add a page in `benches/`. Use the page of an existing bench as the template.
9. Add one line to the table in the README.

## Before you publish

Make sure that these conditions are true:

- The page gives the date, the model and the settings of the run.
- The page tells the reader if the run is not complete.
- The data contains no email address, password or key.
- The repository contains no files of the modpack.
