# How the Indian Wells draw changed the title odds

In 2017, tennis analyst Jeff Sackmann asked how much harder the Indian Wells draw had made it for Novak Djokovic to win the title. A tournament organiser chooses the rules before anyone plays. Sackmann’s job in this analysis was to take those rules as given and work out what the draw meant for each player. He published his numbers a year before the tournament-design paper appeared. [Sackmann’s forecast](https://www.tennisabstract.com/blog/2017/03/13/the-indian-wells-quarter-of-death/) · [Original research](https://arxiv.org/abs/1803.00823)

## A real draw that flipped the favorite

At the **2017 Indian Wells men’s tournament**, Novak Djokovic landed in the same quarter of the draw as Roger Federer, Rafael Nadal, Juan Martín del Potro, and Nick Kyrgios. Andy Murray was in the other half. Jeff Sackmann rated Djokovic the strongest player in his model. Using the same player ratings throughout, he reconstructed title chances averaged over possible draws and compared them with title chances in the actual draw. [Tennis Abstract analysis](https://www.tennisabstract.com/blog/2017/03/13/the-indian-wells-quarter-of-death/) · [ATP account of the draw](https://www.atptour.com/en/news/rivalries-kyrgios-zverev)

| Player | Averaged over possible draws | In the actual draw |
| --- | ---: | ---: |
| Novak Djokovic | **26.08%** | 19.05% |
| Andy Murray | 19.30% | **26.03%** |

The draw moved Murray ahead of Djokovic in Sackmann’s model, because their paths to the final had changed. The Indian Wells figures come from his separate analysis published during the tournament. [Tennis Abstract analysis](https://www.tennisabstract.com/blog/2017/03/13/the-indian-wells-quarter-of-death/)

## How the draw could change an Indian Wells bet

Suppose you’re comparing Djokovic and Murray in the **tournament winner** market after the bracket is announced. To see how the calculation changes the decision, give both players the same illustrative price of **4.00** in decimal odds. At that price, a $1 winning bet returns $4 including the stake. You need a win probability above **25%** for the bet to have positive expected value.

| What you use to make the decision | Djokovic’s title chance | Murray’s title chance | Model-based choice at 4.00 |
| --- | ---: | ---: | --- |
| Keep using the estimates from before the draw | **26.08%** | 19.30% | Djokovic clears 25% |
| Recalculate with the actual bracket | 19.05% | **26.03%** | Murray clears 25% |

Using the actual draw, switching from Djokovic to Murray raises the model’s estimated chance of cashing the bet from **19.05% to 26.03%**, a difference of **6.98 percentage points** at the same illustrative payout. With real prices, compare each player separately. Use `1 ÷ decimal odds` to get the break-even chance, and pass if the draw-based estimate fails to clear it or is too close to call. For example, a contemporary preview reported Djokovic at prices as short as **5/2** (decimal **3.50**), which requires about **28.57%** to break even. Neither estimate for Djokovic clears that price. [Sackmann’s estimates](https://www.tennisabstract.com/blog/2017/03/13/the-indian-wells-quarter-of-death/) · [Contemporary price report](https://www.sportinglife.com/tennis/news/indian-wells-tips/42539)

Federer won Indian Wells, so both example bets would have lost. The two estimates came from the same model. Only the information about the draw changed. To establish a betting edge, you’d need to test forecasts calculated before play against the prices actually offered across many tournaments. [ATP tournament result](https://www.atptour.com/en/news/federer-wawrinka-indian-wells-2017-final)

## Run the code before and after the draw

Four tennis players enter a knockout. A is favored against everyone and would beat B **55%** of the time. Before the draw is known, the Python calculator averages over every possible way to pair up the four players. After the draw, it uses just the announced semifinals, **A vs C** and **B vs D**. The code keeps every head-to-head probability the same in both runs. [Python example](tournament.py)

| Player | Before the draw, all pairings averaged | After the draw, A vs C and B vs D |
| --- | ---: | ---: |
| A | **42.21%** | 35.40% |
| B | 32.66% | **44.10%** |
| C | 24.03% | 19.40% |
| D | 1.09% | 1.10% |

**A starts as the title favorite. Once the draw is known, B becomes the title favorite.** A has a 60% chance of getting past C. B has a 90% chance of getting past D. Here’s how the code works through the finals that could follow that draw.

| Possible final | Chance this final happens | Chance the player on the left wins it |
| --- | ---: | ---: |
| A vs B | 54% | 55% |
| A vs D | 6% | 95% |
| C vs B | 36% | 45% |
| C vs D | 4% | 80% |

Add up the two ways A can win the title. A beats B in 55% of the finals they play and beats D in 95% of theirs. That gives **54% × 55% + 6% × 95% = 35.4%**. The example uses made-up matchup probabilities and assumes the matches are independent.

From the repository root, run `python tournament-design/tournament.py`. The last table prints the before-and-after calculation.

## What the tournament-design research adds

If you organise a cup, you can try two sets of rules with the same players and see which one gives stronger players a better chance. The 2018 paper showed why that check matters even when everyone has a reason to try to win. The later Lean proof gives one exact example. Under its five-match rules and ticket draw, each of the two strongest pairs has a 23.61% chance of winning. A calculator that rounded that up to 25% because it treated the researchers’ conjecture as a rule would give the wrong answer. [Worked badminton example](README.md) · [Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

For Indian Wells, Sackmann could already calculate the effect of the draw. The proof changes neither number in his forecast. We found no public evidence that a bookmaker used the conjecture to set prices or that the proof improved a real bet.
