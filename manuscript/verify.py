from itertools import combinations
from math import isqrt


def verify(condition, description, exponent):
    if not condition:
        raise ValueError(f"a={exponent}: {description}")


def check():
    omitted = {
        2: (2, 30, 6, 10),
        3: (3, 40, 5, 24, 6, 20, 10, 12),
        4: (2, 120, 4, 60, 6, 40, 12, 20),
    }
    for exponent in range(2, 200):
        number = 15 << exponent
        if exponent in omitted:
            divisors = {factor for small in range(1, isqrt(number) + 1)
                        if number % small == 0 for factor in (small, number // small)}
            verify(set(omitted[exponent]) <= divisors, "invalid omitted divisor", exponent)
            candidates = list(divisors.difference(omitted[exponent]))
        else:
            odd_parts = (1, 3, 5, 15)
            allowed = {0: (1, 15), 1: odd_parts, 2: ()}
            candidates = [odd << level for level in range(exponent + 1)
                          for odd in allowed.get(min(level, exponent - level), (3, 5))]
        witnesses = set(candidates)
        verify(len(witnesses) == len(candidates), "repeated divisor", exponent)
        verify(all(number % divisor == 0 for divisor in witnesses), "invalid divisor", exponent)
        verify({number // divisor for divisor in witnesses} == witnesses,
               "failure of complementary closure", exponent)
        verify(sum(witnesses) == 2 * number, "incorrect divisor sum", exponent)
        verify({1, number} <= witnesses, "missing endpoint divisor", exponent)
        if exponent in omitted:
            print(f"N={number}: {len(witnesses)} divisors, sum={sum(witnesses)}")
    print("198 witness sets for N = 15 * 2^a, 2 <= a <= 199, satisfy all five checks.")


def carry_example(extreme):
    odd_divisors = (1, 3, 9)
    subsets = [frozenset(subset) for size in range(4)
               for subset in combinations(odd_divisors, size)]
    options = [(sum(subset), sum(9 // divisor for divisor in subset), 1 in subset)
               for subset in subsets]
    frontier = {(0, 9)}
    passing = set()
    for depth in range(15):
        if depth and any(low == high for low, high in frontier):
            passing.add(2 * depth - 1)
        middle_sums = {sum(subset) for subset in subsets
                       if subset == {9 // divisor for divisor in subset}
                       and (not extreme or depth or 1 in subset)}
        if any(2 * high - low in middle_sums for low, high in frontier):
            passing.add(2 * depth)
        if depth == 13:
            last = frontier
        if depth == 14:
            verify(frontier == last and len(frontier) == 166, "frontiers differ", depth)
            break
        frontier = {((low + left_sum) // 2, 2 * high - right_sum)
                    for low, high in frontier for left_sum, right_sum, has_one in options
                    if (not extreme or depth or has_one) and (low + left_sum) % 2 == 0
                    and 0 <= 2 * high - right_sum <= 13}
    verify(passing == {2, *range(6, 29)}, "wrong accepting exponents", 28)
    return passing


def orbit_check(odd_part, exponent, extreme):
    number = odd_part << exponent
    target = 2 * number
    divisors = {odd << level for odd in range(1, odd_part + 1) if odd_part % odd == 0
                for level in range(exponent + 1)}
    if extreme:
        endpoints = {1, number}
        divisors.difference_update(endpoints)
        target -= sum(endpoints)
    reachable = 1
    for divisor in sorted(divisors):
        complement = number // divisor
        if divisor <= complement:
            weight = divisor if divisor == complement else divisor + complement
            if weight <= target:
                reachable = (reachable | (reachable << weight)) & ((1 << (target + 1)) - 1)
    return bool((reachable >> target) & 1)


def crosscheck():
    for extreme in (False, True):
        passing = carry_example(extreme)
        for exponent in range(13):
            verify(orbit_check(9, exponent, extreme) == (exponent in passing),
                   "orbit and carry tests disagree", exponent)
    verify(not any(orbit_check(15, exponent, False) for exponent in range(2)),
           "unexpected smaller exponent for m=15", 0)
    print("For m=9 both carry frontiers stabilize at depth 13 (166 pairs).")
    print("For m=9 both properties hold exactly at a=2 and a>=6.")
    print("Independent orbit subset sums agree for both properties at 0 <= a <= 12.")
    print("For m=15 the orbit subset sums exclude a=0,1.")


if __name__ == "__main__":
    check()
    crosscheck()
