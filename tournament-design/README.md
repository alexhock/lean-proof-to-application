# Could losing a match help you win the cup?

At the London 2012 Olympics, some badminton pairs had already qualified for the quarter-finals before they played their last group match. They could see who they would face next. Losing could give them an easier opponent and a better chance of winning gold. Four women’s doubles pairs were disqualified for failing to try to win. For Rio 2016, organisers changed the rules. Pairs finishing second learned their places in a draw after the group matches. That made it harder to choose an opponent by losing. [Rio 2016 official report](https://digital.la84.org/digital/api/collection/p17103coll8/id/97972/download)

Imagine you are writing the rules for your own badminton cup. You fix the London problem and check that losing a match can never help a pair. You also give every pair the same rules. Does the stronger pair now have at least as good a chance of lifting the cup as a weaker one? In 2018, three mathematicians proved that the answer can still be **no**. The invented club cup below lets you see how. [Original research](https://arxiv.org/abs/1803.00823)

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

FIFA faced a related choice for the 2026 men’s World Cup. It chose twelve groups of four over sixteen groups of three. One reason it gave was to reduce the risk of teams cooperating on a result that suited them both. Rio’s rule change predates the paper, and FIFA’s announcement gives no indication that it used the paper. These cases show who makes these decisions and what is at stake. [FIFA’s explanation](https://www.fifa.com/en/articles/date-set-for-2026-world-cup-final-canada-mexico-usa)

For a forecaster’s view of a tournament whose rules are already set, see [How the Indian Wells draw changed the title odds](sports-betting.md).
