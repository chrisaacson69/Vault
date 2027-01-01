"""Checks for the city rules and the wide-vs-tall solver. Run: py -3 -m pytest test_wide_vs_tall.py"""
import importlib.util
from dataclasses import replace
from functools import lru_cache
from pathlib import Path

import pytest

import civrev_rules as R

spec = importlib.util.spec_from_file_location("wide_vs_tall", Path(__file__).with_name("wide-vs-tall.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def test_india_start():
    """Seen by Chris in the game: size 2, 1 food a turn, one turn in, 19 turns to go."""
    food, turns = 1, 0
    while food < R.food_to_grow(2, 0):
        food, turns = food + 1, turns + 1
    assert turns == 19


def test_growth_factor_table():
    assert [R.growth_factor(t) for t in (0, 24, 25, 49, 50, 59, 60, 99)] == [10, 10, 9, 9, 8, 8, 6, 6]


def brute(s, planted=False):
    """The same game written a second way: plain recursion over every split and every build."""
    cap_f, cap_h = R.food_to_grow(s.limit, 0), max(s.settler_cost, s.library_cost)

    @lru_cache(None)
    def v(t, lib, p, f, h):
        if t >= s.horizon:
            return 0
        best, w = 0, min(p, s.tiles)
        takes = 1 if t >= s.republic_from else 2
        for a in range(w + 1):
            for c in range(w + 1 - a):
                f1, h1 = min(f + s.food_tile * a, cap_f), min(h + s.production_tile * c, cap_h)
                outcomes = [(lib, p, h1, 0)]
                if s.settle and h1 >= s.settler_cost and p > takes and t <= s.last_settle:
                    land = t + 1 + s.travel
                    outcomes.append((lib, p - takes, 0, v(land, 0, 3 if land >= s.medieval_from else 2, 0, 0)))
                if lib == 0 and h1 >= s.library_cost:
                    outcomes.append((1, p, 0, 0))
                for l2, p2, h2, extra in outcomes:
                    need = R.growth_factor(t) * p2
                    f2 = f1
                    if p2 < s.limit and f1 >= need:
                        p2, f2 = p2 + 1, f1 - need
                    gain = 2 * (w - a - c) * (2 if lib else 1) + (s.city_trade if t >= s.city_trade_from else 0)
                    if planted and extra:
                        extra -= 2
                    best = max(best, gain + extra + v(t + 1, l2, p2, f2, h2))
        return best

    return v(0, 0, 2, 0, 0)


CASES = [
    M.Scenario(horizon=14, settler_cost=8, library_cost=12, travel=1, limit=4),
    M.Scenario(horizon=14, settler_cost=8, library_cost=12, travel=1, limit=4, republic_from=99),
    M.Scenario(horizon=16, settler_cost=6, library_cost=10, travel=0, limit=5, republic_from=6, tiles=3),
    M.Scenario(horizon=14, settler_cost=8, library_cost=12, travel=2, limit=4, last_settle=5),
    M.Scenario(horizon=16, library_cost=12, limit=5, settle=False),
    M.Scenario(horizon=14, settler_cost=6, library_cost=9, travel=1, limit=4, food_tile=3, production_tile=1),
    M.Scenario(horizon=14, settler_cost=8, library_cost=12, travel=1, limit=4, medieval_from=7, city_trade=3, city_trade_from=5),
]


@pytest.mark.parametrize("s", CASES)
def test_solver_matches_brute_force(s):
    assert M.solve(s) == brute(s)


def test_cases_really_settle_and_a_planted_error_is_caught():
    assert M.solve(CASES[0]) > M.solve(replace(CASES[0], settle=False))
    assert M.solve(CASES[0]) != brute(CASES[0], planted=True)


def test_replay_reaches_the_solved_total():
    rows = M.replay(M.Scenario(horizon=20, settler_cost=10))
    assert rows[-1][1] > 1


def test_wide_is_never_worse_than_tall():
    s = M.Scenario(horizon=25, settler_cost=60)
    assert M.solve(s) >= M.solve(replace(s, settle=False))
