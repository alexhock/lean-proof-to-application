# Lean Proof to Application

Left to Solve is an open project where contributors use Lean, a proof assistant, to verify solutions to mathematical problems. This repository turns selected results from that project into runnable Python examples that show where the math could help in practice. [Left to Solve](https://lefttosolve.com/) · [Source repository](https://github.com/lefttosolve2/open-math-agents)

Each solution has its own folder with code you can run and a plain-language article explaining what Lean verified, who could use the result, and what they could test or decide with it. The first example uses a four-pair badminton tournament to show how the rules can give weaker entrants better odds of winning the title.

## Tournament design

The [tournament design example](tournament-design/) audits a four-player tournament. Under the original Lean model, each of the two stronger players wins the title **23.61%** of the time. Each of the two weaker players wins it **26.39%** of the time. The Python script reproduces these odds exactly and compares them with a randomly drawn knockout.

```sh
python tournament-design/tournament.py
```

Requires Python 3.12 or later and uses only the standard library. The output includes a second scenario where one player is favored in every head-to-head matchup.

- [Tournament design write-up](tournament-design/README.md)
- [Sports betting application](tournament-design/sports-betting.md)
- [Python example](tournament-design/tournament.py)
- [Original Lean problem](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/arxiv-1803.00823.lean) · [Merged disproof](https://github.com/lefttosolve2/open-math-agents/pull/14496)

## Network capacity

When should network-planning software label a proposed rate achievable? A relay example exercises three answers: impossible at three bits per pair, unresolved at 3½, and achievable at four. [Developer example](network-capacity/research-background/README.md#what-should-network-planning-software-tell-its-user) The example explains how the four-variable entropy proof relates to the limits of network capacity planning. [Worked relay example](network-capacity/README.md) · [Python calculation](network-capacity/relay_bound.py)

```sh
python network-capacity/relay_bound.py
```
