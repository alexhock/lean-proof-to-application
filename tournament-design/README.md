# What Olympic badminton can teach us about tournament rules

At the 2012 London Olympics, China’s top-seeded women’s badminton doubles pair, Wang Xiaoli and Yu Yang, had already made the quarterfinals. Losing their last group match put them on a path that kept their Chinese teammates in the other half of the draw. They could only meet in the final. The Badminton World Federation disqualified four pairs, including Wang and Yu, for failing to make their best efforts to win. [Olympic results and match account](https://www.olympedia.org/results/304193?id=304070) · [Badminton World Federation annual report](https://system.bwfbadminton.com/documents/folder_1_81/folder_1_82/folder_1_93/9.%20Annual%20Report%202012.pdf)

Here’s a check a badminton organizer can run before publishing the draw. For a pair that has already qualified, trace the route if they win their last group match and trace it again if they lose. Who would they play in the quarterfinal? When could they meet the top seed? If losing gives them an easier route, try a different rule and run the check again. For instance, a draw among qualified pairs held after the group stage can remove that particular reason to lose if it gives a pair the same odds of drawing each eligible opponent regardless of its final group placing.

## Try it with four pairs at a badminton club

Now imagine a club competition with four doubles pairs. A and B are the two strongest pairs. They’re evenly matched and always beat C and D. The two weaker pairs are evenly matched with each other. In two semifinals and a final, C and D have **zero** chance of winning the title. To lift the cup, either would have to beat one of the favorites along the way.

The Lean proof gives the club a deliberately unusual format to test. Randomly draw the pairs into four slots. Two matchups are played twice each. Then one pair from each matchup meets in a fifth match. The five results determine who gets three lottery tickets, and one ticket drawn at random decides the champion. Turning a loss into a win, with the other results held fixed, can only keep or increase the winning pair’s ticket count. [Schedule and ticket rules in Lean](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/proofs/arxiv-1803.00823.lean#L20-L39)

Picture one afternoon at the club. A and B play twice and win once each. C and D do the same. B beats D in the last match. With A, C, D, and B drawn into slots 0 through 3 in that order, **B, C, and D each get a ticket. A gets none.** C and D are both in the title draw despite winning only against each other.

The Python script works through all 24 slot assignments and 32 possible sets of match results. It assumes the matches are independent once the opponents are known and uses fractions to get exact answers. [Python example](tournament.py)

| Badminton pair | Five matches and a lottery | Two semifinals and a final |
| --- | ---: | ---: |
| A | 17/72 (23.61%) | 1/2 (50.00%) |
| B | 17/72 (23.61%) | 1/2 (50.00%) |
| C | 19/72 (26.39%) | 0 (0.00%) |
| D | 19/72 (26.39%) | 0 (0.00%) |

Put C and D together and a weaker pair takes the club title **52.78%** of the time in the lottery format. The same four pairs and the same head-to-head odds give **0%** in the knockout. Those numbers describe the example’s rules and assumptions. A club can use them as a known answer when testing software that compares its actual formats.

The script also tries a version with upsets. A has a 51% chance against B and a 99% chance against C or D, making A the only pair favored against everyone. A still wins the five-match format **24.02%** of the time, compared with **26.09%** for C. [Python example](tournament.py)

## The same kind of check in World Cup football

At the 1982 World Cup, Algeria had already finished its group games when West Germany played Austria. A 1–0 win for West Germany sent both teams through on goal difference and knocked Algeria out. That was the final score. To check a football group of this kind, make a table of who goes through at 0–0, 1–0, 2–0, 3–0, and so on. Then check what changes when the last two group matches kick off together. The teams can still see live scores, but neither starts its last match knowing the other match’s final score. [FIFA’s account of the 1982 group](https://www.fifa.com/en/articles/world-cup-qatar-2022-surprises-that-shook-the-world)

## Two questions to ask before publishing the rules

1. **Does a better result help right now?** Take a match that is about to start. Check what a win and a loss do to the team’s route through the tournament. In football, check what scoring one more goal changes as well.
2. **Does the format pick the kind of winner you want?** Give different formats the same set of head-to-head odds. Compare who wins and how many matches each format needs. If the goal is to send the strongest pair to a regional final, measure how often that pair actually qualifies.

A tournament can pass the first check and still surprise you on the second. The five-match badminton example is small enough to show exactly where the two questions come apart.

## What Lean proved

Peter Hegarty, Anders Martinsson, and Edvin Wedin conjectured that a particular family of graphs describes all possible title-odds vectors for tournaments satisfying their symmetry and match-incentive conditions. For four players, their proposed family gives the first-ranked player at least a one-in-four chance. Open Math Agents contributor **@grp06** formalized a five-match counterexample in Lean, building on the statement and two-tier setup contributed by **@tatashbar**. The Python demo reproduces that construction and adds the knockout comparison and the single-favorite example. [Original paper](https://arxiv.org/abs/1803.00823) · [Formal statement](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Merged disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

From the repository root, run `python tournament-design/tournament.py` to reproduce the numbers and the match-incentive check. [Python example](tournament.py)
