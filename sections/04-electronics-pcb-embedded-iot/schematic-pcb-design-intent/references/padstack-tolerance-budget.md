# Pad-stack and escape tolerance budget

## Resolve geometry and process before arithmetic

Record the exact package land pattern and revision, board stack-up, via type and span, fabrication site/process, finished-hole requirement, tool size/tolerance, plating, hole location/registration, copper etch tolerance, functional/nonfunctional pads, antipads and nearby plane webs. Ask whether supplied tolerances are radial, diametral, per feature, or total relative displacement. Do not add a diametral tolerance as if it were radial or double-count a combined registration allowance.

For annular ring, evaluate the largest relevant hole/drill and smallest retained land with worst relative offset. Clarify which boundary and layer the supplier's rule uses. Finished-hole size after plating is not automatically the correct drill-breakout boundary. For aspect ratio, use the actual drilled/plated span and the **same diameter basis as the process limit**; blind/buried vias do not necessarily span the board.

For antipads, identify the largest conducting obstacle on that plane: retained pad, barrel/plating envelope, or other actual geometry. A drill-based clearance is not enough when a larger nonfunctional pad remains. Check both minimum clearance and the residual plane web between neighboring antipads, including relative displacement. Electrical voltage clearance, impedance and return-path sufficiency need their own evidence.

## Escape and special processes

- Check pitch, land, trace width/spacing, mask geometry, assembly access and manufacturable escape layers together. A CAD library preview is not a tolerance analysis.
- Evaluate antipad changes against return continuity, power-plane current paths and via/channel impedance; optimize in context.
- Specify via filling, capping, planarization, via-in-pad, plating and solder-wicking constraints with the assembler/fabricator.
- For backdrill define side, tool/diameter, controlled depth and tolerance, remaining-stub objective, keep-outs, affected reference planes, verification method and approved process. Do not use a universal bit-rate exemption or stub length.
- Check microvia stacking/staggering, interfaces and reflow reliability through actual supplier qualification. An aspect ratio alone cannot establish reliability.

## Helper commands

The existing `scripts/interconnect_screen.py` uses Python's standard library and prints JSON. Replace `SKILL_DIR` with the actual skill directory. Illustrative dimensions and criteria below are not fabricator requirements:

```sh
python3 SKILL_DIR/scripts/interconnect_screen.py via-aspect \
  --board-thickness-mm 1.6 --tool-drill-mm 0.25 --max-aspect-ratio 8

python3 SKILL_DIR/scripts/interconnect_screen.py padstack \
  --min-pad-mm 0.5 --max-drill-mm 0.3 --hole-to-pad-offset-radial-mm 0.05 \
  --min-antipad-mm 0.7 --max-antipad-mm 0.8 --max-obstacle-mm 0.5 \
  --obstacle-to-antipad-offset-radial-mm 0.05 \
  --min-pitch-mm 1.0 --antipad-pair-closing-mm 0.04 \
  --required-annular-ring-mm 0.04 --required-antipad-clearance-mm 0.04 \
  --required-plane-web-mm 0.1
```

`via-aspect` retains `--finished-hole-mm` as an alternative, mutually exclusive with `--tool-drill-mm`, and reports the chosen basis. The legacy `--board-thickness-mm` flag means actual drill span for a partial-depth structure. **No default maximum ratio is assumed anymore**: omitted `--max-aspect-ratio` yields `screening_pass: null`. Explicit limits still only compare geometry on the declared basis.

For circular geometry, the `padstack` subcommand calculates:

- minimum annular ring = `(min_pad - max_drill)/2 - hole_to_pad_offset_radial`;
- minimum antipad clearance = `(min_antipad - max_obstacle)/2 - obstacle_to_antipad_offset_radial`;
- minimum plane web = `min_pitch - max_antipad - antipad_pair_closing`.

All dimensions are mm. Offsets must already be combined worst relative offsets on the relevant layer. `antipad_pair_closing` is the total reduction of center separation, **not a per-antipad radial tolerance**; do not subtract it again if included in `min_pitch`. The web formula assumes equal circular antipads. Select min/max dimensions without counting the same tolerance twice. Unmodeled anisotropic, slot, noncircular, or correlated geometry requires a different analysis.

The example gives 0.05 mm ring, 0.05 mm antipad clearance, and 0.16 mm web. Optional `--required-*` inputs add individual margin comparisons; no universal thresholds are supplied. Comparisons tolerate only numerical roundoff at the 1e-12 mm scale. Negative geometric results expose overlap/breakout rather than being clamped to zero. Valid calculations exit zero even if a budget fails. No fabrication, current capacity, clearance safety, yield or reliability approval is implied.

## Record and sources

Add `padstack_budgets` to `pcb-design-intent.yaml`: feature/package/layer IDs, min/max dimensions, tolerance definitions and source, equations/results, actual supplier limits on the same basis, uncertainty, release revision and verification. Link construction/channel dependencies and unresolved CAM questions.

Original synthesis of Ritchey, *Right the First Time*, Volume 2 (2007), pad-stack and fabrication discussions; no historical drill table is bundled. See [TI high-speed layout guidelines](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf) for via/return-path mechanisms and [IPC's microvia reliability warning](https://www.electronics.org/news-release/ipc-issues-electronics-industry-warning-printed-board-microvia-reliability-high) for process-specific qualification concerns. Obtain current project-specific process limits from the selected supplier.
