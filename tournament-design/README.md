# How weaker badminton pairs can have better odds of winning a tournament

Imagine you run a badminton club and want your doubles cup to reward the strongest pair. You draw the slots at random and check that losing a match can never improve a pair’s chances of winning the cup. Do those two rules guarantee better title odds for the stronger pairs? Tournament researchers showed that stronger entrants can still end up with worse odds. A later Lean proof showed that the possible outcomes go beyond what those researchers predicted. [Original research](https://arxiv.org/abs/1803.00823) · [Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## Start with an ordinary badminton knockout

Four pairs enter your club cup. A and B are evenly matched and always beat C and D. The two weaker pairs are evenly matched with each other. You draw two semifinals at random and the winners play a final. A and B each have a **50%** chance of winning the cup. C and D each have **0%**. To win, either weaker pair would have to beat one of the favorites.

## Change the rules and keep the same four pairs

The Lean proof uses five matches and a ticket draw. The pairs draw their starting slots at random. They play two matches in each of the opening matchups, then one pair from each matchup meets in the fifth match. The five results determine how three tickets are shared out. One ticket is drawn to decide the winner. For every possible set of results, changing one of your losses to a win can only keep or increase your ticket count. [Match schedule and ticket rules](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/proofs/arxiv-1803.00823.lean#L20-L39)

Take one possible draw. A and B play each other twice and win once each. C and D also play twice and win once each. B beats D in the last match. In the proof’s schedule where A, C, D, and B draw slots 0 through 3 in that order, **B, C, and D each get a ticket. A gets none.** C and D can both win the cup despite having beaten only each other.

The Python script checks every possible draw and set of results. With the same matchup odds as before, it gives these exact probabilities. [Run the Python example](tournament.py)

| Badminton pair | Ordinary knockout | Five matches and a ticket draw |
| --- | ---: | ---: |
| A or B, each | 1/2 (50.00%) | 17/72 (23.61%) |
| C or D, each | 0 (0.00%) | 19/72 (26.39%) |

## What the research and the Lean proof each add

**The original research identified the problem.** Peter Hegarty, Anders Martinsson, and Edvin Wedin studied tournaments that treat entrants alike and give them no reason to lose a match on purpose. They showed that even tournaments satisfying both conditions can give a stronger entrant worse title odds. They went further and proposed a complete description of the title odds such formats could produce. For four entrants under their model, that description gives the first-ranked entrant a title chance of at least **25%**. [Original paper, Conjecture 4.2](https://arxiv.org/abs/1803.00823)

**The Lean proof shows where that prediction breaks.** Left to Solve contributor **@grp06**, building on work by **@tatashbar**, verified that the five-match format meets the paper’s conditions and puts the first-ranked entrant at **17/72**, or **23.61%**. One valid format below 25% is enough to disprove the proposed description. [Original Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Merged Lean disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## What to check before running the club cup

If your club uses groups, pick a pair that is already through and write down its next opponent after a win and after a loss. That shows whether a loss can buy an easier route. To check who the format tends to reward, give your candidate formats the same estimated matchup odds and compare how often each pair wins the cup. The five-match example gives you a known answer for testing that calculation before you rely on it.

From the repository root, run `python tournament-design/tournament.py`. The script also checks a version where the first-ranked pair is favored against every opponent and upsets can happen. [Python example](tournament.py)

For a tennis example showing how the draw can change tournament-winner odds, see [What the tournament proof can teach us about sports betting](sports-betting.md).
