# Differential-delay budget helper

```sh
python3 SKILL_DIR/scripts/channel_budget.py delay-budget.json
```

Replace `SKILL_DIR` with the actual skill directory; no fixed machine path is required. Python 3.10+ standard library only. Reads the specified JSON, prints JSON, and does not modify files or call a solver.

## Input example

The delays below deliberately cancel at the receiver while retaining local mismatch. They are illustrative, not extracted from a real route:

```json
{
  "symbol_rate_gbaud": 10,
  "fastest_edge_ps": 35,
  "analysis_frequency_ghz": 5,
  "segments": [
    {"id": "package_escape", "p_delay_ps": 105, "n_delay_ps": 95},
    {"id": "route_compensation", "p_delay_ps": 95, "n_delay_ps": 105}
  ],
  "max_total_skew_ps": 5,
  "max_segment_skew_ps": 5,
  "max_cumulative_skew_ps": 5
}
```

Use positive symbol rate in Gbaud, **not payload bit rate**. UI is `1000 / symbol_rate_gbaud` ps. Multi-level modulation or encoding may make symbol rate different from bit rate; derive it from the actual operating mode.

Each ordered segment has a unique ID and nonnegative P/N delays in ps from a stated source. Use corresponding physical path sections, include relevant package/connector/material contributions, and retain source/corner information in the channel artifact. The helper cannot extract these delays or infer whether segmentation adequately samples local imbalance.

The three limits are optional, nonnegative, and user-supplied: absolute end-to-end mismatch, maximum absolute segment mismatch, and maximum absolute cumulative mismatch at supplied checkpoints. They are distinct metrics; none is a universal protocol rule. With no limit, no acceptance comparison is emitted.

`fastest_edge_ps` is optional and adds the supplied complete one-way path delay divided by edge time and `2*delay/edge` screens. No fixed threshold is applied. `analysis_frequency_ghz` is optional and reports `360*f*Delta_t` degrees using the signed end-to-end skew; it is not a broadband modal or mode-conversion result.

The example has UI 100 ps, 200 ps total delay in both legs, 0 ps end-to-end mismatch, and 10 ps maximum segment and checkpoint mismatch. Only the supplied total-skew comparison passes. A zero final skew does not imply a balanced path or an open eye.

All values must be finite. Malformed/missing input exits nonzero with no result JSON. Valid calculations exit zero even for a violated supplied budget. Output is `screening_only`: no geometry extraction, loss, coupling, broadband mode conversion, jitter, CDR, eye or BER result is computed.
