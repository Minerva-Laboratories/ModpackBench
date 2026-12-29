# The data format

Each folder in [`data/`](../data) contains three files for one long run.

| File | Contents |
|---|---|
| `run.json` | The settings, the totals, and all quests by chapter |
| `programs.json` | The program that completed each quest |
| `notes.md` | The notes that the model wrote for itself |

## `run.json`

| Field | Meaning |
|---|---|
| `run`, `model`, `effort`, `context` | The name and the settings of the run |
| `date` | The day of the data |
| `done`, `total`, `checkbox` | Completed quests, all quests, completed checkbox quests |
| `chapters_done`, `chapters_total` | Complete chapters and all chapters, if chapters are the score |
| `escaped` | `true` if the player escaped |
| `model_hours`, `game_hours` | Hours of the model with its programs, and hours in the game |
| `deaths`, `programs`, `actions` | Totals for the run |
| `tokens`, `cost` | Tokens by type, and dollars at public API prices |
| `verbs` | The 12 SDK actions that the programs used most |
| `chapters` | Chapters with their quests |

A quest has an `id`, a `name` and `needs`. The field `needs` gives the quests that unlock it. A completed quest also has `done`, with the game tick, the game hours and the model hours. In newer runs, `done` also has the cost.

## `programs.json`

Each entry is one program that completed one or more quests.

| Field | Meaning |
|---|---|
| `number` | The position of the tool call in the run |
| `quests` | The quests that this program completed |
| `seconds` | The duration of the program |
| `thought` | The text of the model before the program. It can be empty. |
| `code` | The Python program |
| `reply` | The text that the model got back |

The mark `[...]` shows that a long text was cut.

## What we remove

The export removes email addresses, home folders, account identifiers and IP addresses. It does not include quest texts, rewards or pictures of a modpack.

## Make the data again

You need the folder of a run from [ModpackBench-Harness](https://github.com/Minerva-Laboratories/ModpackBench-Harness). Run this command:

```sh
python3 tools/export_run.py RUN_FOLDER QUESTS_MD NOTES_MD data/NAME --date YYYY-MM-DD
```

Then make the charts:

```sh
python3 tools/make_charts.py
```
