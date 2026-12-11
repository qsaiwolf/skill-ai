---
name: jlcpcb-parts-library
description: Search the live JLCPCB/LCSC parts catalog, inspect EasyEDA CAD, and retrieve or import KiCad symbols, footprints, previews, and 3D models through the local kicad-jlcpcb-tools plugin. Use for JLCPCB candidate discovery and library acquisition; use kicad-bom and domain skills to decide electrical suitability.
---

# JLCPCB Parts Library

Use the local `kicad-jlcpcb-tools` wrapper and conversion code with its live catalog endpoints as a vendor-specific acquisition layer. Do not treat catalog matches or generated CAD as an engineering approval.

## Always use the live catalog

Use `scripts/jlcpcb_parts.py` with a separately installed `kicad-jlcpcb-tools`
checkout. Pass `--repo <path>` before the subcommand or set `JLCPCB_TOOLS_REPO`;
there is no machine-specific default. The headless helper requires Python 3.10+
and `requests` for `detail`/`export`. See
[references/plugin-workflow.md](references/plugin-workflow.md#dependencies-and-setup)
for the required plugin revision and setup.

With the checkout configured:

- Use `live-search` for every candidate search, including broad discovery, exact-MPN lookup, availability ranking, and mapping verification.
- Treat `live-search` results as fuzzy. For an exact MPN, request enough results to find and compare the returned `model` field; never accept the first result merely because the query was exact. Confirm the selected LCSC code with `detail` when available.
- Never use `local-search`. The bundled FTS database is an unmaintained legacy snapshot: catalog IDs, MPN mappings, lifecycle text, stock, pricing, and Basic/Extended status can all be wrong.
- If live search is unavailable or returns an error, report that the catalog could not be verified. Do not fall back to the local database.
- Use `detail C12345` for one exact LCSC number, live part properties, datasheet URL, and CAD availability. Add `--include-pins` or `--include-pads` only when the detailed mapping is useful.
- Add `--output-dir <dir>` to `detail` only when the user wants SVG previews or raw CAD evidence saved.
- Use `export C12345 --project <dir> --confirm-project-write` only when the user asked to add library files to that KiCad project. It is non-overwriting unless `--overwrite` is explicitly supplied.

Run `python3 scripts/jlcpcb_parts.py --help` for the full interface. Read [references/plugin-workflow.md](references/plugin-workflow.md) when importing CAD, troubleshooting sources, or explaining provenance and known plugin limitations.

## Selection workflow

1. Establish the real electrical, environmental, lifecycle, package, and assembly requirements. Use `$kicad-bom` and the relevant power, interface, mixed-signal, driver, or architecture skill for suitability.
2. Discover candidates with `live-search` and retain exact LCSC number, manufacturer, exact MPN, package, live library class, retrieval time, and datasheet URL.
3. Use live `detail` on finalists. Record retrieval time, stock, price tiers, MOQ, reel quantity, and Basic/Extended status. Volatile results are observations, not guarantees.
4. Open the current manufacturer datasheet and verify ratings, orderable suffix, package drawing, pinout, lifecycle, and application constraints. Catalog attributes are search aids.
5. Inspect the fetched symbol, footprint, and 3D availability. Compare symbol pins and footprint pads against the manufacturer documents before use.
6. If the user requests import, prefer a unique project-local library nickname, preserve existing files by default, then hand the generated symbol and footprint to `$kicad-symbol` and `$kicad-footprint` for authoritative review.
7. Use `$kicad-schematic` to apply MPN, Manufacturer, LCSC, Datasheet, and Footprint fields to source schematics. Do not patch a generated BOM as the source of truth.

## Report a decision-ready result

For each shortlisted part include exact MPN/LCSC, package, Basic/Extended class, live stock timestamp, price tier at the requested quantity, technical fit, unresolved evidence, CAD availability, and disposition: `candidate`, `selected_pending_verification`, or `rejected`.

Keep these concepts separate:

- **catalog match:** live text/attribute match from JLCPCB;
- **procurement observation:** live stock, price, MOQ, and library class at a timestamp;
- **electrical approval:** supported by the manufacturer datasheet and design calculations;
- **library approval:** symbol pin mapping and footprint geometry verified against authoritative drawings;
- **assembly approval:** confirmed against current JLCPCB capabilities and the actual order configuration.

## Guardrails

- Never substitute a near MPN or package without the user's design requirements proving equivalence.
- Never invoke `local-search` or use the local FTS database for discovery, filtering, fallback, or verification.
- EasyEDA/JLCPCB CAD is third-party source material. Generated pin types include heuristics and must be reviewed, especially power, open-drain, no-connect, and multifunction pins.
- The preview endpoint returns only the first symbol unit for multi-unit devices; use parsed CAD and the generated library for full-unit review.
- Do not overwrite an existing symbol, footprint, or model unless the user explicitly requested replacement and the target was inspected.
- Treat API endpoints as unofficial/unstable. Surface empty or failed responses rather than inventing data.
- Do not conflate JLCPCB stock with LCSC stock, long-term availability, or lifecycle status.
