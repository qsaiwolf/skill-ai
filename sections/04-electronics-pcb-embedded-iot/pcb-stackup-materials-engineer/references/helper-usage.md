# Stack-up screening helper

Run with Python 3.10+ from any directory, using the actual installed skill directory in place of `SKILL_DIR`:

```sh
python3 SKILL_DIR/scripts/stackup_screen.py construction.json
```

All runtime imports are standard library. The helper reads only the supplied JSON and writes JSON to stdout; it does not change files or contact a supplier. Numeric inputs must be finite; IDs must be unique. No default material values or target thickness are supplied.

## Input example

Illustrative arithmetic, not a recommended fabrication construction. Save this JSON as `construction.json` in the user's chosen working directory:

```json
{
  "units": "mm",
  "thickness_basis": "Separate finished copper and cured dielectric; mask and finish excluded from both target and sum",
  "target_thickness": {"min": 0.95, "nominal": 1.0, "max": 1.05},
  "layers": [
    {"id": "top_copper", "thickness": {"min": 0.03, "nominal": 0.035, "max": 0.04}},
    {"id": "cured_core_dielectric", "thickness": {"min": 0.90, "nominal": 0.93, "max": 0.96}},
    {"id": "bottom_copper", "thickness": {"min": 0.03, "nominal": 0.035, "max": 0.04}}
  ],
  "plane_capacitance": {
    "relative_permittivity": 4.0,
    "overlap_area_mm2": 100.0,
    "dielectric_thickness_mm": 0.93
  },
  "rlgc_screen": {
    "frequency_hz": 1000000000,
    "r_ohm_per_m": 2.0,
    "l_h_per_m": 4e-7,
    "g_s_per_m": 0.002,
    "c_f_per_m": 1e-10,
    "max_low_loss_ratio": 0.01
  }
}
```

Each layer's `thickness` has positive `min <= nominal <= max`. Use non-overlapping constituents; a copper-inclusive core plus the same copper again is wrong even if the arithmetic succeeds. `thickness_basis` records the user's accounting assertion; the script cannot validate it from a label. Target bounds use the same convention. Internal sums retain full precision; comparisons tolerate only numerical roundoff at the 1e-12 mm scale.

The example totals 0.96/1.00/1.04 mm, entirely inside the supplied interval. A nominal result inside the target with min/max outside it returns `nominal_within_target_interval: true` and `full_interval_within_target: false`. Negative lower/upper margins indicate a violated corner. This is a conservative interval envelope, not a statistical yield estimate.

`plane_capacitance` is optional and independent of thickness closure. It uses `C = epsilon0 * er * overlap_area / separation`, converting mm² and mm to SI. Inputs must represent the chosen plane pair, not total board thickness by default. The example's ideal capacitance is about 3.808 pF. Uniform field assumptions omit fringing, voids, vias, loss and distributed resonances; the result is not a PDN impedance model.

`rlgc_screen` is optional and independent of thickness closure. Supply per-unit-length SI values at the named frequency. The helper calculates `R/(omega*L)`, `G/(omega*C)`, lossless `sqrt(L/C)` impedance and `1/sqrt(L*C)` phase velocity. Both ratios must satisfy a user-supplied `max_low_loss_ratio` for its comparison to pass; checking conductor loss alone is insufficient. Values are not extracted from geometry, and the lossless identities are not valid broadband loss or dispersion predictions.

Malformed/missing inputs produce a nonzero exit and no result JSON. Valid calculations return exit zero even when a supplied thickness or low-loss screen is exceeded; inspect result fields. Neither exit zero nor a boolean means impedance, loss, reliability, or fabrication approval.
