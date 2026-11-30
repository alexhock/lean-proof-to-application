# When the better teams have worse odds

Four teams are playing for one spot in an esports final. You have five matches to award it. Everyone gets an equal shot at drawing any slot, and winning a match can never hurt a team’s chances of qualifying. Sounds like a format that should favor the better teams.

Here’s the surprise. In a five-match format checked in Lean by a Left to Solve contributor, each of the two weaker entrants wins the tournament **26.39%** of the time. Each stronger entrant wins it **23.61%** of the time. The weaker entrants have better title odds even though they always lose head-to-head against the stronger pair. [Original Lean disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## How the format works

Draw players into four slots. Two pairs play twice, then one player from each pair meets in the fifth match. The rules turn those five results into three lottery tickets. Draw one ticket at random to pick the champion. A player who changes a loss into a win, with the other four results held fixed, always keeps or gains tickets. [Schedule and lottery in Lean](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/proofs/arxiv-1803.00823.lean#L20-L39)

Watch what can happen in one draw. A and B, the two stronger players, play twice and split their matches. C and D, the weaker pair, also split theirs. B beats D in the last match. If the draw puts A, C, D, and B in slots 0 through 3 in that order, the rules give one ticket each to B, C, and D. A gets none. The title depends on how the format counts wins across the whole schedule, including which opponents the draw assigned to each player.

The script tallies every version of that story. It goes through all 24 ways to draw the slots and all 32 possible strings of match results. It uses exact fractions and assumes each match result is independent once the two players in the match are given. Here’s what it gets when the two players in each tier are equally strong. [Python example](tournament.py)

| Player | Five matches and a lottery | Random knockout |
| --- | ---: | ---: |
| A | 17/72 (23.61%) | 1/2 (50.00%) |
| B | 17/72 (23.61%) | 1/2 (50.00%) |
| C | 19/72 (26.39%) | 0 (0.00%) |
| D | 19/72 (26.39%) | 0 (0.00%) |

The three-match knockout uses the same matchup odds and a random draw. At least one stronger player always reaches the final, and neither C nor D can beat them. The two formats show how much the rules can change the result even when the players and their head-to-head odds stay the same.

The script then gives A a 51% chance against B and a 99% chance against either C or D. Now A is the only player favored against everyone. A wins the five-match format **24.02%** of the time, while C wins **26.09%**. The reversal can happen even with a single favorite and a chance of upsets. [Python example](tournament.py)

## How to test a real qualifier

Go back to those five broadcast slots. An organizer could run two single-match semifinals and use up to three matches for a best-of-three final. Or the organizer could put the extra matches earlier in the schedule, where one bad result might otherwise send a team home. The question is where those extra matches do the most good for the event.

1. **Start with the matchups.** Estimate each team’s chance of beating each other team from past results or ratings. Run the analysis again with narrower or wider gaps between teams to see how much the decision depends on those estimates.
2. **Compare formats that fit the broadcast.** For each candidate, count how often each team takes the qualifying spot, how many matches are played, and how often the last match still affects who advances. An organizer who wants the strongest team at the final will care about the first number. A producer who needs a predictable finish will care about the other two as well.
3. **Check what happens when a team loses on purpose.** At each point where a match is about to start, compare each team’s chance of qualifying after a win and after a loss. In a format that uses early results to seed later rounds, this can expose a case where losing buys an easier next match and improves the team’s overall chances.

Before using a simulator to make that call, run it on the five-match example and check whether it reproduces the known odds. It’s a test with an answer you can check down to the fraction. If the simulator misses the reversal, check how it draws slots, handles repeat matchups, and turns results into a champion.

## What Lean proved

Peter Hegarty, Anders Martinsson, and Edvin Wedin conjectured that a particular family of graphs describes all possible title-odds vectors for tournaments satisfying their symmetry and match-incentive conditions. For four players, their proposed family gives the first-ranked player at least a one-in-four chance. Open Math Agents contributor **@grp06** formalized a five-match counterexample in Lean, building on the statement and two-tier setup contributed by **@tatashbar**. The Python demo reproduces that construction and adds the knockout comparison and the single-favorite example. [Original paper](https://arxiv.org/abs/1803.00823) · [Formal statement](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Merged disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

From the repository root, run `python tournament-design/tournament.py` to reproduce the numbers and the match-incentive check. [Python example](tournament.py)
