# December research board disposition

Reviewed on December 1, 2026 from accepted source
[`f98d9b5`](https://github.com/xxx3r/SNS-S-S/commit/f98d9b5df5bb39ce4eb55bb0c8bcb769f1f6369b)
under the [December decision](../../calendar/monthly/2026-12.md). This is a
human-directed issue review with two desk calculations. No campaign worlds or
records were generated.

## #30 — Public core accepted, original R2 run parked

[PR #31](https://github.com/xxx3r/SNS-S-S/pull/31) accepted the public core.
[PR #83](https://github.com/xxx3r/SNS-S-S/pull/83) froze R0 and
[PR #89](https://github.com/xxx3r/SNS-S-S/pull/89) qualified the R1 adapter
boundary. [PR #141](https://github.com/xxx3r/SNS-S-S/pull/141) chose A1 for
development. [PR #143](https://github.com/xxx3r/SNS-S-S/pull/143) and
[PR #145](https://github.com/xxx3r/SNS-S-S/pull/145) provide and repair the
development-only service trace. R2 retains **NEEDS_SCIENTIFIC_DECISION**.

[Formula] Aggregate electrical failure cannot identify service by load. For
a constructed accounting interval, let the host and heater each request 1 Wh
and let 1 Wh be accessible. Demand is 2 Wh and the electrical margin is −1 Wh
for every row. Each row has zero remaining energy and closes conservation.

| Service rule | Host served (Wh) | Heater served (Wh) |
|---|---:|---:|
| Heater first | 0 | 1 |
| Proportional | 0.5 | 0.5 |
| Host first | 1 | 0 |

This witness concerns electrical allocation with fixed requests. It does
not specify a thermal trajectory or a physically valid thermostat. In the
[accepted R1 adapter](../../src/sim/synthetic_worlds/thermal_adapter.py),
failed-case useful delivery remains `null`. A1's proportional allocation is a
declared model rule. A2 can compare supported aggregate margins or temperatures
under a different prospective question, without resolving per-load service.

**Portfolio disposition.** Park the original campaign issue as not planned for
December execution. Retain active
[QST-SYNTH-0001](../../quests/active/QST-SYNTH-0001-thermal-stress-worlds.md)
and its existing A1 development path. The campaign outcome is unknown and
the sealed holdout remains closed. This issue disposition leaves the approved
November and December scientific gates in force.

**Re-entry evidence.** Through the existing Daily owner, prospectively specify
whether cutoff means first unmet positive demand or first energy exhaustion,
with exact-budget and bracketing controls. Separate that control from a
thermostat-threshold crossing with a fractional final step. Predeclare the
reference, time/energy tolerances and 30 s versus 60 s sensitivity criterion
before running the development controls. Log requested and served Wh by load,
threshold and cutoff times, minimum temperature and energy residual. Exact
exhaustion can legitimately have no unmet demand in a one-step fixture. A
conservation pass alone is insufficient. Any R2 reconsideration still requires
accepted development validation, a separate Monthly/human semantic decision and
a prospective campaign authorization. The next independent physical work can
use the thermal interface measurement below.

## #131 — Adaptive thermal skin candidate review

[Formula] The [December screen audit](2026-12-01_accountable_seed_intake.md)
pins the geometry and effective sensible heat capacity. For a specific
necessary-condition sensitivity, use a 10 mm isothermal sphere, grey diffuse
radiation to a 3 K sink, a 30 min eclipse, a 253.15 K initial temperature,
a 233.15 K minimum, 0.37046 J/K sensible heat capacity, zero remaining usable
PCM, no other heat sources, and at most 20 mW of useful heater heat. The
starting temperature and heater cap here define an illustrative no-PCM case.

Simeoni et al. report an optical solar reflector with cold/hot infrared
emissivity 0.47/0.80, solar absorptance 0.22 and transition around 303 K
on the specified flexible coupon. Use 0.47 below only as a constant
greybody sensitivity, with unknown transfer to an installed reflector at
233–253 K. The quoted hot state earns a place in a candidate comparison only
after measuring whether its installed radiator reaches the transition.
[Primary source, Table 2](https://doi.org/10.1002/nap2.70011)

At the cold threshold, the effective-area radiation floor for this
one-sink sensitivity is `ε σ A F (233.15⁴ − 3⁴)`. The average loss budget
is `20 mW + (0.37046 J/K × 20 K / 1800 s) ≈ 24.12 mW`. Here
`A = π (0.01 m)²` is the full sphere area and `F` is an effective fraction
exposed to the stated sink. Additional nonnegative conductive loss tightens
the inequality.

| Cold-side condition | Necessary result |
|---|---:|
| Full exposed sphere, ε = 0.10 | At least 5.26 mW radiation |
| Full exposed sphere, ε = 0.47 | At least 24.74 mW radiation |
| Zero conductive loss | ε × F ≤ 0.458 |
| Illustrative separate conductive path, 169.575 µW/K with sustained gradient ≥50 K | ε × F ≤ 0.297 |

Thus full exposure at ε = 0.47 fails this illustrative no-PCM requirement
even before conduction. A smaller exposed area, different installed optical
behavior, remaining PCM, or another heat input would define a different case.
An internal conductive path transfers energy between components. Count it as
external loss only when its sink and external rejection path are independently
accounted for. Do not add it twice to the same radiator loss.

**Candidate disposition.** Complete the requested review and defer a separate
adaptive-skin experiment. The cold-side rejection applies to the stated
sensitivity. A joint hot/cold advantage and a buildable assembly remain
unknown. The [independent reference intake](2026-10-25_physical_reference_intake.md)
preserves the distinct H10/K12/S12/S15 cases and prior negatives.

**Re-entry evidence.** At **Survive/Fit**, obtain one dimensioned fixed-reference
witness with named core/PV/radiator nodes, assembled effective radiating area
and view factor, measured interface conductance, allowable temperatures and
usable PCM and battery reserves. Bind solar absorption, electrical output and
waste heat on the same footprint. At the hot limit, require that rejected heat
and allowable storage cover net absorbed and dissipated heat over the stated
illumination interval. In eclipse, require the full energy budget to close.
Then compare a fixed surface and adaptive coupon at matched installed mass,
area and loads, recording heater energy, net temperatures and switch/hysteresis
behavior. Both hot and cold limits must pass. A candidate that cannot improve
the matched baseline without breaking the physical envelope earns no package
change. Any bench or architecture decision follows the existing approval gates.

## #103 — December checkpoint for cumulative research

**Continue through December 31.** The accepted December authority and
[Issue #103](https://github.com/xxx3r/SNS-S-S/issues/103) specify a full-quarter
observation and synthesis. This checkpoint makes no claim about later
December runs.

- **Traceable inheritance.** [SIM2 #139](https://github.com/xxx3r/SNS-S-S/pull/139)
  supplied the four-case aggregate. The [#149 receipt](../../automation/runs/2026/11/RUN-20261106T195630000000Z-daily-research-operator-58aa646c639d89a7eb1f.json)
  explicitly ties the accepted aggregate to a bounded, non-generating
  eligibility audit that preserved the four consumed cases. The accepted audit
  found role-only credit and no recoverable event trace. Operational sensing
  eligibility therefore survived as unknown. The GitHub merges for #139
  (Nov 1, 16:28:42 UTC) and #149 (Nov 6, 20:18:16 UTC) were 5 days,
  3 hours, 49 minutes and 34 seconds apart. When the question first became
  actionable remains unknown.
- **Mixed recovery.** The [October 31 issue note](https://github.com/xxx3r/SNS-S-S/issues/103#issuecomment-6553368599)
  reports that Daily recognized the consumed [SIM3 #134](https://github.com/xxx3r/SNS-S-S/pull/134)
  replay and avoided repetition, but stopped instead of taking an independent
  fallback. This was a human intervention and one reported fallback miss.
  The replay's useful-delivery attribution still carries its preflight limit.
- **Measurement gap.** These are source-traceable cases, with no complete
  set of eligible decisions, observed failures or intervention counts for
  the quarter. An inheritance rate, duplicate-work rate and trend remain unknown.

Use existing Weekly delivery to log one decision per documented case with a
source artifact, the later decision or avoided repetition, ownership, and
elapsed time when both endpoints are known. Explicitly report cases where the
next agent stopped or rediscovered the result. A 2027 mechanism to assess is the
combination of typed receipt inheritance and an independent fallback when a
local route is blocked. The December 31 synthesis must decide whether to retain
that mechanism from the quarter's evidence, including repeated failure or
missing observations. No special handoff ledger is needed.
