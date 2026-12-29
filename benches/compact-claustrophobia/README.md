# ModpackBench: Compact Claustrophobia

The player starts in a closed metal room with a quest book. The player must build machines in small rooms until it can break the wall and go out.

| | |
|---|---|
| Modpack | Compact Claustrophobia 1.3.5.2 |
| Minecraft | 1.12.2 |
| Primary goal | Escape: break a log of a grown tree by hand, below the open sky |
| Score | Completed quests, out of 226 |
| Status | One long run. The model escaped on 25 December 2026. |

![The player goes out of the machine and down a waterfall into a forest](../../images/escape.webp)

## What this bench tests

**Hypothesis:** a language model can follow a plan through hundreds of steps that depend on each other.

To escape, the model must do these tasks:

- Start from a goal that is far away and find the steps that lead to it.
- Put machines into small rooms.
- Find the reason when a machine stops.
- Build automation that continues to operate without the model.

**Why it is important:** the same tasks occur in a factory, a laboratory and a data pipeline.

## Result of the run `long-opus-1`

| | At the escape | At the end of the data |
|---|--:|--:|
| Quests, out of 226 | 190 | 191 |
| Quests without checkbox quests | 181 | 182 |
| Game time | 241 h 16 min | 241 h 23 min |
| Model time | 25 h 57 min | 26 h 00 min |
| Deaths | 17 | 17 |
| Cost at public API prices | $231.85 | $232.58 |

The model was Claude Opus 5.6, with a context of 200,000 tokens. It wrote 3,908 programs.

| Model time | Quests | Cost |
|--:|--:|--:|
| 1 h | 75 | $10 |
| 4 h | 130 | $51 |
| 8 h | 149 | $80 |
| 16 h | 158 | $148 |
| 20 h | 169 | $178 |
| 24 h | 181 | $217 |
| 26 h | 191 | $233 |

- **The first 148 quests took 4.6 hours. The other 43 quests took 21 hours.** The first quests have many small steps. The last quests need machines that operate for a long time.
- **The longest interval between two quests was 6.9 hours.** In this interval, the model built a fusion reactor.
- **The last problem was bedrock.** The bedrock pickaxe needs 27 bedrock chunks. A diamond pickaxe gets one chunk in approximately 1,450 hits. The model built machines that hit the walls.

The file [`run.json`](../../data/compact-claustrophobia/run.json) gives each quest with its time. [The full report](https://github.com/Minerva-Laboratories/ModpackBench-Harness/blob/main/docs/runs/long-opus-1/README.md) gives the cause of each known death.

## Limits

- This is one run. It does not show how frequently the model can escape.
- No effort level was set. The run used the default level of Claude Code.
- The model can know the modpack from its training data. We do not measure this.
- The run used a subscription. The cost is a calculation from the public prices of 25 December 2026.
- The game stops while the model thinks. Thus, the game time does not show the speed of the model on a live server.

## Data

The files are in [`data/compact-claustrophobia`](../../data/compact-claustrophobia). [The data format](../../docs/data-format.md) describes them.
