"""Reproduce the five-match Lean counterexample and compare a knockout.

The schedule, lottery, and original matchup matrix come from Open Math Agents.
See NOTICE for attribution.
"""

from fractions import Fraction
from itertools import permutations, product
from math import prod

PLAYERS = range(4)
DRAWINGS = tuple(permutations(PLAYERS))
MATCHES = ((0, 3), (0, 3), (1, 2), (1, 2), (2, 3))
OUTCOMES = tuple(product((False, True), repeat=len(MATCHES)))

# Each tuple allocates three title-lottery tickets across roles 0 through 3.
# The key counts the first two roles' wins and records the last match winner.
TICKETS = {
    (0, 1, False): (0, 1, 0, 2),
    (0, 1, True): (0, 2, 0, 1),
    (1, 0, False): (2, 0, 1, 0),
    (1, 0, True): (1, 0, 2, 0),
    (1, 1, False): (0, 1, 1, 1),
    (1, 1, True): (1, 0, 1, 1),
    (1, 2, True): (1, 1, 1, 0),
    (2, 1, False): (1, 1, 0, 1),
}
DEFAULT_TICKETS = {False: (2, 1, 0, 0), True: (1, 2, 0, 0)}


def title_tickets(results):
    first, second, third, fourth, last = results
    return TICKETS.get((first + second, third + fourth, last), DEFAULT_TICKETS[last])


def match_matrix(within_tier, across_tiers):
    """Return P[i][j], the probability that player i beats player j."""
    rows = [[Fraction(1, 2) for _ in PLAYERS] for _ in PLAYERS]
    for i in PLAYERS:
        for j in range(i + 1, len(PLAYERS)):
            chance = within_tier if i // 2 == j // 2 else across_tiers
            rows[i][j] = chance
            rows[j][i] = 1 - chance
    return rows


def five_match_probabilities(matrix):
    totals = [Fraction(0) for _ in PLAYERS]
    for roles in DRAWINGS:
        for results in OUTCOMES:
            match_chances = []
            for (left, right), left_won in zip(MATCHES, results):
                winner, loser = (left, right) if left_won else (right, left)
                match_chances.append(matrix[roles[winner]][roles[loser]])
            chance = prod(match_chances) / len(DRAWINGS)
            for role, tickets in enumerate(title_tickets(results)):
                totals[roles[role]] += chance * Fraction(tickets, 3)
    return totals


def knockout_probabilities(matrix, drawings=DRAWINGS):
    """Average knockout title odds over the supplied, equally likely draws."""
    totals = [Fraction(0) for _ in PLAYERS]
    for a, b, c, d in drawings:
        for (left, left_out), (right, right_out) in product(
            ((a, b), (b, a)), ((c, d), (d, c))
        ):
            chance = matrix[left][left_out] * matrix[right][right_out] / len(drawings)
            totals[left] += chance * matrix[left][right]
            totals[right] += chance * matrix[right][left]
    return totals


def verify_match_incentives():
    """Compare lottery tickets after flipping each possible match loss to a win."""
    for results in OUTCOMES:
        losing_tickets = title_tickets(results)
        if sum(losing_tickets) != 3 or min(losing_tickets) < 0:
            raise ValueError("Each result must allocate exactly three tickets.")
        for index, (left, right) in enumerate(MATCHES):
            if results[index]:
                continue
            flipped = results[:index] + (True,) + results[index + 1:]
            winning_tickets = title_tickets(flipped)
            if winning_tickets[left] < losing_tickets[left] or (
                winning_tickets[right] > losing_tickets[right]
            ):
                raise ValueError("A win reduced a player's title chances.")


def print_comparison(title, matrix):
    print(f"\n{title}")
    print(f"{'Player':<10} {'Five matches + lottery':>24} {'Random knockout':>24}")
    five_match = five_match_probabilities(matrix)
    knockout = knockout_probabilities(matrix)
    for player, five, single in zip("ABCD", five_match, knockout):
        five_text = f"{five} ({five:.2%})"
        single_text = f"{single} ({single:.2%})"
        print(f"{player:<10} {five_text:>24} {single_text:>24}")


def print_tennis_draw_comparison():
    # Rows and columns are A, B, C, D. Each entry is a match win percentage.
    percentages = (
        (50, 55, 60, 95),
        (45, 50, 55, 90),
        (40, 45, 50, 80),
        (5, 10, 20, 50),
    )
    matrix = [[Fraction(chance, 100) for chance in row] for row in percentages]
    before = knockout_probabilities(matrix)
    after = knockout_probabilities(matrix, drawings=((0, 2, 1, 3),))

    print("\nTennis knockout: before and after the draw")
    print(f"{'Player':<10} {'Before (all draws)':>24} {'After (A-C and B-D)':>24}")
    for player, prior, fixed in zip("ABCD", before, after):
        print(f"{player:<10} {prior:>24.2%} {fixed:>24.2%}")


if __name__ == "__main__":
    verify_match_incentives()
    print("Match incentives verified for every possible result.")
    lean_matrix = match_matrix(Fraction(1, 2), Fraction(1))
    sensitivity_matrix = match_matrix(Fraction(51, 100), Fraction(99, 100))
    print_comparison("Match probabilities from the Lean proof", lean_matrix)
    print_comparison("Sensitivity check: A favored in every match", sensitivity_matrix)
    print_tennis_draw_comparison()
