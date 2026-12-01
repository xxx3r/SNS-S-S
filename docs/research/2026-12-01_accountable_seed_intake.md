# December research intake for The First Accountable Seed

The [December decision](../../calendar/monthly/2026-12.md) governs Survive, Fit and Perform. These desk and optical calculations can narrow questions for those phases. No experimental freeze, quest activation, hardware sizing decision or trajectory result follows from this intake.

## Survive

[Formula] The [accepted geometry](https://github.com/xxx3r/SNS-S-S/blob/fffaedf62cb77742643f41ae483b430591061094/src/sim/thermal_geometry.py), [escape-route code](https://github.com/xxx3r/SNS-S-S/blob/fffaedf62cb77742643f41ae483b430591061094/experiments/architectural_escape_comparison.py), [configuration](https://github.com/xxx3r/SNS-S-S/blob/fffaedf62cb77742643f41ae483b430591061094/configs/qst_stor_0002_escape_routes.json) and [thermal stepping](https://github.com/xxx3r/SNS-S-S/blob/fffaedf62cb77742643f41ae483b430591061094/src/sim/thermal_storage.py) bind the model inputs. The supplied [heater calculation](sns_dec01_heater_bound.py) reproduced a 39.2 J necessary host contribution under the linear screen, conditional on survival, the full latent reserve, and 0.4 J thermostat steps. Nameplate capacity over 30 minutes is 144 J. Exact consumption remains unknown. The post-PCM sensible capacity is 0.37046 J/K, giving 7.41 J over a 20 K margin. Continuous 20 mW local heat would then give an illustrative gross loss allowance of 24.12 mW without latent heat.

[Formula] The [static radiation check](2026-12-01_thermal_radiation_audit.py) uses 10 mm diameter, emissivity 0.10, a 3 K sink and the same radiating area. The existing screen multiplies the slope at 270 K by the entire temperature difference to the sink.

| Node temperature | Accepted screen radiation | Fourth-power radiation |
|---:|---:|---:|
| 233.15 K | 32.279 mW | 5.264 mW |
| 253.15 K | 35.084 mW | 7.316 mW |
| 283.15 K | 39.292 mW | 11.451 mW |

Keep the accepted package conductance and reserves fixed. The fourth-power sensitivity lowers the minimum integrated loss of a surviving trajectory from 128.35 J to 79.72 J, below the maximum modeled reserves of 89.55 J. The same inequality therefore provides a 0 J lower bound with that radiation law. Actual heater consumption and no-heater survival remain unknown. The 39.2 J screen result cannot size physical heater hardware. A next Survive slice can bound a physical thermal balance with separately accounted package, radiation, remaining PCM phase fraction and electrical energy, using qualified inputs and no replay. The independent alternative is existing SIM3 receiver-service accounting using the accepted demand bracket.

## Fit

Use the [PTM and REF intake](2026-10-25_physical_reference_intake.md) to identify missing component and interface measurements. The physical decision requires a dimensioned, tolerance-aware assembly or an explicit no-fit interface. The [bonding note](hybrid_bonding_2035_horizon.md) is a candidate for later appraisal. K12 and H10 remain subject to their original limits.

## Perform

[Mechanism] [SNS-MOIRE-001](sns-moire-001/RESEARCH_NOTE.md) is an independent optical calculation with a 0.85 m propagation path and an idealized finite receiver. The 256-grid rerun reproduced the recorded results. Comparison with the supplied 384-grid summary showed a maximum 0.33% relative change among ten clear and centered-obstacle zero-offset fractions. The included checker does numerical consistency checks. Under centered obstruction, launched-energy capture was 20.37% for Gaussian, 18.19% for Bessel-like, 15.42% and 15.80% for the twisted fields, and 13.52% for the untwisted field. The shared idealized shot-noise receiver followed the same ranking. Internal confidence increases for this fixed toy ranking, with no demonstrated practical signaling advantage. The work did not assess spacecraft optical acquisition, relay hops, hardware overhead or useful energy delivery.

Treat future optical work as a candidate falsifier for useful information delivery. Match launch aperture, optical energy and far-field angular spread, charge emitter, detector and decoding power to each design, and require a gain over both simple controls in correctly delivered bits per electrical joule. Separately, twisted-material photocurrent leads need full-cell AM0 power, installed areal mass and durability before they inform PV selection. The December PV route can appraise those requirements within its existing evidence scope.

## Reproduction and custody

Run the thermal scripts with standard-library Python. The optical folder preserves the source, dependency list, 45 rows and both summary files. Run `python check_results.py` from that folder to check the supplied results. Use `SNS_OUTPUT_DIR=/path/to/scratch python run_experiment.py` for a fresh run after installing the listed dependencies. Add `SNS_GRID_N=384` with a different scratch output directory to rerun convergence. These commands run the independent optical calculation only.

Original MOIRE ZIP SHA-256 `a5ce18a3f70a3276aee2339b84b45f2d06c6bab90c0aa70455213fb66c8d85f8`. Derived plots can be regenerated. Supplied heater script SHA-256 `f4015d575537e3715011f259ae38a543c88287a39f562b5570767d482ab0ae94`. Source-bound static calculations generated zero SNS campaign worlds.
