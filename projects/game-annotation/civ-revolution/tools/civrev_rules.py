"""
civrev_rules.py -- the CivRev city rules the models run on, each with its source and confidence.

Target: Xbox 360, patch 1.3. Sources are listed in ../evidence.md.
  code   = read from the game's code by rerevved-research (static, not watched in play)
  table  = community tables in raw/
  play   = seen in the real game by Chris
  ASSUMED = not known; the models vary it or say so
"""

FOOD_PER_CITIZEN = 2      # grassland, table
PRODUCTION_PER_CITIZEN = 2  # forest, table
TRADE_PER_CITIZEN = 2     # sea, table

SETTLER_COST = 20         # production, table and Chris; no source shows it changing with the number built
LIBRARY_COST = 40         # production, table; doubles the city's science (not gold); needs Alphabet, which the models ignore
GROWTH_LIMITS = (8, 16, 31)  # code: food growth stops at one of these; what selects it is unknown


def growth_factor(turn):
    """Food needed per citizen. code; play shows 20 food at size 2 on turn 1, so the starting 10 holds there."""
    return 6 if turn >= 60 else 10 - turn // 25


def food_to_grow(population, turn):
    return growth_factor(turn) * population


def settler_population(republic):
    """Citizens a Settler takes; the city must keep at least one. code"""
    return 1 if republic else 2


def founding_population(era=0, new_city_bonus=False):
    """era: 0 Ancient .. 3 Modern. code and play agree."""
    return 2 + era + (1 if new_city_bonus else 0)
