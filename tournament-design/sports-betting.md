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

## A real draw that flipped the favorite

At the **2017 Indian Wells men’s tournament**, Novak Djokovic landed in the same quarter of the draw as Roger Federer, Rafael Nadal, Juan Martín del Potro, and Nick Kyrgios. Andy Murray was in the other half. Jeff Sackmann rated Djokovic the strongest player in his model. Using the same player ratings throughout, he reconstructed title chances averaged over possible draws and compared them with title chances in the actual draw. [Tennis Abstract analysis](https://www.tennisabstract.com/blog/2017/03/13/the-indian-wells-quarter-of-death/) · [ATP account of the draw](https://www.atptour.com/en/news/rivalries-kyrgios-zverev)

| Player | Averaged over possible draws | In the actual draw |
| --- | ---: | ---: |
| Novak Djokovic | **26.08%** | 19.05% |
| Andy Murray | 19.30% | **26.03%** |

The draw moved Murray ahead of Djokovic in the model’s title forecast without changing either player’s rating. These are reconstructed estimates from an analysis published during the tournament. To test whether a bettor could have found value at the time, you’d need a forecast made with information available before play and the prices offered after the draw. Federer ended up winning the title, a result entirely possible when the model’s favorite had about a one-in-four chance. [Tennis Abstract analysis](https://www.tennisabstract.com/blog/2017/03/13/the-indian-wells-quarter-of-death/) · [ATP tournament result](https://www.atptour.com/en/news/federer-wawrinka-indian-wells-2017-final)

## Where the Lean proof helps

The tennis example shows how a fixed draw can change the title favorite. The Lean proof gives a different test for the same modeling mistake. Its five-match tournament draws slots uniformly and gives no entrant a reason to lose a match intentionally. Even so, each stronger entrant wins the title **17/72 of the time**, compared with **19/72** for each weaker entrant. That exact answer makes it a useful test for software that calculates tournament-winner odds. A model that simply ranks title chances by player strength will fail it. [Badminton explanation](README.md) · [Python benchmark](tournament.py) · [Original research](https://arxiv.org/abs/1803.00823) · [Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## From a title probability to a market price

In a real tournament, start with the published draw and estimate each possible matchup from match data. In tennis, the court surface is one reason to use different estimates from event to event. Work through every route to the final, then see how much your result moves when you change the matchup estimates.

At decimal odds of **2.20**, the break-even win probability is about **45.45%**. B’s **44.1%** in the toy example falls below that threshold, even though B is the most likely winner. That comparison depends on the quality of your probability estimate. The proof tests how the model handles the draw and rules. Any claim of a betting edge would need evidence from real tournaments and the prices actually available, which include the bookmaker’s margin. [Research on betting prices and margins](https://www.tandfonline.com/doi/full/10.1080/00036846.2025.2507979)
