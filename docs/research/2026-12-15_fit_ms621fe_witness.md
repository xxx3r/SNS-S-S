# FIT | MS621FE installed-battery candidate screen (2026-12-15)

**Status:** Human-directed recovery draft; not accepted scientific evidence, component selection, approved design, or standing-qualified loop receipt. [Formula] arithmetic on [Mechanism] manufacturer data. Zero campaign worlds, zero bench measurements, no changes to model inputs.

## Question and provenance

Can one identified rechargeable cell satisfy the unchanged 10 mm screening reference's storage and direct continuous eclipse-load requirements? This is a candidate-specific exclusion, not an impossibility theorem for H10 or a replacement for the distinct K12/S12/S15 research envelopes.

- Accepted source commit: `d89e5b6b8858efd05d82f062f6a22b371e86182b`.
- [Escape-route inputs](https://github.com/xxx3r/SNS-S-S/blob/d89e5b6b8858efd05d82f062f6a22b371e86182b/configs/qst_stor_0002_escape_routes.json), blob `300fb0dbc318d0da6087e033ca045d01c576d5d5`: 10 mm exterior, core ratio 0.8, 250 mWh nominal, 50% PCM allocation, 30 min eclipse, 1 mW sleep, 4 mW active, 25% duty, 20 mW local heater.
- [Thermal geometry](https://github.com/xxx3r/SNS-S-S/blob/d89e5b6b8858efd05d82f062f6a22b371e86182b/configs/thermal_geometry_ranges.json), blob `fbe3985e7d1e460a129669b609ee9a5840f8e70d`: 1800 kg/m³ core, 1200 kg/m³ shell; derives 789.168 mg before component-resolved closure.
- [Physical reference intake](https://github.com/xxx3r/SNS-S-S/blob/d89e5b6b8858efd05d82f062f6a22b371e86182b/docs/research/2026-10-25_physical_reference_intake.md): distinguish geometry stages and installed interfaces.
- Seiko Instruments [MS621FE manufacturer specification](https://www.sii.co.jp/en/me/datasheets/ms-rechargeable/ms621fe/), retrieved 2026-12-15; page date not established. Nominal 3 V, 5.5 mAh; standard discharge 0.015 mA; maximum continuous discharge 0.25 mA; charge range 2.8–3.3 V; body dimensions 6.8 mm diameter, 2.1 mm height; mass 0.23 g. The page identifies a terminal variant and hand-solder mounting. No installed terminal/tolerance/temperature-dependent discharge witness is claimed. No hardware was obtained.

## Result

| Check | Result | Interpretation |
|---|---:|---|
| Ideal bare cylindrical enclosure, sqrt(d²+h²) | 7.11688 mm | Less than 8 mm; nominal body-only containment possible |
| Ideal radial margin | 0.44156 mm | Before installed terminals, mounting, tolerances, other components |
| Nominal energy proxy, V × mAh | 16.5 mWh | 6.6% of 250 mWh reference, not integrated usable energy |
| Residual mass after cell and 50% PCM | 164.584 mg | Optimistic residual before all other installed parts; not assembly closure |
| Maximum continuous current at nominal voltage | 0.75 mW | Below 1 mW sleep load |
| Even at generous assumed 3.3 V loaded | 0.825 mW | 3.3 V is charge limit, not guaranteed loaded voltage |
| 30 min direct continuous output at generous voltage | 1.485 J | Below 1.8 J sleep and 3.15 J modeled duty-average demand |
| Active + heater at nominal 3 V | 8 mA | 32 times specified maximum continuous current |

**Decision:** Reject MS621FE as a sole, directly supplying battery for the unchanged screening reference under its published continuous current rating and nominal capacity. Body containment alone cannot justify detailed FIT credit. The 24 mW comparison is a continuous-current comparison, not a finding about unreported pulse limits. An external source or buffer with its own energy could alter the service comparison; that is not an authorized redesign here.

**UNKNOWN:** installed terminals, contacts and protection, clearance tolerance, actual cold accessible energy, rail voltage, power conditioning, complete assembly, environmental qualification. No positive installed fit, hardware survival, or generic battery impossibility follows.

## Reproduction / next decision

Run `python tests/test_stor_fit_ms621fe_witness.py` or `python -m pytest -q tests/test_stor_fit_ms621fe_witness.py`. Static isolated checks executed locally: 3 passed; script output and repository blob match checked (blob `86ef8677d343e787098160007be292db5811e6d0`). No repository checkout/preflight, immutable standing receipt or independent exact-head qualification was completed. Direct Git failed DNS; connected API read/write worked. Do not treat this draft as a qualified loop result; do not merge before the applicable authority, review, semantic and hosted checks are complete.

Next FIT question: find a manufacturer-specified candidate with enough continuous discharge capability for at least the unchanged 1.75 mW average base load, nominal energy and dimensions. Test its exact installed drawing and rated service against the reference, including limits for actual cold temperatures. Only then consider further electrical/thermal witness work; no silent capacity or architecture changes. Independent active alternative: [SIM3 receiver service accounting](https://github.com/xxx3r/SNS-S-S/blob/d89e5b6b8858efd05d82f062f6a22b371e86182b/quests/active/QST-SIM-0003-geo-ring-power-chain.md) on existing accepted demand evidence, no consumed replay. Fresh ownership and eligibility required.
