---
status: completed
created: 2026-12-08
---
# Session log: NA1, why the stalls: churn, not the cap; the switch point; the loss stories; skill 3; the bribe and its price (2026-12-08)

Continues [training and the Give calculated](./2026-12-07-na1-training-gifts.md) (#133, 88.0%). The numbers are in **`na1-decompiler/docs/synthesis-frontier.md` #134-#149**; this log is the map.

**Links:** [previous session](./2026-12-07-na1-training-gifts.md), [Derive or Measure](../research/philosophy/epistemology/derive-or-measure.md), [changelog](./CHANGELOG.md)

## What happened
- **Chris's guess: the cap.** *Maybe the predictor sees the goal is past the cap, so it never hires; those need several attacks to bring the goal under it.*
  - Every attack predictor does drop a target whose line is over the source's header.
  - A census of every border pair at each season's end (`na1sim.stall`, read-only; all replays reproduce their race rows) says it rarely binds: **93% of stalled seasons in the old-age losses had a target in reach**, 1% a true wall.
- **Why we can't hire.** Chris: *a solo fief might have to hire over several years; depots can refill gold several times a year; it is a matter of coordinating the hires and sends.*
  - The front fief short of its line buys once a year, and no gold is Sent to it in 77% of those years.
  - The stalled empire is 3 fiefs, all front: there are no depots to coordinate.
  - The predictor is not the block either: an attack line stands in 73.5% of stalled seasons, and men do reach it.
- **Where the men go: churn.** In the stalls we take 0.53 fiefs a year and lose 0.37.
  - 65% of the fiefs lost fall within a season of our conquest, three in four to the clan we took them from.
  - 54% of stall conquests left the prize COMING (the AI aiming at it), and 79% of those fell within a season.
- **The stale price.** The planner priced a COMING prize as kept a year 76% / 57% of the time (2-4 / 5-8 fiefs), from round 2's games on an older player. Re-measured on 240 games of the current one (4,282 conquests): **31% / 37%**.
  - The new table (`RISK_ROUND3`): **+6 of 1,920 and +7 of 960 on the holdout**; old-age losses 43 → 37 and 22 → 14.
  - Promoted. **The preset is now 88.3%** (1,695 of 1,920; holdout 88.2%).
- **The hole: null.** Chris: *if a frontline fief overextends, it might create a hole and collapse.*
  - The source fief is lost within a year after a win 9-17% of the time when the prize is left COMING.
  - Pricing that: +5 of 1,920, −4 of 960, so null.
  - As built it also counted the background: a border fief that launched nothing is lost within a year 2-3% of the time anyway. It stays off; the netted price is the version to try.

## Takeaways
- **A measured price belongs to the player that generated it.** The hold table was measured on an older player, and the current one keeps a COMING prize about half as often. Why it changed is not traced. If the cause is the player's later changes to which fights it picks, this is the Lucas critique in miniature. Either way, re-measure the hazard tables with each player generation.
- **Measure the hypothesis, then follow the census.** Both hypotheses (the cap, then hire logistics) were measured, and neither was the block. The same census showed where the men went: they are hired and spent on prizes that are lost. Chris: *if you are going to attack, play for keeps unless you cannot.*
- **Net out the background before pricing a hazard.** A rate measured after an action includes what would have happened without it.

## Then: the switch point, calculated (#135)
- **Chris's idea.** The lookahead should be calculated, not simmed: find the year a fief stops booming and switches to army. The code asked a narrower question. `strike_plan` compares "save now" with "give one season, then save" over 8 seasons. MIRR prices an attack as if it were funded now. Neither has a "boom for years, then hire" plan.
- **The first calculation looked big.** On each game's own boom curve, the soonest strike came about 2-2.75 years before the actual first conquest.
- **Measured, it shrank to nothing.** Each constraint cut the gain: upkeep, gold and rice kept apart (Chris's objections), the rice shield and the lone capital's capital line that the attack rule demands, the line's measured drift, and the Summer rice. The calibrated forecast predicts the strike without bias at every horizon, half within ±3 seasons. Its soonest strike is **1567.75 against #134's 1568.0**.
- **In play, neither version of the rung struck sooner on 60 games.** The player strikes when a neighbour dips (the target at a median 40 men), and the MIRR line stands exactly then. **MIRR was already timing the turnover** (Chris: *yay for theory*). The rung (`expand.SWITCH`) is a measured null, not raced, and is kept off as an instrument.
- **Where the losses are.** Of 338 losses in 2,880 games:
  - 83 come before our first turn;
  - 259 fall in years 1-3;
  - start 2 alone is a third (114, 95 of them year-1 invasions by four different neighbours);
  - old age is two boards: starts 15 and 6, 41 of 51.
  - Chris expects a ceiling of 90-92%, so the playable losses are where to look.

## Then: the stories of the losses (#136)
- **Hojo has no exit.** He starts with 70 men, but Imagawa attacks before our first turn. Either it wins, or Hojo holds with about 34 men left and Uesugi finishes him. Turn order and the neighbours' coins decide it (Chris: *bad coin flips and dogpiles*).
- **`na1sim.stories`** replays each loss beside a won game on the same start.
  - Every one of the 258 replays ended as its race row did.
  - The event labels match the ROM's own event code.
- **The early invasions are disasters.** A disaster hit our fief in the three seasons before the fatal attack in **40 of 55** losses in years 2-3. The matched win had one in the same seasons in only 1 of 55, and the loss itself a year earlier in 2 of 55. Most of these are no-exit: 24 had no turn between the disaster and the attack, and the rest faced 2-4 times our men with little gold.
- **Old age is the east.** Takeda and Imagawa account for 41 of the 51. They are still one fief at year 10, beside a rival that out-harvests them twice over. Disasters are barely above the wins. A special start is the candidate.
- **The race reads closer.** `dicerace` now reports the unification year (paired over the games both arms won) and splits the result by start. Both were checked by an independent recomputation. The year measure resolves about a fifth of a year on a full race.

## Then: skill 3 (#137)
- **We have gotten much better.** The #134 player won **818 of 1,920 at skill 3 (42.6%)**. The #57-#62 era won 0-1 of 340.
- **No-out losses grow, as Chris expected.** Losses before our first turn rose from 46 to 75. But **two thirds of skill 3's losses are old age** (735).
- **The lord's life is the deadline.** Wins need 28-40 years. Lords who start at 38-41 (Miyoshi, Takeda, Imagawa) die around game year 30-33, and those starts win only 7-24%. Asai (15) wins 125 of 160.
- **Skill 3 is the tempo bench.** A change in tempo moves far more games there, and by Chris's theory the gain carries down to skill 2.

## Then: the growth race and the bribe (#138)
- **At skill 3 the old-age losses are outgrown in the mid-game.** For years 0-10 they grow like the wins. In years 10-25 they expand at half the speed while their largest rival grows to 30% of the map. It shows by year 15.
- **The battle odds miss the bribe.** The lab's win table uses the men ratio only, so it is overconfident: at skill 2 it predicts 0.93 where we won 0.78. The gap looked like a season effect (Fall). Chris: *combat is season agnostic; harvest brings in gold, so powerful leaders can use all of it for bribes.*
- **Measured, the gate is the whole story.** The bribe gate is open at the start of 18% of our attacks. Those battles win 41-50%, against 85-90% with it shut. With the gate in the model, Fall's effect vanishes.
- **The levers, to be priced on the engine.**
  - Morale past 100 × skill shuts the gate: 530-874 gold or rice at skill 2, about 2,000+ over three turns at skill 3.
  - Spread formation instead of heavy: six targets still get the heavy 1/99 split, the whole army in the one unit a bribe takes.
  - Waiting until the AI has spent its harvest gold.
  - Chris: *there is a price where morale beats men.*

## Then: the price lab (#139)
- **`na1sim.price_lab`** fights each real open-gate attack 40 times on the battle map, five ways at one budget.
- **Morale shuts the bribe; men hold the prize.**
  - At skill 2 (393 attacks): as played 0.72; the budget as men 0.87, keeping 160 men in the prize; as morale 0.94, keeping 126.
  - At skill 3: 0.69 played; 0.90 as men; 0.97 as morale.
- **The price point Chris asked for.** Small armies should take the bribe and bring men. From about 200 men sent, morale wins, and by 12-17 points at 500+.
- **Winter** helps at skill 2 (the bigger army is the gain) and barely at skill 3, where the defender still holds about 800 gold.
- **Spread instead of heavy** is a wash.

## Then: the gate rung and the five levers (#140)
- **The gate rung** (`expand.GATE`, off) Gives to the men before a big strike into an open bribe gate. At skill 3 it won 834 of 1,920 against 818 (z +0.88), with old age 735 → 721. Positive but within noise; it needs a skill-2 race before any promotion.
- **The five levers at one budget.** Chris: *I am having a hard time thinking in 4 dimensions, let alone 5.*
  - Arms are bought through the ROM's own `effect_buy_arms`. They add only 1-4 points: at 6-9 gold a unit the budget buys about 95-178 arms, and each 100 pays only 1-2% of our men.
  - Training adds nothing against a skill gap of about 90 against 930.
  - **The five collapse to two: morale shuts the gate (the win), men hold the prize (the survivors).**

## Then: the rung split, the gate priced, promoted (#141)
Chris: *I think we can try 2/3 and then confirm it with the skill-2 race.*
- **The split.** Under 200 men sent, the rung spends the morale's price on one hire instead; from 200 up, it Gives.
- **The pricing.** The planner's `attack_mirr` now sees the gate it will meet at the strike, and prices the season's wait and the Gives' cost.
- **The races.** At skill 3: +16 of 1,920 (z +0.74), the same as the Gives alone. At skill 2: −3 (z −0.38), unified 0.16 years sooner (z −1.43). The holdout: +0 of 960, 0.24 years sooner. Pooled, skill 2 unifies 0.19 years sooner (z −2.02): borderline, and one of many figures looked at.
- **Promoted** as correct in principle and not shown worse. The new default replays the race rows exactly both ways.
- **Why so small.** An open gate loses about one battle in four (shut, one in twenty), but few game losses run through it: 125 of the 228 skill-2 losses are year-1 invasions, and at skill 3, 717 of 1,086 are old age.

## Then: the campaign, and the second fief (#142)
Chris: *test for what the issue is instead of trying good ideas* … *buying decisions are usually fiscal-year choices.*
- **The campaign.** The switch point's plan for empires of 1-3 fiefs: planned and committed each Fall, one buy a year. Separately, an honest price for the strike's hires.
- **The race, skill 3.** The campaign gained +16 of 1,920 (z +0.73); the honest price lost 18 (z −0.83). Both unify about 0.7 years later among the games both arms won. Neither is promoted.
- **The issue, measured.** The time to the second fief decides the game: +2.54 win points for each year sooner (se 0.24). Whichever arm got there two years or more sooner stayed ahead to unification. *Fell behind and couldn't catch up* is real, and it starts at the second fief. The campaign's +16 is exactly what its 0.3-year gain predicts.
- **Why it is late where it is late.** It is never the dice. The plan sits in army mode for six Falls while its predicted strike recedes a year each year.
- **The forecast audit.** The target's line is projected well. Our men fall behind from the second Fall. Part of that is the price of men, rolled each Spring and rising about 7% a year.
- **Where the men go: nowhere.** Chris: *if we are "losing" men, we need to find out.* The striker's men are conserved between Falls, and when the campaign buys, it buys what the plan said. What is lost is the buys.
  - At the lone capital, 27% of army Falls skip the buy at the rung's morale floor (55).
  - Recruits arrive at morale 40-59, blended by headcount, so a fief built by buying drifts to about 50. Nothing restores it.
  - The blocked Falls sit at 50-54, between the floor and the preset's morale guard (50). There the turn gives the year's gold to the peasants or does nothing.
  - The projection has no morale. Next: the campaign owns its striker's morale.
- **One striker per empire** is right for now (Chris). Several strikers would be win-more, perhaps only for an aging daimyo.

## Then: the campaign's morale, and the ladder's balance (#143)
Chris: *we can give rice to improve morale :) this does slow growth, but prevents revolts.*
- **The fix works as built.** The campaign keeps its striker over the morale floor, and the lone capital now buys at 91% of its army Falls (73% before).
- **The lever moves, the wins don't.** The second fief comes 0.83 years sooner at skill 3 (+26 of 1,920, z +1.21). At skill 2 it is −4; the holdout is −7, with unification 0.47 years later (z +2.82). Not promoted.
- **Where the head start goes:** fresh conquests are taken back. At equal men, they were held at morale 71 against base's 114. Base's fiefs fill to the cap, and the Summer clamp gives the overflow rice to the men. The campaign had been giving its spare rice to the peasants: about 300,000 rice moved from the men to growth.
- **Both extremes are worse.** All spare rice to the men holds the conquests but slows growth (−23, z −2.37). Keeping it for the clamp starves the peasants (−31, z −3.32). Chris's trade, measured: the ladder already balances the two, and the campaign's turns get neither half right.
- **Open.** A campaign at skill 3 only (Chris's call), and the campaign's idle turns handed back to the ladder with the War's gold fenced.

## Then: the campaign keeps the year, the ladder keeps the present (#144, 2026-12-10)
Chris: *I don't think the goal is to always keep morale up, but to invest in it when it is stopping hiring or is more cost effective than more men … we still need to be mindful of the present :)*
- **The split.** The campaign keeps the year's buy and the morale Give that buy needs. Every other turn of its striker goes back to the ladder (rice keep, the Summer clamp, the gifts), with the War's gold hidden from it for the turn. Morale gets invested where it stops a hire (the campaign) or where it beats men (the gate rung at the strike).
- **It wins at both skills.** Skill 2: +14 of 1,920 (z +1.84), unification 0.59 years sooner (z −5.45). Holdout: −1, 0.47 years sooner (z −2.70). Skill 3: +67 (z +3.28), with old age 717 → 649.
- **Why.** The second fief comes 0.78 years sooner, and this time the lead holds to unification (0.56-0.63 years at 8-17 fiefs). The gain is what the exchange rate predicts (+13.7 against +14). Fiefs lost are back at base's level.
- **Promoted.** The campaign is on by default: the preset is 88.9% at skill 2 and 46.9% at skill 3.

## Then: the predictions against what happened (#145, 2026-12-10)
Chris: *I am concerned about the receding strike lines, this seems to be a problem with our predictions … a running total of how far off our predictions are from what happened.*
- **The instrument.** `na1sim.predlog` records each campaign plan and each season's MIRR attack line where the planner makes it, and scores them against the game. The stepper now has a predictions panel: each plan against the fief's actuals, how far re-plans moved the strike, and each strike against its odds. It was republished in place with six games of the #144 player.
- **The striker's plan is right.** A year on, its men are on the projection and its line is close. At skill 3 the strike is slow because the economy is: the line is a median 231 men away, and the plan correctly says four years.
- **The boom years are where it misses.** The ladder's boom builds less gold than the projection assumes: −18 a year on, and −86 two years on when the switch is pushed back. That accounts for the recede: +3.76 seasons a re-plan at skill 3.
- **Skill 3's battle odds are 14 points high** (99% priced, 85% won). At skill 2 they are calibrated.
- **Chris's other points.** Morale against men at 2-3 fiefs: the price lab already says men win as often under about 200 sent. A second striker: no case recorded yet, so measure it with the new log.

## Then: fixing the projections (#146, 2026-12-10)
Chris: *we rely heavily on prediction, so the better we can make this the easier it will be to find improvements.*
- **The turn against the world.** The prediction log now records each planned fief after its turn as well as before. So the projection's error splits into what we did against the plan and what the world did after. In the boom years our own turns are most of it. The world's part is the harvest the missing economy would have bought.
- **The boom forecast** (`BOOM_CAL`, off). Playing the ladder's measured shares fixes skill 3's gold forecast (−87 → +25 twenty seasons on) and cuts the recede a re-plan (+3.76 → +2.30 seasons). It over-projects men and changes no decisions: +18 and −9 games, the second fief at the same time.
- **The receding strikes are retargeting.** When a plan's target falls years late, the fief nearly always struck something else first. Scored on the fief's first strike at any target, near-term plans are on time (median +1 season). The log and the viewer now score plans both ways.
- **Skill 3's battle odds.** The bribe gate is closed now (open in 51 of 1,744 attacks). The missing term is the defender's morale lead: 0.97 → 0.81 → 0.69 at the usual ratio, where the lab says 0.99. Small garrisons are the worst of it.
  - Neither the lead counted as men (the melee formula's shape) nor a logistic fits.
  - A table of the outcomes does, out of sample: 1,554 predicted against 1,535 won, where the lab says 1,676.
- **No change in play from the right odds** (`PWIN_MORALE`, off: −1 and −6 games). The planner sizes by its line, not its odds; it needs a lever at the strike, morale or men, to use them.

## Then: one game viewer from the race rows (#147, 2026-12-10)
Chris: *hook the stepper and timeline directly into results and keep them in sync ... they already take up almost 1 GB.* His choices: replay on demand, capture everything with pricing opt-in, one viewer.
- `na1sim.replay` replays race rows with every recorder on and checks each against its row. Records are cached gzipped, about 43 KB a game, keyed by the row and the code that plays it.
- The **NA1 Game Viewer** artifact puts the macro timeline over the stepper's seasons, with the predictions and pricing panels. It holds 28 games, both skills, all reproducing their rows.

## Then: the opening, and the order of the fixes (#148, 2026-12-10)
Chris, from the viewer's Yamashiro s7006: *a small rice give in Spring that does little when the gold give solves the problem instantly ... could we have gotten loyalty up higher first and done it in one shot?*
- **The Spring turn is the morale guard (#85).** It gives the rice above the men's count first (here 5, +2 morale) and gold only when there is none, and the Give takes the turn. The 43 gold that fixes morale waits until Summer.
- **On draw 0** the preset enters Fall 1561 worth 298 (treasury plus the next harvest). The alternatives:
  - gold to the men, then the tax straight to 55: 438;
  - 45 gold to the peasants (loyalty 68), then one riot-free jump to 55: 474. This leaves morale under the revolt line for three seasons.
  - all the Summer rice to the peasants: invaded on four draws of four, since the army starves at the harvest and Fall finds no rice.
- **The tax.** `pct_op` floors, so small raises cost nothing at the riot line (Chris's free last 2%). A one-shot 20 → 55 is safe only from loyalty 68.
- **`na1sim.opening`** searches the first six turns on one board over 20 draws, with riots and losses counted.
- **The search on Yamashiro s7006** (1,105 plans): morale first, then the tax to 55 before the first harvest, then the peasants. Over 200 full games the best scripted opening wins 142 against the preset's 125 (z +2.16) and unifies about 3 years sooner.
  - **The revolt kills, the riot does not.** Every jump made after morale was fixed saw one riot in 20 games and lost none. Loyalty first, with morale left at 36 for three seasons, lost 5 of 20.
  - **Keep some gold in Fall.** Chris's own plan gave all of it to the peasants and lost the draw a Winter attack decided: the planner has no reset button.

## Then: the opening's rules on every start (#149, 2026-12-11)
Chris: *let's race them and see what pops up ... it is likely it won't affect all of the starts as Yamashiro was special.*
- **Only Yamashiro moves.** The player's opening stats are fixed by the scenario, and Yamashiro alone starts under the riot and revolt lines (loyalty 38, morale 36).
  - The pair, morale in one Give and the tax before the first harvest, wins Yamashiro +19 of 160 at skill 3 and +15 at skill 2. The other 11 starts net −3 and −2.
  - Holdout, on fresh boards: +54 of 400 at skill 3 (z +4.28) and +23 at skill 2 (z +3.26). **Promoted.**
  - Traced: the preset's 5-rice Give leaves morale at 38. A Spring revolt costs 31 of 52 men, and Yamato takes the fief in Summer. The gold Give reaches 50 on turn 1.
- **Gifts before the tax reach the second fief sooner and lose games** (−20 at skill 2, z −1.99). The extra losses are year-one invasions of an empty treasury: the gifts spend the gold the threat hire needs, #115's finding again. Gifting through #115's reserve stops those invasions and loses the speed too (−21 at skill 2; the second fief 0.3 years later at skill 3).
- **Why: the tax drain is a percentage.** A raise of Δ points takes Δ% of loyalty and of wealth (`pct_op`), so a gift made before a 20 → 55 raise loses 35% of itself. Traced on Mikawa: the preset raises first and gives after, reaching wealth 241 by Winter 1562; gifting first reaches 102.
  - So the preset's split (the largest safe raise, the gifts, then the rest) is the least drain without a riot, and #103 had already measured the one-shot gamble.
  - Yamashiro is the exception because its loyalty starts under the line: the riot risk is paid either way, so the raise goes first. Chris's own plan for it was the same: tax first, then everything to the peasants.

## Then: a full fief's spare rice (#150, 2026-12-11)
Chris, on Yamashiro s7006's Spring 1580: two Gives of 1 rice to fiefs already at their cap; *these "extra rice" turns might be best to feed morale.* He expected a small return, a few more men at the next conquest.
- **The last 1% of growth is not free.** Counting a fief within 1% of its cap as full costs 0.26 years to unify at skill 2 (z +4.3). That switch moves three branches, not just the 1-rice Give, and which one costs the time is not traced.
- **Rice to the men pays where the fief is full.** On the same cap test it brings unification 0.6 years sooner at skill 3 and 0.2 at skill 2 (both z about −3), as Chris predicted. Netted with the near-cap cost it is a wash against the preset, so the fill at the exact cap is raced next (#151).
- **The 1587 regression** (Chris: would more morale have held it?). Not by itself: the first wave lost a fight priced at 0.69 and garrisoned Musashi with its survivors, the second wave attacked without a re-check (#80, by design), and the interior had been emptied to feed the striker. The wave plan prices the men a loss costs, not what the fed target does next.
- **The empty depot** (Chris's one-step depot rule). The rule that has a depot next to the striker hire for it skips any donor under the morale floor, and an empty fief reads morale 0, so empty depots never hired. In the #149 viewer games that was 158 of 718 striker-short seasons.

## Then: the empty depot hires (#151, 2026-12-11)
- **Letting an empty depot next to the striker hire** brings unification 0.2 years sooner at both skills, with wins flat or up. On fresh boards: 0.35 years sooner at skill 2 (z −4.9), every start sooner, and +15 of 960 at skill 3. Invasions and revolts do not rise. **Promoted.**
- **Rice to the men at the exact cap is null**, and it rarely fires (204 of 1,920 games changed at skill 2). Chris: it *wins more, and probably quicker*, but too little to see, and *usually ... when the game is already won.*
- **Not logistics yet.** The hire fires whenever the striker is short, untimed. Chris: *having more men both opens up more options and protects against disaster*, but logistics needs timing and planning. The timed hire and Sends stay the next step.

## Then: the striker's wait (#152, 2026-12-14)
Chris chose a logistics census over single-game nitpicks: for each conquest, what the striker waited on.
- **Half the seasons between conquests (48.5%) are a shortfall that costs more than a treasury to hire**, so the striker needs several hires. Small empires wait longest: 10.5 seasons a conquest at 2-4 fiefs, 5.4 at 5-8, 2.9 at 9+.
- **It is mostly gold, and the gold often exists elsewhere.** The striker held under half a treasury in 57% of those seasons, and the rest of the empire could have filled it in 63%. Other fiefs fed it in only a third.
- **Early hires before the first strike** (Chris's question from Echizen s6010): their upkeep before the strike costs 30% of their hire gold again.
- **The hire price climbs all game**, by cartridge rule: about 3.15 + 0.35 gold a man a year, plus a random 0-3.5 rolled each year. So hiring early is cheaper, and some years are cheaper still. The formulas appendix had it re-rolling every turn; corrected.
- Candidates for Chris: fill the striker's treasury from the empire's spare gold; just-in-time hires with cheap-year buying; the #115 hire reserve again.

## Then: just-in-time War gold (#153, 2026-12-14)
Chris's model: grow with gold up to a point, then put all the gold into men until the strike line, keeping the War's gold only for the last turn. A strike and a planned campaign should be one thing.
- **Boom-pure is neutral** (-3 of 1,920 at skill 3). It stops the ladder's strike hires while the campaign plans boom.
- **Keeping the War gold only for the last buy loses.** The second fief comes 0.32 years later (z -5.3) and unification 1 year later.
- **Why:** 66% of first conquests strike before the striker reaches the planned line (median 0.92 of it), because the target becomes beatable before the pessimistic line says so. The War command sends at most min(men, gold). In 60 of the 69 replayed games where the variant was later, it had the men at the baseline's strike but not the gold.
- So the War gold is not idle: it is the option to strike in the season the chance comes, and that season can't be dated in advance. Just in time belongs to the boom-to-army switch, not to the War gold. Not promoted.

## Then: planning or variance? (#154, 2026-12-14)
Chris asked whether the wasted gold (upkeep, an idle war fund, misfires) is bad planning or just variance. Measured on the 1,920 cached skill-3 games:
- **Misfires are planning.** The planner prices its strikes at 99% and wins 90%. Half of all lost attacks are strikes sent at exactly the planned army (they win 85%), though the War could have sent 10% more. Strikes sent 5% or more over the plan win 97-99%. The odds were already known to be high (#145-#146), but nothing uses them to size the strike.
- **The strike's season is both biased and scattered.** Plans made years ahead strike up to 11 seasons sooner than predicted; plans made within a year strike about 3 seasons late. Even so, the scatter is 4-10 seasons a plan, so the war fund must be held.

- **Chris's run was hold failures.** In Echizen s6010, Omi won Iga four times and lost it within a season each time; the fifth strike held. Across the games, 14% of won strikes were not held a year. The planner's survivors ignore the defender's skill, and 30% of strikes go under their own planned army.

## Then: strike odds (#155, 2026-12-14)
Chris: put morale and skill into the odds and make the attacks go as planned, since a bad attack costs most early to mid game; but with twice the enemy's economy, a lost battle matters less (his RTS rule), so a strict rule might lose late games to old age.
- **The real odds.** Capitals (a daimyo-led defence) are the misfires: at 2.5-3 times their men they win 67-98%, falling with their morale lead, and 98-100% from 3.5 times. Other fiefs win 94-100% at 2.5-3 times. Skill doesn't move the win. A lord's last fief keeps about half the survivors a 2+-fief lord's would: the footholds.
- **The rule** (`STRIKE_ODDS`): capitals need 3.5 times (3 with a morale lead), and the hold check sees the foothold's survivors; with Chris's switch, it turns off at twice the target owner's economy.
- **It loses time.** The race was stopped by low memory at about half: −13 of 960 games with the switch, −19 of 828 always on. The second fief comes 0.25 years later, and the extra losses are all old age. The strict-all-game arm is worse, as Chris's RTS rule predicts, but within noise. Not promoted; next candidates are exempting the first conquest, or pricing the foothold without raising the capital's need.

## Then: the board, and the economy is the harvest (#156, 2026-12-14 to 12-15)
Chris asked for a turn-by-turn board: every fief's army and economy on the map, so the board's development shows. The viewer now draws the cartridge's own strategic map (from the ROM) with each fief's men, its economy and the season's battles.
- **The bar read wrong.** Chris saw Echigo's economy stay flat and Yamashiro and Iga read 0. The bar was the Economic Index, ∛(town × output × wealth). The planner never builds town or output (the peasant shortcut, #36), and a battle razes the defender's town. The bar is now each fief's harvest: the gold and rice the cartridge's harvest code pays.
- **Chris: harvest is the proper measure of economy, so clean up and retest.** The harvest replaces the index everywhere it was read: the race's yearly rows, the strike-odds gate, the viewer. The skill-3 bench was rerun; all 1,920 games reproduce, so only the measure moved.
- **The economy is not the wall at skill 3.** Our fiefs out-harvest the AI's per fief about twice from year 5, where the index had us at 0.6-0.7. That index reading was what #59 and #61 rested on.
- **The board's harvest share is the position.** With age, it predicts the win better than fiefs held on seeds it was not fitted to. Chris's winning position (over half the board's harvest) loses only to the clock: 384 of 386 losses after it are old age, and unification comes a median 10 years later. Passed by age 40, 0.99 win; at 55, 0.70; at 60, 0.32.
- **The AI's turn order.** Chris read Mikawa attacking Shinano at 86 to 87, and Owari leaving Mino alone at 186 to 53. The board is the season's start and the turn order is shuffled. Shinano had marched 63 men into Kaga before Mikawa's turn, and Owari aims at its weakest neighbour and needs a coin. The board now numbers the battles in the order fought.
- **Retakes.** One conquest in five is lost within a year. Early, it goes to a third clan more than three times as often as to the clan we took it from. Chris: the RTS rule is 1v1 and doesn't account for more than two players; the per-battle price has to count everyone who can collect the losses.

## Then: third-party retakes (#157, 2026-12-15)
Chris: measure the third-party retakes. This was a read-only pass over the bench's replays: each conquest's enemy neighbours, set against the men we left in the prize at the AI's attack line.
- **Once met, the per-neighbour hold line holds against any number of neighbours.** Under every neighbour's line, 2.3% of prizes were lost within four seasons, and no more with three neighbours than with one. 94% of the conquests we lost were short of some neighbour's line at the battle.
- **The AI does not gang up.** Each AI fief attacks alone, at its own weakest neighbour. So adding up the neighbours' armies predicts worse than taking the strongest alone.
- **Short of the line, each extra attacker adds about half.** P(lost) = 1 − (1 − p(r₁)) × Π(1 − b·p(rᵢ)), with b about 0.5-0.7 and p(r) priced by each neighbour's share. Treating the attackers as independent overstates the loss, and the strongest alone understates it.
- **55% of conquests come in short.**
  - The hold line leaves out the defender's own fiefs. Those conquests are 18% of all, and 40% of them are lost, nearly all to the defender.
  - A lord's last fief keeps fewer survivors than the table says (#155).
  - The send aims at the line in expectation, so battle variance leaves some short.
- So the formula keeps its form. It needs better inputs, and a price for going in short. Each fix enforced alone (#70, #155) cost time rather than winning games. The next step is to score strike against wait on the value function.

## Then: the price of an attack that does not stick (#158, 2026-12-15)
**Chris corrected the framing.** His n > 3 point was the attrition rule, not the hold line. Twice as strong as one enemy, you can lose twice as much and stay even against that enemy, but not against the whole game. It is a breakthrough tactic against a nearly capped enemy, parked until that topic. The question here is that conquests which don't stick slow our games, while the rest of the world grows fast enough to absorb the enemy's loss. *The pricing might help us determine when this is a problem and when it is not.*
- **A waste costs about one conquest cycle.** That is four years with one fief, two with 2-4, a year with 5-8 and under a year from 9 on, before we hold two more fiefs. A waste is a conquest retaken within a year, or a lost battle.
- **Priced through the value table**, P(win | age, harvest share), a waste costs 0.030 of win chance on average. What actually happened in the same positions was 0.028 ± 0.005, so the price checks out.
- **When it is a problem:** when we are small and before 55 (3-11 points of win chance a waste), and late on the clock's front (55-60 with 40-60% of the harvest: 3-6 points).
- **When it is not:** ahead before 50 (about 1 point), far ahead (under 1), or already past saving.
- **Wastes are a tax on every game.** Won games and old-age losses carry about the same, 0.13-0.14 each.
- **The model game** (Echizen s6010) had seven retakes priced 0.48 together, among the worst few percent: Iga four times (0.31), Yamato, Hida and Shinano.
- **The rule.** A short strike and a wait are both delays at the same position, so strike short only if P(waste) × the stage's delay is less than the wait for a holding strike. With one fief that is worth waiting up to a year and a half for; from nine fiefs on, waiting more than a season is not worth it.

## Then: the situational hold (#159, 2026-12-15)
Chris: *a failed conquest hurts much more early than it does late, so let's try the situational planner.*

**The switch**, `HOLD_PRICE`, applies #158's rule at each decision. Each line costs the wait plus P(waste) × the stage's delay, and the planner hires toward the cheapest line. It vetoes a strike when waiting for that line is the smaller expected delay.

**Same win rate.** It won 921 games of 1,920, the same as the preset.

**What it did:**
- **It kept more conquests.** Wastes fell at every stage, 3.77 → 3.17 a game. With one fief, retakes fell from 19% to 11.5%.
- **It lost time early.** The first attack came 1.5 seasons later and the second kept fief 1.2 seasons later. The later stages ran about even.
- **Where the veto decided the first strike** (513 games), waiting 5.3 seasons bought back 1.0.

**Why.** Each part of the price was off in the same direction, toward waiting:

| | Priced | Actual |
|---|---|---|
| The wait for the stricter line | 3 seasons at most | 5.3 seasons |
| Chance the vetoed strike is wasted | 0.49 | 0.21 |
| What a waste costs at one fief | 16 seasons | about 9 |

- **The wait:** the projection assumes a hire every turn, which play doesn't do.
- **The chance of a waste:** the retake rule is roughly calibrated overall. But the veto acts where the estimate is highest, so it picks out the estimates that are too high.
- **The cost of a waste:** #158 measured it across positions, and wastes happen in slow positions anyway. Racing the switch measured the waste alone and found about half.

**What it says.** A waste does hurt more early, as Chris said, but waiting early costs even more. With the actual numbers, every vetoed strike should have gone ahead. What could still pay is making the hold cheaper after the strike: reinforcing the prize the next season (the parked logistics), rather than striking bigger.

**Found on the way: a cache bug.** The first race's caches were keyed on part of what the price reads. The race itself was deterministic, but replaying a game with the viewer's recorder on could play it differently. Fixed, and the race rerun on the fixed code.

**The model game.** HP avoided Iga's four retakes and held five fiefs two years sooner, then fell behind late. Both lords died at the same age.

## Then: the engine question, steps 1-2 (#160, 2026-12-16)
Chris, after #159: *it seems we are finding real issues, but the solutions are not working.* He asked for a sandbox, the `engine` branch, to try a chess-engine approach: search with one evaluation ([The Phase-Agnostic Engine](../research/gaming/phase-agnostic-evaluation.md)). Two steps would decide whether to go that way. A second session owns the design and that page; this one wrote the code and took the measurements.

**The evaluation (step 1).** On #159's games that split at one decision:
- **Win chance is too blunt.** It read no difference, and the wins agreed. But it missed a delay of more than a season that the time measure saw.
- **A time evaluation saw the gaps game by game but got the direction wrong.** It was fit on the other player's games, so it misread these.
- **So an evaluation is only valid for the player who continues the game.**

**Speed.** About 60% of a fresh game was our tactical deployment search. Making it faster with identical results saved about 20% in race conditions. The rest is the strategic planner and the AI.

**Every one-fief strike, branched (step 2).** 41 sites on 48 fresh boards, chosen before any outcome. At each site the player struck, waited a season, or used the #159 hold; then the current player played on, over six dice streams.
- **Striking was right at 37 of 41 sites.** Waiting a season cost 2.2 seasons on average.
- **The four sites where waiting won were risky strikes**, where waiting avoided a retake. All 246 site battles were won.
- **The #159 hold** found three of those four, and raised nine false alarms.
- **A read one year later ranked the choices as the full game did at about three sites in four**, and found the rare wait-better sites.
- **Reinforcing the prize is infeasible at one fief.** Chris added that it would have to happen in the same season, in a favorable turn order: the striker first, then the reinforcing fief, both before any enemy.

**What it says.** Short-horizon search works for decisions like this. But the strike decision is a small lever: a perfect choice gains under a season a site. The time is the eleven years before the first strike, the build-up from economy to army. That is the next decision to hand the search.

**Step 3: the build-up and the switch (#160, continued).**
- **The eleven years are about eight of boom and three and a half of army build.** The build is paid in Fall installments, because every harvest clamps gold to the fief's header.
- **The one-fief economy tops out about when the first strike comes.** Gross yields reach about 0.8 × header by 1572-76. (Corrected: this first read "never tops out", from a net measure against a ceiling it cannot reach.)
- **The switch year doesn't matter.** Forking each board two years before the current player's own switch and pinning the target, switching up to two years earlier or a year later changed nothing measurable.
- **Pinning the target costs about 15 seasons and 9 points of win.** That held on 37 of 38 boards. Freezing the first plan cost the same.
- **The "target drift" we had read as a plan fault is the player's opportunism**, and its biggest asset at this stage. Part of why: when AI clans trade a fief, its line usually drops, and a free player strikes what the AI just weakened. It's the chess engine's rule measured: re-plan every move, never commit.
- **For the rules-and-search page:** the few strikes where waiting was better had one strong third clan beside the prize, not more fronts (four cases).
- **Separating the two:** pinning only the campaign's planned target costs nothing. All 15 seasons come from leaving the strike free to take whatever passes the checks first. Chasing a target that hardened out of reach is about 4 of the 15.
- **So within what was tested, the current player's choices at one fief are near their best.** The switch year is flat, the planned target is irrelevant, and its strike-or-wait call is right nine times in ten.
- **Striking earlier than the player's checks allow:**
  - **Past the home's safety it is ruin.** Invasions went from 3% to 79% of games, and wins from 0.61 to 0.12. The hard veto is right where ruin scores zero.
  - **Past the hold check alone it is neutral on average.** It split by the state the prize was left in after the win: strikes that left it COMING cost seven seasons, and those that left it HUNTABLE gained fourteen. That bears on Chris's rule: take a fief only if it ends SAFE or HUNTABLE (twelve sites).
- **So the stage from one fief to two is near its best in every direction tested.** The eleven years are set by the economy and what the board offers, not by the player's choices.
- **Chris's rule, never take a prize left COMING, tested before the dice.**
  - **It pays at 2-4 fiefs:** about five seasons and three points of win per strike declined, suggestive at ten sites.
  - **It costs from 5 fiefs on**, where taking the risky prize gains about five seasons, and three points at 9+.
  - **The verdict flips with the stage:** a waste is dear early and cheap late, so one criterion in seasons gives opposite answers by position. That is the tapered evaluation, measured.
- **Search against rule** (Chris: the point is per-position search, not better average rules). On the runs already made, the better choice per site, picked honestly (choose on half the dice, score on the other half), equals the stage taper exactly. A short read of fiefs held a year or two later does worse than the rule. On the home-safety sites it walks into ruin: it sees the fief gained now, not the invasion that follows, which is the horizon effect. In NA1 the value gaps between choices are small next to the dice, and the player's position-reactive rules already capture what search would.
- **Next:** the endgame proper, serial against parallel conquest, with rules calibrated by forks. Search only where a fork shows per-site spread beyond the dice.
- **Stage-taper candidates from the ledger** (Chris: *let's find the candidates*). Three subagents read entries #40-#157 for rules that raced null or split. The first tested, the scoped gate (only a short neighbour blocks a strike), flips the same way as never-COMING: it hurts below 5 fiefs and helps from 5 on. That gives one pattern from two rules: cautious and serial below five fiefs, loose and parallel from five. The new harness forks any rule at one decision per stage.
- **The integration test** (Chris: *I think we need the integration test*). The two rules became one switch, played from two fiefs to the end of the game. Wins rose 0.663 → 0.688. Thirteen fiefs came about a year sooner, and unification about seven months sooner. Ten games moved from the lord's death to a win. One fief is not yet measured. Chris on why timing gains were hard: *the ROI for men and growth are about the same for a long stretch of time, so favoring 1 over the other didnt move the needle much.*

## Commits
#160: na1-decompiler `engine` branch `bf0732b` (the deployment speedup), `f7845e5` (`sitefork.py`), `8388eca` (`switchfork.py`); the ledger on `main` `3ed79a5`, `0d06791`, `3c489e1`. Data `traces/refill/sf160.jsonl`; scripts `eval158.py`, `sf160.py`.

#159, pushed: `5832240` (`HOLD_PRICE`, off), `001a0f0` (its cache keys), `ec57729` (the ledger; race `traces/refill/h158b.jsonl`, scripts `race158.py`, `cmp158.py`, `kept158.py`, `spell158.py`, `wait158.py`, `surv158.py`, `det158.py`, `replay158.py`).

na1-decompiler `main`, pushed: `c21be9a`.
- `stall.py` is new: the stall census and its report.
- `RISK_ROUND3` is on (`risk=3` in the preset).
- `RISK_HOLE` is off.

New race bases (gitignored): `traces/refill/base134.jsonl` and `base134ho.jsonl`.

#158, pushed: `bad2891` (the ledger, and #157 reframed; script `price157.py` in `traces/refill`). #157, pushed: `b4f0113` (the ledger; scripts `retake3.py`, `retake3b.py` in `traces/refill`). #156, pushed: `f625c25` (the board), `83f5aef` (the harvest bar), `d43b2ba` (`forecast.harvest_yields` everywhere, battle order), `30e2243` (the ledger; race `traces/refill/h156.jsonl`, scripts `econ156.py`, `econ156b.py`, `retake.py`). #155, pushed: `b4864d6` (`STRIKE_ODDS`, off; scripts `realgrid2.py`, `statlab.py` in `traces/refill`). #154, pushed: `7fd72d8`, `4a70af6` (the measurement and Chris's Iga run; scripts in `traces/refill`). #153, pushed: `33174f2` (`CAMP_WAR_LATE` and `CAMP_BOOM_PURE`, off). #152, pushed: `4f46b03` (`na1sim.wait`, the census; `trace` records every target's line). #150-#151, pushed: `a650874` (`NEAR_CAP` and `MORALE_FILL`, off), `01ba309` (`HIRE_EMPTY`, off), `33cae22` (`HIRE_EMPTY` on by default; the new preset's rows are arm HE in the #141 bases and the new skill-3 holdout `ho3_151.jsonl`). #148-#149, pushed: `79c3ab6` (`na1sim.opening`'s scripted moves), `741df02`, `6211555` (`GUARD_PICK` and `TAX_UNDER_LINE` on by default; `TAX_AFTER_GIFTS` off; the new preset's rows are arm OA in the #141 bases). #146-#147, pushed: `a82ae34` (`BOOM_CAL`, off; the turn/world split; `na1sim.replay` and the viewer), `ab898d5` (`PWIN_MORALE`, off; plans scored on the fief's strike; `na1sim.opening`). #145, pushed: `5ea6365` (`na1sim.predlog`; the stepper's predictions panel and a new case list). #144, pushed: `e0c64b6` (`CAMP_YIELD`; `CAMPAIGN`, `CAMPAIGN_MORALE` 2 and `CAMP_YIELD` on by default; the new preset's rows are arm CY in the #141 bases). #143, pushed: `ca6f0e7` (`CAMPAIGN_MORALE`, `CAMP_RICE_KEEP`, off). #142, pushed: `fc4e5e9`, `df90e69` (`CAMPAIGN`, `CAMPAIGN_HONEST` and `SWITCH_DRIFT_SK`, off). #141, pushed: `0018d67` (`GATE = 2` and `GATE_ODDS` on by default; new bases `base141.jsonl`, `s3_141.jsonl`, `ho141.jsonl`). #140, pushed: `362956d`. #139: `4103882`. #138, pushed: `231ac6e`. #137: `e888748`. #136, pushed: `5e461ef` (`stories.py`, `dicerace --by-start`). #135, pushed: `f3aa211`. `expand.SWITCH`, `SWITCH_DRIFT` and `SWITCH_SUMMER` are new and off; the scripts are in `traces/refill` (`pred_line.py`, `pred_econ.py` and others).

## Open
- **The multi-year hire and the timed Sends** (Chris's logistics, the next step). #159 measured that waiting for the bigger line that holds does not pay. What remains is reinforcing the prize the season after the strike.
  - A Send before the striker's turn buys a second hire that year.
  - A Summer Send after the striker has moved waits for the Fall clamp.
- **A special start for Takeda and Imagawa** (#136): their old age comes from a slow start beside a bigger rival in the east. Hojo and the plague-then-dogpile invasions are no-exit.
- The netted hole price: COMING's excess over the background only.
- Plague stays open, at lower priority (Chris).
