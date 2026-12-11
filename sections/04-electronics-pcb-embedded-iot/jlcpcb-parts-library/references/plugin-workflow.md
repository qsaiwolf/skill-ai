# Plugin workflow and provenance

## Contents

- Plugin capabilities and source map
- Dependencies and setup
- Lookup modes
- Headless command examples
- KiCad import behavior
- Review boundaries and known limitations

## Plugin capabilities and source map

The wrapper imports code from a separate `kicad-jlcpcb-tools` checkout; that
code is not bundled with this skill. Pass `--repo <path>` before the subcommand
or set `JLCPCB_TOOLS_REPO`. An explicit `--repo` takes precedence. Missing
configuration produces a JSON error with a nonzero exit; no default checkout
is assumed.

The relevant feature was introduced by these commits:

- `29e0f6cc5d7d21c393ba8336310f69cb8058a6b1` — JLCPCB search, inline previews, EasyEDA-to-KiCad symbol/footprint/3D conversion, project library creation, and library registration.
- `df9377ac17db8082ed6a42a4e193f2cfa913a685` — pin-type inference, library selector, and datasheet button.

Key implementation files:

| File | Capability |
|---|---|
| `jlcpcb/current-parts-fts5.db` | Legacy unmaintained local snapshot; never use for sourcing decisions |
| `library.py` | GUI search backed by the legacy local snapshot |
| `easyeda2kicad/easyeda/easyeda_api.py` | Anonymous live JLCPCB search, EasyEDA CAD/SVG/model retrieval |
| `lcsc_api.py` | Exact live component detail |
| `easyeda2kicad/easyeda/easyeda_importer.py` | EasyEDA symbol, footprint, and 3D parsing |
| `easyeda2kicad/kicad/export_kicad_symbol.py` | KiCad symbol conversion and inferred pin electrical types |
| `easyeda2kicad/kicad/export_kicad_footprint.py` | KiCad footprint conversion |
| `easyeda2kicad/kicad/export_kicad_3d_model.py` | WRL and STEP model export |
| `library_save_dialog.py` | GUI Add-to-Library workflow and editable fields |
| `library_tables.py` | Project symbol/footprint library registration |

## Dependencies and setup

- **Python 3.10+** runs the headless wrapper and the plugin modules it imports.
- **Plugin checkout:** the inspected source is
  [kicad-jlcpcb-tools](https://github.com/roman01la/kicad-jlcpcb-tools), at
  `df9377ac17db8082ed6a42a4e193f2cfa913a685`. Use that revision or a compatible
  revision containing both feature commits above. A generic upstream or PyPI
  installation is not a substitute for the required checkout modules.
- **Python packages:** `requests>=2.28` is required by `lcsc_api.py` for
  `detail` and `export`; its own dependencies are installed by pip.
  `certifi` is optionally used by the EasyEDA API for TLS certificate roots.
  The inspected headless import path otherwise uses the standard library.
- **Network:** live catalog, detail, CAD, previews, and model retrieval use
  JLCPCB/LCSC and EasyEDA services. The exposed wrapper commands do not require
  an API key. Availability and response formats are controlled externally.
- **KiCad and companion skills:** needed for the subsequent design, CAD review,
  and GUI workflows, not to run headless lookup or conversion. The wrapper does
  not invoke `kicad-cli`, `pcbnew`, or `wxPython`. The full plugin's GUI and
  database tooling have separate dependencies; consult its own documentation.
- **Optional:** `jq` can filter JSON output. The legacy local FTS database is
  neither included here nor required for live lookup; do not use it for selection.

In a Python environment with `requests` installed, configure an existing
compatible checkout (replace the example path):

```bash
export JLCPCB_TOOLS_REPO="/path/to/kicad-jlcpcb-tools"
python3 scripts/jlcpcb_parts.py live-search STM32F103C8T6 --limit 10
```

Alternatively, pass `--repo /path/to/kicad-jlcpcb-tools` before each subcommand.
The wrapper does not download or install dependencies automatically.

## Lookup modes

### Legacy local snapshot — prohibited for selection

The bundled FTS database is old and is not maintained. Do not use it for broad
discovery, exact-MPN lookup, LCSC mapping, package selection, stock, price,
library class, or fallback when the network is unavailable. Stale LCSC IDs can
resolve to unrelated parts in the current catalog. The `local-search` command
remains in the wrapper only as a legacy diagnostic and must not be used by this
skill.

### Live catalog search

The anonymous JLCPCB search endpoint returns normalized fields:

```text
lcsc, name, model, brand, package, category, stock, type,
price, price_breaks, min_qty, reel_qty, description, url,
datasheet, attributes
```

This is a timestamped procurement observation. It does not prove the inventory
will remain when an order is placed or that the part is suitable.

Search ranking is fuzzy. An exact-MPN query can return a near or unrelated
model first, especially with a small `--limit`. Inspect the returned `model`,
manufacturer, and package; require an exact orderable-MPN match before using an
LCSC code, then confirm it with live `detail` when that endpoint has a record.

### Exact detail and CAD

Exact `detail` lookup combines the LCSC/JLCPCB detail response with EasyEDA CAD.
The summary reports symbol name, pin/unit count, footprint name/type/pad count,
3D model name/UUID, and optional inferred pin or pad mappings. An output directory
also receives the symbol and footprint SVG previews. Raw CAD is saved only with
`--save-raw-cad`.

## Headless command examples

Commands are run from the skill directory with `JLCPCB_TOOLS_REPO` configured
as described above:

```bash
python3 scripts/jlcpcb_parts.py live-search 'STM32F103 LQFP-48' --limit 10
python3 scripts/jlcpcb_parts.py live-search STM32F103C8T6 --limit 10
python3 scripts/jlcpcb_parts.py detail C8734 --include-pins
python3 scripts/jlcpcb_parts.py detail C8734 --output-dir /absolute/review/path
python3 scripts/jlcpcb_parts.py export C8734 --project /absolute/kicad/project --confirm-project-write
```

Use the live query text for MPN, manufacturer, package, and functional terms;
use `--library-type` when Basic/Extended filtering is relevant. Compare
electrical fit before stock.

The script emits JSON so another agent can filter results with `jq` and retain
provenance. Network failures use a nonzero exit and do not synthesize fallback
values.

## KiCad import behavior

The headless export creates or extends:

```text
<project>/jlcpcb/<library>.kicad_sym
<project>/jlcpcb/<library>.pretty/<package>.kicad_mod
<project>/jlcpcb/3dmodels/<model>.wrl       # with --include-3d
<project>/jlcpcb/3dmodels/<model>.step      # when available
<project>/sym-lib-table
<project>/fp-lib-table
```

The footprint's WRL reference uses `${KIPRJMOD}/jlcpcb/3dmodels`, avoiding a
machine-specific absolute path. Existing library entries are preserved, and
existing generated assets are not replaced without `--overwrite`. The generated
symbol retains the converter's native `LCSC Part` property and adds `LCSC` for
compatibility with the installed `kicad-bom` workflow.

The GUI remains useful for interactive footprint/3D preview and model-offset
controls, but its search results come from the legacy local snapshot. Resolve
and verify the exact LCSC code with headless `live-search`/`detail` first, then
use the GUI only for CAD inspection or import. A typed library nickname is
implemented as a project-local file under
`<project>/jlcpcb/`; choosing the name of a global library does not make the GUI
write into that global library path. Prefer a unique project-local nickname to
avoid shadowing or ambiguity.

## Review boundaries and known limitations

- Pin electrical types are inferred from names and component context during KiCad symbol export. The heuristic can improve ERC but is not authoritative.
- EasyEDA SVG preview returns the first symbol unit only for multi-unit parts.
- Footprint pad geometry, numbering, courtyard, paste/mask, thermal-pad treatment, and assembly orientation need comparison with the current manufacturer package drawing and JLCPCB process needs.
- The plugin's GUI currently passes an absolute 3D-model directory into generated footprints. The headless wrapper instead writes a `${KIPRJMOD}` reference.
- WRL generation accounts for the plugin's model transform path. STEP geometry is copied as received; the exporter source notes that nonzero model translations may leave STEP visually misplaced. Review both models in KiCad.
- The JLCPCB, LCSC, and EasyEDA endpoints are unofficial integration surfaces and may change without notice.
- A datasheet link supplied by the catalog is not necessarily the newest manufacturer revision. Prefer the manufacturer's current document for approval.
