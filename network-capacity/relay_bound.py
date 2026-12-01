"""Audit a proposed shared link using four-variable entropy bounds, in bits."""

from fractions import Fraction
from itertools import combinations, product


def subsets(items):
    for size in range(len(items) + 1):
        for group in combinations(items, size):
            yield frozenset(group)


GROUPS = tuple(subsets("ABCD"))


def proposed_profile(joint_ab):
    """A and B are reports. C and D are independent two-bit sensor readings."""
    by_size = (0, 2, 3, 4, 4)
    h = {group: by_size[len(group)] for group in GROUPS}
    h[frozenset("CD")] = 4
    h[frozenset("AB")] = joint_ab
    return h


def passes_shannon(h):
    # Entropy is monotone and submodular, and the empty set has entropy zero.
    return h[frozenset()] == 0 and all(
        (not x <= y or h[x] <= h[y])
        and h[x] + h[y] >= h[x | y] + h[x & y]
        for x, y in product(GROUPS, repeat=2)
    )


def dfz_margin(h):
    def shared(x, y, given=""):
        def entropy(labels):
            return h[frozenset(labels)]

        return (entropy(x + given) + entropy(y + given)
                - entropy(given) - entropy(x + y + given))

    # Direction at s=1 in the Lean proof. A valid profile has margin >= 0.
    return (2 * shared("A", "B", "C") + shared("A", "B", "D")
            + shared("A", "C", "B") + shared("B", "C", "A")
            + shared("C", "D") - shared("A", "B"))


def main():
    for bits in (3, 4):
        profile = proposed_profile(bits)
        print(f"H(A,B) = {bits} bits: Shannon checks = {passes_shannon(profile)}, "
              f"stronger inequality margin = {dfz_margin(profile):+} bits")

    # All coordinates except H(A,B) are fixed, so the margin is affine in it.
    at_three = dfz_margin(proposed_profile(3))
    slope = dfz_margin(proposed_profile(4)) - at_three
    bound = 3 - Fraction(at_three, slope)
    print(f"Shared link needs at least {bound} bits per reading pair on average.")


if __name__ == "__main__":
    main()
