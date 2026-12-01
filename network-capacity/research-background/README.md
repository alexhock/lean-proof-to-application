# How much information can four messages share?

## The original research question

Imagine two sensors that each send one bit. If they always send the same bit, a relay can send one copy and the receiver can reconstruct both readings. If the sensors produce independent, equally likely bits, the receiver needs two bits to learn both. Engineers call the amount of information in the readings together their **joint entropy**. It matters when several messages must share a link with limited bandwidth. [Network coding capacity research](https://arxiv.org/abs/1201.1062)

Now consider four messages. There are 15 ways to select one or more of them. For each selection, write down how much information it carries. Researchers wanted to know which lists of 15 numbers could come from real messages. An answer would help network planners spot impossible proposals, such as two reports that supposedly fit through a link because the design assumes more overlap than their contents allow. [Original Lean problem and research question](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/itp-entropy-region.lean)

In 1998, Zhen Zhang and Raymond Yeung showed that a list can pass every basic Shannon inequality and still be impossible for four messages. In 2007, František Matúš went further. Even if you include lists that real messages can approach arbitrarily closely, no finite set of **linear** inequalities captures them all. A question remained. Could a finite collection of more flexible rules, using polynomials that can multiply or square the numbers, succeed? [Zhang and Yeung’s paper](https://www.cs.cornell.edu/courses/cs783/2007fa/papers/ZYnonShannon.pdf) · [Research history and formal statement](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/itp-entropy-region.lean)

## What the agent-assisted Lean proof established

The November 2026 Open Math Agents submission credits Yohsuke Takahashi working with OpenAI Codex. Their Lean proof answers the polynomial question **no**. Even allowing combinations of polynomial equations and inequalities, any finite description of that kind will miss some possible lists or admit some impossible ones. Mathematicians express this by saying that the closed four-variable entropy region is *not semialgebraic*. [Merged submission](https://github.com/lefttosolve2/open-math-agents/pull/34235) · [Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/proofs/itp-entropy-region.lean)

The proof zooms in on one slice of the region. Earlier information inequalities squeeze that slice into a strip that narrows extremely quickly. The proof also constructs actual distributions with points extending along the strip. It shows that no region described by finitely many polynomial tests can have both properties. The project records three independent recompilations and definition checks on 28 November 2026 and invites further expert review. [Project review record, entry itp-entropy-region](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/data/status_overrides.json)

## What should network-planning software tell its user?

Imagine you maintain a planner that checks whether two reports will fit across a shared link. A colleague proposes displaying “achievable” whenever all the information inequalities in the solver pass. You need a release test for that decision. Use the relay brief, where the lower bound is 3⅓ bits per reading pair and an explicit encoder uses four. Run the example from the repository root. [Relay requirements and bound](../README.md) · [Planner example](../planner_check.py)

```sh
python network-capacity/planner_check.py
```

| Link budget | Planner result | Evidence shown to the user |
| --- | --- | --- |
| 3 bits per pair | Impossible | The required reports carry at least 3⅓ bits per pair. |
| 3½ bits per pair on average | Unresolved | This budget clears the bound. The available encoder uses four bits. |
| 4 bits per pair | Achievable | The example checks a four-bit encoder against every possible source input and the receiver can recover both reports. |

The middle row catches the software bug. If a solver update returns “achievable” there solely because the bound passed, it has promised more than it verified. A better encoder or a tighter bound could change that answer. The older inequality supplies the numerical lower bound. The Lean theorem explains why a developer who intends to cover arbitrary four-message entropy profiles cannot close every such gap by adding finitely many polynomial tests. Particular networks can still have exact solutions. [Checked proof](https://github.com/lefttosolve2/open-math-agents/pull/34235)
