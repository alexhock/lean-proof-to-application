# What the tournament proof can teach us about sports betting

In tennis, a bet on who wins a semifinal asks you to judge one matchup. A bet on who wins the tournament asks you to judge the whole draw. A player can be the favorite against everyone in the field and still have a lower chance of lifting the trophy than a rival with an easier route.

## A four-player tennis draw

Imagine a tournament with two semifinals, A against C and B against D. A is the strongest player. A would beat B **55%** of the time if they met, and is favored against C and D as well. But A has a tougher semifinal. A beats C **60%** of the time, while B beats D **90%** of the time.

| Possible final | Chance this final happens | Chance the player on the left wins it |
| --- | ---: | ---: |
| A vs B | 54% | 55% |
| A vs D | 6% | 95% |
| C vs B | 36% | 45% |
| C vs D | 4% | 80% |

These are made-up matchup probabilities, with independent match results. Add up the two ways A can win the title. A beats B in 55% of the finals they play and beats D in 95% of theirs. That gives **54% × 55% + 6% × 95% = 35.4%**. B gets **54% × 45% + 36% × 55% = 44.1%**. A is the head-to-head favorite against B, and B is the favorite to win this tournament.

## Where the Lean proof helps

The tennis example shows how a fixed draw can change the title favorite. The Lean proof gives a different test for the same modeling mistake. Its five-match tournament draws slots uniformly and gives no entrant a reason to lose a match intentionally. Even so, each stronger entrant wins the title **17/72 of the time**, compared with **19/72** for each weaker entrant. That exact answer makes it a useful test for software that calculates tournament-winner odds. A model that simply ranks title chances by player strength will fail it. [Badminton explanation](README.md) · [Python benchmark](tournament.py) · [Original research](https://arxiv.org/abs/1803.00823) · [Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## From a title probability to a market price

In a real tournament, start with the published draw and estimate each possible matchup from match data. In tennis, the court surface is one reason to use different estimates from event to event. Work through every route to the final, then see how much your result moves when you change the matchup estimates.

At decimal odds of **2.20**, the break-even win probability is about **45.45%**. B’s **44.1%** in the toy example falls below that threshold, even though B is the most likely winner. That comparison depends on the quality of your probability estimate. The proof tests how the model handles the draw and rules. Any claim of a betting edge would need evidence from real tournaments and the prices actually available, which include the bookmaker’s margin. [Research on betting prices and margins](https://www.tandfonline.com/doi/full/10.1080/00036846.2025.2507979)
