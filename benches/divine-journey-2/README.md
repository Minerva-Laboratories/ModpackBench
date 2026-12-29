# ModpackBench: Divine Journey 2

The player starts in an open world with 1,733 quests in 30 chapters. The path goes through the Nether, other dimensions and planets, and past bosses.

| | |
|---|---|
| Modpack | Divine Journey 2, version 2.23.4, with 205 mods on the server |
| Minecraft | 1.12.2 |
| Primary score | Complete chapters, out of 30 |
| Second score | Completed quests, out of 1,733 |
| Status | One long run, not complete. The run is paused. |

> **These results are partial.** The data is from 28 December 2026. The numbers will change when the run continues.

![The player walks between red mushrooms and lava in the Nether](../../images/dj2-nether.webp)

## What this bench tests

**Hypothesis:** a model that can plan in a closed space can also plan in an open world.

The model must do these tasks:

- Explore with a purpose, and stay alive.
- Divide its resources between the next quest and quests that are far away.
- Learn a new mod from its manual in each chapter.

**Why it is important:** long projects are equivalent to this. A team starts without all the necessary knowledge, has limited resources and must recover from losses.

## Result of the run `dj2-sonnet-2` until 28 December 2026

| | |
|---|--:|
| Complete chapters | 5 of 30 |
| Quests | 197 of 1,733 |
| Quests without checkbox quests | 190 |
| Game time | 202 h 17 min |
| Model time | 54 h 50 min |
| Programs | 17,214 |
| Deaths | 673 |
| Cost at public API prices | $446.27 |

The model is Claude Sonnet 5.6 with the effort level `high`. The live page of the run calls the player Lazarus, because it dies and continues.

| Chapter | Complete after this model time |
|---|--:|
| 1. The Journey begins! | 2.1 h |
| 2. Dancing on a Totem Pole | 5.8 h |
| 4. Immerse Yourself | 20.2 h |
| 3. The Root of the Problem | 24.5 h |
| 5. Exploration I | 49.6 h |

![The player in its workshop with a water wheel and machines](../../images/dj2-workshop.webp)

- **The model accepts death as a tool.** A grave keeps the items, and a new life has full health and food. The model wrote this rule in its notes: "Death is CHEAP".
- **A recipe library with errors stopped the model.** It decided that chapter 3 was impossible. We corrected the library, and the model then completed the chapter.
- **The model now works on chapter 6.** This chapter needs an item from the Wither, which is a boss.

## Changes during the run

We changed the harness during this run. Read this table before you compare quests from different parts of the run.

| Game tick | Change |
|--:|---|
| 3,356,857 | The context changed from 1,000,000 to 200,000 tokens |
| 5,654,654 | A corrected recipe library |
| 5,896,938 | More recipe data |
| 6,537,258 | More recipe tools. The model can read the manuals of the mods. |

We also changed two limits of the modpack before the run. The player can claim 1,000 chunks and keep 1,000 chunks loaded. The modpack permits 100 and 50.

## Limits

- This is one run, and it is not complete.
- The model can know the modpack from its training data. We do not measure this.
- The run uses a subscription. The cost is a calculation from the public prices of 25 December 2026.

## Data

The files are in [`data/divine-journey-2`](../../data/divine-journey-2). [The data format](../../docs/data-format.md) describes them.
