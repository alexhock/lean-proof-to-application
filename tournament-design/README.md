# Can tournament rules give a weaker pair a better chance of winning the cup?

If you run a badminton cup, you probably want two things. Every pair should have a reason to try to win every match. And a pair that plays better badminton should have at least as good a chance of taking home the trophy. Can you count on one to give you the other?

In 2000, Allen Schwenk showed that the way players are placed in a knockout draw can give a stronger player a smaller chance of winning the tournament. In 2018, Peter Hegarty, Anders Martinsson, and Edvin Wedin asked what happens if the rules treat everyone alike and losing a match can never help a player. They proved that even then, a weaker player can have a better chance of winning the title. For an organiser, that means checking who the format rewards as well as whether anyone has a reason to lose. [Original research and its background](https://arxiv.org/abs/1803.00823)

The researchers also asked how far that advantage could go. They proposed a rule that, in a four-player event meeting their conditions, would give the top-ranked player at least a **25%** chance of winning. Years later, Left to Solve contributor **@grp06**, building on work by **@tatashbar**, used the proof checker Lean to verify an exception. In a tournament with **five matches in total** and a ticket draw, each of the two strongest entrants has only a **23.61%** chance. Why five matches? The proposed limit was supposed to hold for any number of matches. The proof needed just one schedule that broke it. Five matches are enough to break the 25% limit under these rules. Whether fewer could work is a separate question the proof leaves open. [Original conjecture](https://arxiv.org/abs/1803.00823) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Checked proof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## Why Olympic badminton organisers changed the draw

At the London 2012 Olympics, some badminton pairs had already qualified for the quarter-finals before they played their last group match. They could see who they would face next. Losing could give them an easier opponent and a better chance of winning gold. Four women’s doubles pairs were disqualified for failing to try to win. For Rio 2016, organisers changed the rules. Pairs finishing second learned their places in a draw after the group matches. That made it harder to choose an opponent by losing. [Rio 2016 official report](https://digital.la84.org/digital/api/collection/p17103coll8/id/97972/download)

The Olympic rule change came before the paper. To see the researchers’ separate finding about who wins the trophy, try two formats with the same four pairs at an imaginary club.

## Start with an ordinary badminton knockout

Four pairs enter your club cup. A and B are evenly matched and always beat C and D. The two weaker pairs are evenly matched with each other. You draw two semifinals at random and the winners play a final. A and B each have a **50%** chance of winning the cup. C and D each have **0%**. To win, either weaker pair would have to beat one of the favorites.

## Change the rules and keep the same four pairs

The four badminton pairs draw their starting slots at random. Here is one possible schedule for the **whole tournament**.

| Match | Who plays |
| --- | --- |
| 1 | A plays B |
| 2 | A plays B again |
| 3 | C plays D |
| 4 | C plays D again |
| 5 | B plays D |

That makes **five matches in total**. In this draw, A and C each play twice, while B and D each play three times. All five results determine how three tickets are shared out. One ticket is drawn to decide the winner. For every possible set of results, changing one of your losses to a win can only keep or increase your ticket count. [Match schedule and ticket rules](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/proofs/arxiv-1803.00823.lean#L20-L39)

Take one possible draw. A and B play each other twice and win once each. C and D also play twice and win once each. B beats D in the last match. In the proof’s schedule where A, C, D, and B draw slots 0 through 3 in that order, **B, C, and D each get a ticket. A gets none.** C and D can both win the cup despite having beaten only each other.

The Python script checks every possible draw and set of results. With the same matchup odds as before, it gives these exact probabilities. [Run the Python example](tournament.py)

| Badminton pair | Ordinary knockout | Five matches and a ticket draw |
| --- | ---: | ---: |
| A or B, each | 1/2 (50.00%) | 17/72 (23.61%) |
| C or D, each | 0 (0.00%) | 19/72 (26.39%) |

## What to check before running the club cup

If your club uses groups, pick a pair that is already through and write down its next opponent after a win and after a loss. That shows whether a loss can buy an easier route. To check who the format tends to reward, give your candidate formats the same estimated matchup odds and compare how often each pair wins the cup. The five-match example gives you a known answer for testing that calculation before you rely on it.

From the repository root, run `python tournament-design/tournament.py`. The script also checks a version where the first-ranked pair is favored against every opponent and upsets can happen. [Python example](tournament.py)

FIFA faced a related choice for the 2026 men’s World Cup. It chose twelve groups of four over sixteen groups of three. One reason it gave was to reduce the risk of teams cooperating on a result that suited them both. Rio’s rule change predates the paper, and FIFA’s announcement gives no indication that it used the paper. These cases show who makes these decisions and what is at stake. [FIFA’s explanation](https://www.fifa.com/en/articles/date-set-for-2026-world-cup-final-canada-mexico-usa)

For a forecaster’s view of a tournament whose rules are already set, see [How the Indian Wells draw changed the title odds](sports-betting.md).
