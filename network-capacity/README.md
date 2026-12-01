# Can two sensors share a three-bit radio link?

This teaching example gives a relay an invented budget of three payload bits per pair of readings. A developer can use it to test what network-planning software tells a user when a proposed link rate passes a mathematical check. [Worked planner example](research-background/README.md#what-should-network-planning-software-tell-its-user) · [Python planner check](planner_check.py)

Imagine two sensors connected to the relay. On each tick, each sensor produces two fresh bits. The relay reads both sensors and prepares two reports. A control room needs both reports, has no sensor readings of its own, and can receive only three bits per tick. Could clever encoding make the reports fit?

A network planner wants to catch an impossible bandwidth promise before anyone builds the radio. In this worked example the basic information checks let three bits pass. A stronger check proves the reports together need **at least 3⅓ bits per tick**. That rules out the proposed link even if the relay batches many ticks together. The example assumes independent ticks, a noiseless link, and lossless recovery. The numbers describe an invented design brief.

## What the relay has to deliver

Call the readings C and D and the reports A and B. **Entropy** measures how much information a value carries. Two independent fair bits have two bits of entropy. Two copies of the same fair bit have just one bit between them. Whether a three-bit link is enough depends on how much the two reports overlap.

The brief specifies the following joint entropies in bits per tick. “Together” counts shared information only once.

| Which values do we look at together? | Information required |
| --- | ---: |
| Any one reading or report | 2 bits |
| Both independent readings, C and D | 4 bits |
| Either report with either reading | 3 bits |
| Any three values, or all four | 4 bits |
| Both reports, A and B | To be determined |

These requirements can be met. For example, let report A take the first bit from each sensor and report B take the second bit from each. Sending both reports uses four bits. The design question is whether another encoding could squeeze that down to three while keeping the same requirements.

## Run the link check

From the repository root, run this standard-library Python example.

```sh
python network-capacity/relay_bound.py
```

The script sets the joint information in the reports to three bits and checks every subset against the basic Shannon rules. These say, for example, that adding another reading cannot reduce the total information, and that information shared by two groups cannot be counted twice. The proposed numbers pass every one of those checks.

Next the script applies a published four-variable inequality from Dougherty, Freiling and Zeger. For this brief, if the reports together carry *x* bits, the inequality simplifies to **3x − 10 ≥ 0**. At three bits, the left side is −1. No lossless encoder can meet that specification. The engineer can reject the three-bit proposal, or change which reports the control room needs. The calculation leaves a gap between the lower bound of 3⅓ and the working four-bit design. [Python calculation](relay_bound.py) · [Dougherty, Freiling and Zeger, Theorem 10](https://arxiv.org/abs/1104.3602)

## What the new Lean proof contributes

Researchers already use entropy bounds to study how much independent information can reach several destinations over shared links. The stronger inequality used above also predates Lean. What Yohsuke Takahashi proved in Open Math Agents concerns the limits of that whole approach. Four quantities have 15 nonempty groups whose joint entropies you can record. Even allowing limits of possible profiles, **no finite combination of polynomial equality and inequality tests describes exactly all feasible profiles**. The Lean proof verifies a family of the older inequalities along the way. The script uses one member of that family. [Network coding capacity research](https://arxiv.org/abs/1201.1062) · [Original Lean problem](https://github.com/lefttosolve2/open-math-agents/blob/d2439b57ea/statements/itp-entropy-region.lean) · [Merged Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/34235)

The industry opportunity is a capacity-planning tool that tells engineers what its answer means. A violated inequality can rule out a proposed rate. A working encoder can establish a rate the link can carry. When those bounds differ, the tool can show the remaining uncertainty. This relay illustrates that decision with exact numbers. The new theorem explains why a planner covering arbitrary four-variable profiles should expect limits to any fixed collection of polynomial checks.

[Read the research background and the November 2026 Lean result](research-background/README.md).
