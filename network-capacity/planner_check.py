"""Regression example for a capacity planner under the relay_bound design brief."""

from collections import Counter
from fractions import Fraction
from itertools import product

from relay_bound import GROUPS, dfz_margin, proposed_profile


def verified_code_rate():
    """Check the actual report mapping on all 16 equally likely source inputs."""
    rows = []
    for c, d in product(range(4), repeat=2):
        a = (c >> 1, d >> 1)
        b = (c & 1, d & 1)
        packet = a + b
        if len(packet) != 4 or (packet[:2], packet[2:]) != (a, b):
            raise ValueError('Four-bit receiver cannot recover both reports')
        rows.append(dict(A=a, B=b, C=c, D=d))

    # Each marginal must be uniform over exactly 2**H outcomes in this code.
    required = proposed_profile(4)
    for group in GROUPS:
        counts = Counter(tuple(row[key] for key in sorted(group)) for row in rows)
        if len(counts) != 2 ** required[group] or len(set(counts.values())) != 1:
            raise ValueError("Encoder misses the entropy requirement for " + str(group))
    return 4


def assess(budget, code_rate):
    # With this brief the inequality margin is 3*x - 10, increasing in H(A,B).
    # A lossless link at this budget needs H(A,B) <= budget.
    if dfz_margin(proposed_profile(budget)) < 0:
        return "Impossible: the required information exceeds the link budget."
    if budget >= code_rate:
        return "Achievable: a checked encoder fits the budget."
    return "Unresolved: the bound permits it, but the checked encoder needs more."


if __name__ == "__main__":
    rate = verified_code_rate()
    for budget in (3, Fraction(7, 2), 4):
        print(f"{budget} bits per reading pair -> {assess(budget, rate)}")
