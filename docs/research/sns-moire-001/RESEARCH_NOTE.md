# SNS-MOIRE-001: An independent numerical test of freespace moiré light for SNS signaling

**Date:** 2026-11-16  
**Status:** Executed, preliminary, **noncanonical**. No SNS-S-S repository, simulation worlds, hardware baselines, or standing approvals modified.  
**Scope:** Communication / Control (SNS Path 4), Simulation / Testing (Path 8). Materials moiré photovoltaics (Path 2) is a distinct, deferred literature question.

## Research question

For matched launched optical energy, hard launch aperture, propagation geometry, receiver area, and a simple on/off-keyed receiver, does a two-layer twisted six-wave optical field deliver more usable signal through partial obstruction than a Gaussian beam, a nondiffracting Bessel-like ring, or an untwisted six-wave field?

## Primary source and boundary

Dev, V. & Shen, Y. (2026), **Freespace “twistronics”: moiré structured light for optical supertopologies**, *Light: Science & Applications* **15**, 396. DOI: https://doi.org/10.1038/s41377-026-02533-w . Published 2026-11-06.

The paper generates polarization-structured optical lattices with an array of spatial frequencies arranged on a ring (paper Eq. 1), and shows topology and spatial patterns reconstructed after obstacles over laboratory-scale propagation distances. The authors distinguish wave-optical self-healing from topology itself, and note aperture and obstacle constraints. The paper does **not** report a complete optical communications system, energy-per-bit performance, or inter-satellite propagation. Replication data exist at https://doi.org/10.21979/N9/AJB6FD ; these published MATLAB files were **not ingested** into this first run.

**Reproduction boundary:** Our script is **inspired by Eq. (1)**. It implements coherent six-plane-wave superpositions with a Gaussian envelope, circular launch aperture, two polarization channels and a second ring rotated by 13.2° or 27.8°. It does not reconstruct the original hologram, prove a skyrmion number, replicate the author's figures quantitatively, or claim a new topological effect.

## Fixed test conditions

- Simulated wavelength: **850 nm**; 2D angular-spectrum propagation (scalar propagation independently for each polarization component).
- Numerical window: **12 mm × 12 mm**, initially **256 × 256**; separate convergence check **384 × 384**.
- Common *hard launch aperture* radius **1.70 mm** and Gaussian amplitude envelope waist **1.10 mm**; every field normalized to unit total launched energy.
- Ring spatial frequency **1,225 cycles/m** for 6-wave and 24-wave fields. Gaussian control does not share this cone-angle distribution; this must be corrected in a future comparison.
- Circular obstacle radius **0.45 mm**, situated **0.25 m** after launch. Scenarios: no obstacle; centered obstacle; obstacle laterally displaced **0.75 mm**.
- Circular receiver radius **0.80 mm** at **0.85 m** after launch, with lateral pointing offsets 0, 0.25 and 0.50 mm.
- Five designs: Gaussian (single polarization); 24-wave Bessel-like ring; untwisted topological six-wave field; two twisted six-wave cases (13.2° and 27.8°).
- The *communication proxy* is on-off keying (OOK), equal prior probabilities, identical Poisson shot-noise detection for all beams, 70 launch photons per logical '1', mean background 0.2 counts, and a common 5-count detection threshold. The resulting BER is **illustrative, not a measured or optimized receiver**. No error-correction, coherent demodulation, acquisition, timing or electronics are included.

## Executed results

### 1. Fraction of launched energy captured by the receiver (zero pointing offset)

| Optical design | Clear link | Center obstacle | Off-center obstacle |
|:--|--:|--:|--:|
| Gaussian | 0.4390 | **0.2037** | 0.3646 |
| Bessel-like 24-wave | **0.4430** | 0.1819 | **0.4019** |
| Six-wave untwisted | 0.2516 | 0.1352 | 0.2260 |
| Six-wave moiré, 13.2° | 0.3120 | 0.1542 | 0.2796 |
| Six-wave moiré, 27.8° | 0.3871 | 0.1580 | 0.3478 |

Each figure is energy arriving **inside the finite receiver**, divided by energy launched into the common aperture. These are not whole-field energy survival percentages. Blocking changes both the total surviving power and the downstream diffraction pattern. As a result, 'recovered field shape' and delivered energy must not be confused.

### 2. Illustrative OOK bit error rate, 70 photons emitted on logical 1

| Optical design | Clear link BER | Center obstacle BER |
|:--|--:|--:|
| Gaussian | 1.13e-6 | **6.45e-4** |
| Bessel-like | 1.13e-6 | 1.96e-3 |
| Six-wave untwisted | 4.98e-5 | 1.81e-2 |
| Six-wave moiré, 13.2° | 2.72e-6 | 7.58e-3 |
| Six-wave moiré, 27.8° | 1.15e-6 | 6.33e-3 |

This BER is not a topology decoder. It is computed directly from the number of received photons, under a shared receiver model.

### 3. What did the twist change?

Twisting by 13.2° increased clear-link receiver capture from **25.16%** (untwisted) to **31.20%**, and center-obstructed capture from **13.52%** to **15.42%**. Twisting by 27.8° yielded **38.71%** clear and **15.80%** center-obstructed. **The twists did not beat the Gaussian or Bessel controls under these chosen conditions.** The improvements relative to the untwisted control could result simply from diffraction-driven intensity redistribution. These tests do not isolate a topological mechanism.

### 4. Numerical checks

- All initial beams were normalized to unit launch energy.
- Propagation before/after the obstruction conserved total numerical optical energy within **1e-8** tolerance.
- Obstruction never increased the *whole-field* energy, although a local finite receiver could in principle see energy redistribution.
- An independent **384 × 384** evaluation moved the zero-offset captured fractions by at most approximately **0.33% relative** for the 10 clear/center-obstacle cases. This supports discretization stability of this one toy setup, **not** physical realism or parameter robustness.

## Decision

**No evidence of an SNS optical communication advantage yet.** The modeled moiré twist changes the spatially received signal and improves upon an untwisted structured-field control, but the simple beams outperform it on received photons and OOK BER for a centered obstruction. A more complicated optical pattern is not automatically a better communicator.

**External confidence:** ↑ for programmable freespace polarization topology as a real laboratory optical phenomenon (based on Dev & Shen), **↔** for practical data communication improvement, **unknown** for SNS power- or mass-constrained space adoption.

**Internal confidence:** Moderate that this fixed toy calculation ran consistently and exhibits the reported ranking, **low** that it predicts any actual SNS mission link.

## Smallest next falsifier

**One preregistered matched-beam comparison:** Equalize the candidate beams' launch aperture, total optical energy, and measured far-field angular spread, then compare error rates under one fixed partially obscured, jittered communication channel. Include a spatial/polarization-mode decoder only if the added receiver hardware and power are charged to the same energy-per-correct-bit objective. The twisted case must beat **both** Gaussian and Bessel-like controls in correctly delivered bits per total electrical joule, not merely in topology or pattern similarity.

## Independent fallback

If matched-beam moiré signaling fails, investigate a **host-assisted active optical interrogation** strategy: a larger carrier transmits shaped illumination; SNS nodes use minimal passive modulated retroreflectors or low-power photodiodes. The observable becomes object identification or optical mapping performance per SNS-node joule. No claim that the complex wavefront itself solves fleet-scale coherent synchronization.

## Deferred materials question

Material twistronics and freespace twistronics are **not interchangeable**. Twisted 2D semiconductors could alter charge separation, photoresponse and photovoltaic currents (examples: https://doi.org/10.1038/s41467-023-41773-x and https://doi.org/10.1002/smll.202505797). They are not a demonstrated drop-in upgrade to an efficient, lightweight, radiation-tolerant perovskite/tandem space solar cell. A future materials assessment should first require full-cell AM0 conversion efficiency, added areal mass, thermal/radiation durability and manufacturability.

## Outputs and how to rerun

Run `python run_experiment.py` after `pip install -r requirements.txt`. The script emits `summary.json`, `results.csv`, `field_patterns.png`, `received_energy.png`, and `link_sensitivity.png`. The convergence run can be repeated via:

```
SNS_OUTPUT_DIR=check384 SNS_GRID_N=384 python run_experiment.py
```

Run `python check_results.py` to test result structure, energy accounting, numerical convergence and frozen derived numbers. The independent 384-grid summary is preserved as `convergence_384_summary.json`.

## Limitations and research-custody statement

The numerical geometry is a **sub-meter laboratory toy** and intentionally not an orbital or interplanetary link. It omits finite source spectral linewidth, true telescope optics, solar background, jitter spectra, coding, modulator speed, integrated hardware mass, receiver quantum efficiency, detector saturation, thermal management, coherent polarization detection, and electronic power. A carrier-based implementation would also need line of sight and pointing/acquisition/tracking. No SNS canonical reference, accepted baseline, source code, evaluator, quest or simulation world was changed in preparing this package.
