# The method

This page gives the rules that all benches use. The code that applies these rules is in the repository [ModpackBench-Harness](https://github.com/Minerva-Laboratories/ModpackBench-Harness).

## The score

- The score comes from the quest book of the modpack. The game decides when a quest is complete.
- The model cannot write the score.
- Each bench has one primary goal. For Compact Claustrophobia, it is the escape. For Divine Journey 2, it is the number of complete chapters.
- Some quests are checkbox quests. The player only selects a box, and the quest is complete. These quests count, and the report shows their number.

For each quest, the harness records the game tick, the tokens and the model time. It also records deaths, game actions and the cost at public API prices.

## What the model gets

| Item | Description |
|---|---|
| Tools | Run a Python program. Read, write and list files in one folder. |
| SDK | The actions of a player: move, mine, craft, use machines and fight |
| Quest book | The text, the tasks and the rewards of each quest |
| Recipes | The recipes that a player sees in the recipe viewer |
| Notes | Files that the model writes. They stay for the full run. |

## What the model does not get

- Pictures or sounds
- The internet, a wiki, a guide or help from a person
- Creative mode, or commands that give items
- Our routes, tests and notes
- A method to save and load the game. After a death, the player continues.

## Differences from a human player

These items make the game easier for the model:

- The game stops while the model thinks.
- The coordinates are exact.
- The model can read the internal data of an item.
- One action can include many clicks.

These items make the game more difficult:

- The model does not see the game.
- The model must write a program for each action.

## Isolation

The programs of the model run in a sandbox. The sandbox has no network, and it cannot read the files of the computer. The programs can only send player actions to the game.

## How to read the results

- One run is one sample. Do not calculate a success rate from it.
- Compare two runs only if they use the same modpack, the same version and the same settings.
- Do not compare the number of quests between two modpacks. A quest does not have a standard size.
- The model can know a modpack from its training data. The benches do not measure this.
