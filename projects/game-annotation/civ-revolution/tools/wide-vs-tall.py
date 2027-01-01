"""
wide-vs-tall.py -- how much does expanding beat growing one city, and from when?

Both sides play their best: for each horizon the model finds the plan with the most total trade
(the thing that becomes science) by exact dynamic programming. "Tall" is the same game with
Settlers switched off, so a weak tall plan can't flatter wide.

Each turn every citizen works food, production or trade (2 each). Production buys a Settler or a Library
(doubles the city's trade, so read trade as science). Cities don't compete for anything, so a new city's value simply adds on. That
is what makes the exact answer possible, and it is also the main thing that flatters wide: see LIMITS.

Turn order ASSUMED: yields, then completion, then growth. Production left over after a build is lost (ASSUMED).

Run:  py -3 wide-vs-tall.py            the full report (about a minute)
      py -3 -m pytest test_wide_vs_tall.py
"""
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace

import numpy as np

import civrev_rules as R

LIMITS = """LIMITS. Leaving these out flatters wide: limited land, enemies, happiness, anything that makes cities compete.
Leaving this out hurts tall: later buildings. Direction unknown: resources, wonders, Great People, spending gold.
Research isn't modelled, so the trade a plan collects never has to pay for the techs it uses. Republic before about
turn 22 can't be earned from trade alone; Rome starts with it."""


@dataclass(frozen=True)
class Scenario:
    horizon: int = 40
    settle: bool = True
    republic_from: int = 0        # first turn with Republic; a large number means never
    limit: int = 8                # population where food growth stops
    tiles: int = 20               # workable tiles; 20 needs a Courthouse, given free (favours tall)
    food_tile: int = R.FOOD_PER_CITIZEN
    production_tile: int = R.PRODUCTION_PER_CITIZEN
    travel: int = 2               # turns from a finished Settler to a working city, ASSUMED
    medieval_from: int = 10**6    # from this turn new cities start with 3 people, not 2
    city_trade: int = 0           # flat trade per city per turn, like Literacy's '+1 science in every city'
    city_trade_from: int = 20     # first turn of that bonus
    settler_cost: int = R.SETTLER_COST
    library_cost: int = R.LIBRARY_COST
    survive: float = 1.0          # chance that a new city is kept
    last_settle: int = 10**6      # no Settlers finished after this turn (stands in for running out of land)
    generations: int | None = None  # None = new cities can settle too; 1 = only the capital can


def _shift(a, k, axis):
    """a moved so that index i reads i+k, clamped at the edge."""
    idx = np.minimum(np.arange(a.shape[axis]) + k, a.shape[axis] - 1)
    return np.take(a, idx, axis=axis)


def _born(s, turn):
    return min(R.founding_population(1 if turn >= s.medieval_from else 0), s.limit)


def _flat(s, turn):
    return s.city_trade if turn >= s.city_trade_from else 0


def _solve_layer(s, can_settle, child, keep):
    """Value of one city (and its descendants) from each turn. child: value of a city founded at turn t, or
    None when children follow the same rules as this city. Returns (new-city value by turn, all values)."""
    P = s.limit
    H = max(s.settler_cost, s.library_cost) + 1
    F = R.food_to_grow(P, 0) + 1
    food, prod, trade = s.food_tile, s.production_tile, R.TRADE_PER_CITIZEN
    new = np.zeros(s.horizon + s.travel + 3)
    V = np.zeros((2, P + 1, F, H))
    history = {s.horizon: V} if keep else None
    fi = np.arange(F)
    for t in range(s.horizon - 1, -1, -1):
        g = R.growth_factor(t)
        # after growth: value of holding (library, population, food, production) at the end of turn t
        grown = np.empty_like(V)
        for p in range(1, P + 1):
            need = g * p
            ready = fi >= need
            if p < P:
                grown[:, p] = np.where(ready[None, :, None], V[:, p + 1][:, np.maximum(fi - need, 0)], V[:, p])
            else:
                grown[:, p] = V[:, p]
        nv = np.zeros_like(V)
        takes = R.settler_population(t >= s.republic_from)
        offspring = (new if child is None else child)[min(t + 1 + s.travel, s.horizon)] * s.survive
        for lib in (0, 1):
            for p in range(1, P + 1):
                best = grown[lib, p].copy()
                if can_settle and p > takes and t <= s.last_settle:
                    alt = grown[lib, p - takes][:, :1] + offspring
                    best[:, s.settler_cost:] = np.maximum(best[:, s.settler_cost:], alt)
                if not lib:
                    best[:, s.library_cost:] = np.maximum(best[:, s.library_cost:], grown[1, p][:, :1])
                # place the citizens one at a time: this covers every split between the three jobs
                for _ in range(min(p, s.tiles)):
                    best = np.maximum(np.maximum(_shift(best, food, 0), _shift(best, prod, 1)), best + trade * (1 + lib))
                nv[lib, p] = best + _flat(s, t)
        V = nv
        new[t] = V[0, _born(s, t), 0, 0]
        if keep:
            history[t] = V
    return new, history


def solve(s, keep=False):
    """Most total trade by the horizon, starting from one founding-size Ancient city on turn 0."""
    if not s.settle or s.generations is None:
        new, hist = _solve_layer(s, s.settle, None, keep)
    else:
        child, _ = _solve_layer(s, False, None, False)
        for _ in range(s.generations - 1):
            child, _ = _solve_layer(s, True, child, False)
        new, hist = _solve_layer(s, True, child, keep)
    return (new[0], hist) if keep else new[0]


def replay(s):
    """Play the best plan forward and report (turn, cities, population, trade so far). Same-rules scenarios only."""
    assert s.generations is None and s.survive == 1.0
    total, hist = solve(s, keep=True)
    cities, arriving, rows, earned = [(0, _born(s, 0), 0, 0)], [], [], 0
    for t in range(s.horizon):
        cities += [(0, _born(s, t), 0, 0) for when in arriving if when == t]
        arriving = [w for w in arriving if w != t]
        g, takes, after = R.growth_factor(t), R.settler_population(t >= s.republic_from), []
        F, H = hist[t].shape[2], hist[t].shape[3]
        for lib, p, f, h in cities:
            target, found = hist[t][lib, p, f, h], None
            w = min(p, s.tiles)
            for a in range(w + 1):
                for c in range(w - a + 1):
                    gain = (w - a - c) * R.TRADE_PER_CITIZEN * (1 + lib) + _flat(s, t)
                    f1, h1 = min(f + s.food_tile * a, F - 1), min(h + s.production_tile * c, H - 1)
                    options = [(lib, p, h1, 0)]
                    if s.settle and h1 >= s.settler_cost and p > takes and t <= s.last_settle:
                        options.append((lib, p - takes, 0, 1))
                    if not lib and h1 >= s.library_cost:
                        options.append((1, p, 0, 0))
                    for l2, p2, h2, out in options:
                        p3, f3 = (p2 + 1, f1 - g * p2) if f1 >= g * p2 and p2 < s.limit else (p2, f1)
                        v = gain + hist[t + 1][l2, p3, f3, h2]
                        land = t + 1 + s.travel
                        if out and land < s.horizon:
                            v += hist[land][0, _born(s, land), 0, 0]
                        if abs(v - target) < 1e-9:
                            found = (gain, (l2, p3, f3, h2), out)
                            break
                    if found:
                        break
                if found:
                    break
            assert found, "the plan can't be replayed, so the solver is wrong"
            earned += found[0]
            after.append(found[1])
            if found[2]:
                arriving.append(t + 1 + s.travel)
        cities = after
        rows.append((t + 1, len(cities), sum(c[1] for c in cities), earned))
    assert abs(earned - total) < 1e-6, (earned, total)
    return rows


def _pair(s):
    return solve(s), solve(replace(s, settle=False))


def report():
    horizons = (20, 25, 30, 35, 40, 45, 50, 60)
    starts = {"Republic from turn 0 (Rome)": 0, "no Republic": 10**6}
    variants = {
        "base": {},
        "Settler costs 40": {"settler_cost": 40},
        "Settler costs 60": {"settler_cost": 60},
        "food tiles give 1": {"food_tile": 1},
        "production tiles give 1": {"production_tile": 1},
        "travel 5 turns": {"travel": 5},
        "half of new cities lost": {"survive": 0.5},
        "no settling after turn 15": {"last_settle": 15},
        "only the capital settles": {"generations": 1},
        "growth stops at 16": {"limit": 16},
        "growth stops at 31": {"limit": 31},
    }
    jobs = {("when", n, h): Scenario(republic_from=r, horizon=h) for n, r in starts.items() for h in horizons}
    jobs |= {("var", v, n, h): Scenario(republic_from=r, horizon=h, **kw)
             for v, kw in variants.items() for n, r in starts.items() for h in (40, 60)}
    with ProcessPoolExecutor(max_workers=8) as ex:
        res = dict(zip(jobs, ex.map(_pair, jobs.values())))

    def cell(*k):
        w, t = res[k]
        return f"{w / t:7.2f}x"

    print("Total trade by turn N, best wide plan / best tall plan. 1.00x = settling adds nothing.\n")
    print("1. By horizon")
    print("   " + " " * 30 + "".join(f"{'T' + str(h):>8}" for h in horizons))
    for n in starts:
        print(f"   {n:30}" + "".join(cell("when", n, h) for h in horizons))
    print("\n2. Changing one assumption" + " " * 12 + "Rome T40     T60   no Republic T40     T60")
    for v in variants:
        rome, none = starts
        print(f"   {v:30}{cell('var', v, rome, 40)}{cell('var', v, rome, 60)}{'':10}"
              f"{cell('var', v, none, 40)}{cell('var', v, none, 60)}")
    print("\n3. Rome's best plan for turn 60: cities / people / trade so far")
    wide, tall = replay(Scenario(horizon=60)), replay(Scenario(horizon=60, settle=False))
    for (t, c, p, e), (_, _, p2, e2) in zip(wide, tall):
        if t % 10 == 0:
            print(f"   turn {t:2}: wide {c:3} / {p:3} / {e:5}    tall 1 / {p2:2} / {e2:4}")
    print("\n" + LIMITS)


if __name__ == "__main__":
    report()
