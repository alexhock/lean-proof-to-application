# Lean Proof to Application

Runnable examples that take a result proved in Lean and show what it changes in a real decision.

## Tournament design

The [tournament design example](tournament-design/) audits a four-player tournament. Under the original Lean model, each of the two stronger players wins the title **23.61%** of the time. Each of the two weaker players wins it **26.39%** of the time. The Python script reproduces these odds exactly and compares them with a randomly drawn knockout.

```sh
python tournament-design/tournament.py
```

Requires Python 3.12 or later and uses only the standard library. The output includes a second scenario where one player is favored in every head-to-head matchup.

- [Blog post](tournament-design/blog.md)
- [Python example](tournament-design/tournament.py)
- [Original Lean problem](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Merged disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)
