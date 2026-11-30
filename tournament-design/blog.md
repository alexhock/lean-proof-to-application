# How tournament rules can favor weaker players

Imagine designing a four-player esports qualifier. You give everyone an equal chance of drawing any slot, and you make sure winning a match can never hurt a player’s chances of taking the title. Would you expect both weaker players to have better title odds than either stronger player? A five-match tournament from Open Math Agents does exactly that. The example gives organizers a test they can run before trusting a bracket simulator. [Original Lean disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## How the format works

The format randomly assigns the four entrants to roles 0 through 3. Roles 0 and 3 play twice, roles 1 and 2 play twice, and roles 2 and 3 play once. The five results determine how to distribute three lottery tickets. One ticket drawn uniformly at random decides the champion. You can check each possible match result by flipping it while holding the other four results fixed. In every case, the player who switches from losing to winning keeps or gains tickets. [Schedule and lottery in Lean](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/proofs/arxiv-1803.00823.lean#L20-L39)

In the proof’s matchup model, A and B are equally strong. Each always beats C and D, who are equally strong as well. Matches are independent once the players in each match are given. Python can compute the title odds without sampling. It goes through all 24 role assignments and all 32 possible match histories, then weights the lottery tickets by the exact probability of that history. [Python example](tournament.py)

| Player | Five matches and a lottery | Random knockout |
| --- | ---: | ---: |
| A | 17/72 (23.61%) | 1/2 (50.00%) |
| B | 17/72 (23.61%) | 1/2 (50.00%) |
| C | 19/72 (26.39%) | 0 (0.00%) |
| D | 19/72 (26.39%) | 0 (0.00%) |

The knockout is a reference point with two semifinals and a final. It uses the same matchup probabilities and a uniform draw. It plays three matches, so this comparison illustrates how different rules turn the same matchup odds into different title odds. For a format decision, compare candidates under the same time or match budget.

The script also checks what happens when A is the sole favorite. In that example, A has a 51% chance against B and a 99% chance against either C or D. A still wins the five-match tournament only **24.02%** of the time, while C wins **26.09%**. That shows the reversal can survive both a unique favorite and the possibility of upsets. Those inputs are illustrative. For a real league, estimate matchup probabilities and vary them over a plausible range. [Python sensitivity check](tournament.py)

## Where an organizer could use it

Suppose an esports platform has five broadcast slots for a four-team qualifier. It can score candidate formats on how often each team qualifies or wins, keeping the matchup model fixed and recording the number of matches each format needs. It can also test whether a team ever improves its prospects by losing intentionally. The five-match example is a useful regression test because a simulator should reproduce the exact reversal before its estimates inform a format choice. The organizer can then decide how much to value identifying the strongest team alongside other goals such as keeping matches competitive.

## What Lean proved

Peter Hegarty, Anders Martinsson, and Edvin Wedin conjectured that a particular family of graphs describes all possible title-odds vectors for tournaments satisfying their symmetry and match-incentive conditions. For four players, their proposed family gives the first-ranked player at least a one-in-four chance. Open Math Agents contributor **@grp06** formalized a five-match counterexample in Lean, building on the statement and two-tier setup contributed by **@tatashbar**. The Python demo reproduces that construction and adds the knockout comparison and the single-favorite example. [Original paper](https://arxiv.org/abs/1803.00823) · [Formal statement](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Merged disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

From the repository root, run `python tournament-design/tournament.py` to reproduce the numbers and the match-incentive check. [Python example](tournament.py)
