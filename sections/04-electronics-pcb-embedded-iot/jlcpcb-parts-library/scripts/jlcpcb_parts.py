#!/usr/bin/env python3
"""Headless JLCPCB/LCSC lookup and KiCad library acquisition helper."""

from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from typing import Any


LOCAL_COLUMNS = (
    "LCSC Part",
    "First Category",
    "Second Category",
    "MFR.Part",
    "Package",
    "Solder Joint",
    "Manufacturer",
    "Library Type",
    "Description",
    "Datasheet",
    "Price",
    "Stock",
)


class LookupError(RuntimeError):
    """Expected lookup, data, or safe-write error."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def emit(value: Any, compact: bool = False) -> None:
    print(
        json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":") if compact else None,
            indent=None if compact else 2,
        )
    )


def normalize_lcsc(value: str) -> str:
    normalized = value.strip().upper()
    if normalized.isdigit():
        normalized = f"C{normalized}"
    if not re.fullmatch(r"C[0-9]+", normalized):
        raise LookupError(f"invalid LCSC number: {value!r}")
    return normalized


def require_repo(repo: Path | None) -> Path:
    if repo is None:
        raise LookupError(
            "kicad-jlcpcb-tools checkout is not configured; "
            "pass --repo PATH before the subcommand or set JLCPCB_TOOLS_REPO"
        )
    resolved = repo.expanduser().resolve()
    required = resolved / "easyeda2kicad" / "easyeda" / "easyeda_api.py"
    if not required.is_file():
        raise LookupError(f"kicad-jlcpcb-tools checkout not found at {resolved}")
    return resolved


def add_repo_to_import_path(repo: Path) -> None:
    value = str(repo)
    if value not in sys.path:
        sys.path.insert(0, value)


def quote_fts_phrase(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def escape_like(value: str) -> str:
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def parse_int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def parse_float(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def parse_price_tiers(value: str) -> list[dict[str, int | float | None]]:
    tiers: list[dict[str, int | float | None]] = []
    for entry in (value or "").split(","):
        if not entry or ":" not in entry:
            continue
        quantity_range, raw_price = entry.split(":", 1)
        if "-" not in quantity_range:
            continue
        raw_min, raw_max = quantity_range.split("-", 1)
        minimum = parse_int(raw_min)
        maximum = parse_int(raw_max) if raw_max else None
        price = parse_float(raw_price)
        if minimum is None or price is None:
            continue
        tiers.append(
            {"min_qty": minimum, "max_qty": maximum, "unit_price_usd": price}
        )
    return tiers


def normalize_local_row(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "lcsc": row["LCSC Part"],
        "mpn": row["MFR.Part"],
        "manufacturer": row["Manufacturer"],
        "package": row["Package"],
        "solder_joints": parse_int(row["Solder Joint"]),
        "library_type": row["Library Type"],
        "category": row["First Category"],
        "subcategory": row["Second Category"],
        "description": row["Description"],
        "datasheet": row["Datasheet"],
        "stock_at_snapshot": parse_int(row["Stock"]),
        "price_tiers_at_snapshot": parse_price_tiers(row["Price"]),
    }


def snapshot_metadata(connection: sqlite3.Connection, db_path: Path) -> dict[str, Any]:
    try:
        row = connection.execute(
            "SELECT filename, size, partcount, date, last_update FROM meta LIMIT 1"
        ).fetchone()
    except sqlite3.DatabaseError:
        row = None
    meta: dict[str, Any] = {"database": str(db_path)}
    if row:
        meta.update(
            {
                "source_filename": row["filename"],
                "source_size_bytes": parse_int(row["size"]),
                "part_count": parse_int(row["partcount"]),
                "snapshot_date": row["date"],
                "last_update": row["last_update"],
            }
        )
        try:
            snapshot_day = date.fromisoformat(str(row["date"])[:10])
            meta["snapshot_age_days"] = (
                datetime.now(timezone.utc).date() - snapshot_day
            ).days
        except (TypeError, ValueError):
            meta["snapshot_age_days"] = None
    return meta


def command_local_search(args: argparse.Namespace, repo: Path) -> dict[str, Any]:
    db_path = (
        args.db.expanduser().resolve()
        if args.db
        else repo / "jlcpcb" / "current-parts-fts5.db"
    )
    if not db_path.is_file():
        raise LookupError(f"local parts database not found: {db_path}")

    query_text = (args.query or "").strip()
    if not any(
        [query_text, args.lcsc, args.mpn, args.package, args.manufacturer]
    ):
        raise LookupError("provide a query or at least one exact/filter option")

    where: list[str] = []
    params: list[Any] = []

    if query_text:
        if re.fullmatch(r"[cC]?[0-9]+", query_text):
            where.append('"LCSC Part" = ? COLLATE NOCASE')
            params.append(normalize_lcsc(query_text))
        else:
            tokens = [token for token in query_text.split() if token]
            long_tokens = [token for token in tokens if len(token) >= 3]
            short_tokens = [token for token in tokens if len(token) < 3]
            if long_tokens:
                where.append("parts MATCH ?")
                params.append(
                    " AND ".join(quote_fts_phrase(token) for token in long_tokens)
                )
            searchable = (
                '"LCSC Part" || " " || "MFR.Part" || " " || "Package" || '
                '" " || "Manufacturer" || " " || "Description"'
            )
            for token in short_tokens:
                where.append(f"({searchable}) LIKE ? ESCAPE '\\' COLLATE NOCASE")
                params.append(f"%{escape_like(token)}%")

    if args.lcsc:
        where.append('"LCSC Part" = ? COLLATE NOCASE')
        params.append(normalize_lcsc(args.lcsc))
    for column, value in (
        ("MFR.Part", args.mpn),
        ("Package", args.package),
        ("Manufacturer", args.manufacturer),
    ):
        if value:
            where.append(f'"{column}" LIKE ? ESCAPE \'\\\' COLLATE NOCASE')
            params.append(f"%{escape_like(value)}%")
    if args.library_type != "all":
        where.append('"Library Type" = ? COLLATE NOCASE')
        params.append(args.library_type)
    if args.in_stock:
        where.append('CAST("Stock" AS INTEGER) > 0')

    sort_sql = {
        "stock": 'CAST("Stock" AS INTEGER) DESC, "LCSC Part" ASC',
        "lcsc": 'CAST(SUBSTR("LCSC Part", 2) AS INTEGER) ASC',
        "mpn": '"MFR.Part" COLLATE NOCASE ASC',
    }[args.sort]
    selected = ", ".join(f'"{column}"' for column in LOCAL_COLUMNS)
    sql = (
        f"SELECT {selected} FROM parts WHERE {' AND '.join(where)} "
        f"ORDER BY {sort_sql} LIMIT ?"
    )
    params.append(args.limit)

    try:
        connection = sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        rows = connection.execute(sql, params).fetchall()
        meta = snapshot_metadata(connection, db_path)
        connection.close()
    except sqlite3.DatabaseError as exc:
        raise LookupError(f"local database query failed: {exc}") from exc

    return {
        "source": "local_jlcpcb_snapshot",
        "source_metadata": meta,
        "query": {
            "text": query_text,
            "lcsc": args.lcsc,
            "mpn": args.mpn,
            "package": args.package,
            "manufacturer": args.manufacturer,
            "library_type": args.library_type,
            "in_stock": args.in_stock,
            "sort": args.sort,
            "limit": args.limit,
        },
        "result_count": len(rows),
        "results": [normalize_local_row(row) for row in rows],
        "warning": "Stock, price, and library class are snapshot values; refresh finalists live.",
    }


def command_live_search(args: argparse.Namespace, repo: Path) -> dict[str, Any]:
    if args.limit > 100:
        raise LookupError("live-search --limit must be at most 100")
    add_repo_to_import_path(repo)
    from easyeda2kicad.easyeda.easyeda_api import EasyedaApi

    part_type = {"all": None, "basic": "base", "extended": "expand"}[
        args.library_type
    ]
    result = EasyedaApi().search_jlcpcb_components(
        keyword=args.query,
        page=args.page,
        page_size=args.limit,
        part_type=part_type,
    )
    rows = result.get("results") or []
    if not isinstance(rows, list):
        raise LookupError("live JLCPCB response did not contain a result list")
    return {
        "source": "live_jlcpcb_catalog_api",
        "retrieved_at": utc_now(),
        "query": {
            "text": args.query,
            "page": args.page,
            "limit": args.limit,
            "library_type": args.library_type,
        },
        "catalog_total": result.get("total", 0),
        "result_count": len(rows),
        "results": rows,
        "warning": "Stock, price, MOQ, and library class are point-in-time observations, not reservations or lifecycle evidence.",
    }


def normalize_live_detail(data: dict[str, Any]) -> dict[str, Any]:
    price_tiers = []
    for source_name, key in (("jlcpcb", "jlcPrices"), ("lcsc", "prices")):
        for tier in data.get(key) or []:
            price_tiers.append(
                {
                    "source": source_name,
                    "min_qty": parse_int(tier.get("startNumber")),
                    "max_qty": (
                        None
                        if tier.get("endNumber") in (-1, "-1", None, "")
                        else parse_int(tier.get("endNumber"))
                    ),
                    "unit_price": parse_float(tier.get("productPrice")),
                }
            )
    raw_library_type = data.get("componentLibraryType")
    library_type = {"base": "Basic", "expand": "Extended"}.get(
        raw_library_type, raw_library_type
    )
    return {
        "lcsc": data.get("componentCode"),
        "mpn": data.get("componentModelEn"),
        "manufacturer": data.get("componentBrandEn"),
        "name": data.get("componentName"),
        "reference_prefix": data.get("componentDesignator"),
        "specification": data.get("componentSpecificationEn"),
        "package": data.get("componentSpecificationEn"),
        "library_type": library_type,
        "assembly_process": data.get("assemblyProcess"),
        "category": data.get("firstTypeNameEn"),
        "subcategory": data.get("secondTypeNameEn"),
        "description": data.get("describe"),
        "matched_detail": data.get("matchedPartDetail"),
        "stock": parse_int(data.get("stockCount")),
        "minimum_quantity": parse_int(data.get("leastNumber")),
        "minimum_price": parse_float(data.get("leastNumberPrice")),
        "datasheet": data.get("dataManualUrl"),
        "price_tiers": price_tiers,
        "attributes": [
            {
                "name": attribute.get("attribute_name_en", ""),
                "value": attribute.get("attribute_value_name", ""),
            }
            for attribute in (data.get("attributes") or [])
            if attribute.get("attribute_value_name") not in (None, "", "-")
        ],
    }


def safe_output_file(path: Path, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        raise LookupError(f"output exists; pass --overwrite-output to replace: {path}")


def load_exact_part(
    repo: Path, lcsc: str
) -> tuple[dict[str, Any], dict[str, Any], Any]:
    add_repo_to_import_path(repo)
    from easyeda2kicad.easyeda.easyeda_api import EasyedaApi
    from lcsc_api import LCSC_API

    detail_response = LCSC_API().get_part_data(lcsc)
    if not detail_response.get("success"):
        raise LookupError(
            f"live LCSC/JLCPCB detail failed for {lcsc}: "
            f"{detail_response.get('msg', 'unknown error')}"
        )
    detail = ((detail_response.get("data") or {}).get("data") or {})
    if not detail:
        raise LookupError(f"live detail was empty for {lcsc}")

    api = EasyedaApi()
    cad = api.get_cad_data_of_component(lcsc_id=lcsc)
    if not cad:
        raise LookupError(f"EasyEDA CAD was unavailable for {lcsc}")
    return detail, cad, api


def command_detail(args: argparse.Namespace, repo: Path) -> dict[str, Any]:
    if args.save_raw_cad and not args.output_dir:
        raise LookupError("--save-raw-cad requires --output-dir")
    add_repo_to_import_path(repo)
    from easyeda2kicad.easyeda.easyeda_importer import (
        Easyeda3dModelImporter,
        EasyedaFootprintImporter,
        EasyedaSymbolImporter,
    )
    from easyeda2kicad.kicad.export_kicad_footprint import ExporterFootprintKicad
    from easyeda2kicad.kicad.export_kicad_symbol import ExporterSymbolKicad

    lcsc = normalize_lcsc(args.lcsc)
    detail, cad, api = load_exact_part(repo, lcsc)
    symbol = EasyedaSymbolImporter(cad).get_symbol()
    footprint = EasyedaFootprintImporter(cad).get_footprint()
    model = Easyeda3dModelImporter(cad, download_raw_3d_model=False).output
    ki_symbol = ExporterSymbolKicad(symbol=symbol)
    ki_footprint = ExporterFootprintKicad(footprint=footprint)

    symbol_summary: dict[str, Any] = {
        "name": symbol.info.name,
        "reference_prefix": symbol.info.prefix,
        "pin_count": len(ki_symbol.output.pins),
        "unit_count": 1 + len(symbol.sub_symbols),
        "pin_types_inferred_during_export": True,
    }
    if args.include_pins:
        symbol_summary["pins"] = [
            {
                "number": pin.number,
                "name": pin.name,
                "electrical_type": pin.type.name,
            }
            for pin in ki_symbol.output.pins
        ]

    footprint_summary: dict[str, Any] = {
        "name": footprint.info.name,
        "type": footprint.info.fp_type,
        "pad_count": len(ki_footprint.output.pads),
        "hole_count": len(ki_footprint.output.holes),
    }
    if args.include_pads:
        footprint_summary["pads"] = [
            {
                "number": pad.number,
                "type": pad.type,
                "shape": pad.shape,
                "x_mm": pad.pos_x,
                "y_mm": pad.pos_y,
                "width_mm": pad.width,
                "height_mm": pad.height,
                "drill": pad.drill,
                "layers": pad.layers,
            }
            for pad in ki_footprint.output.pads
        ]

    output_files: list[str] = []
    preview_status: dict[str, bool | None] = {
        "symbol_svg": None,
        "footprint_svg": None,
    }
    if args.output_dir:
        output_dir = args.output_dir.expanduser().resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        previews = api.get_svg_from_api(lcsc_id=lcsc)
        for kind in ("symbol", "footprint"):
            content = previews.get(kind, "")
            preview_status[f"{kind}_svg"] = bool(content)
            if content:
                path = output_dir / f"{lcsc}_{kind}.svg"
                safe_output_file(path, args.overwrite_output)
                path.write_text(content, encoding="utf-8")
                output_files.append(str(path))
        if args.save_raw_cad:
            path = output_dir / f"{lcsc}_easyeda_cad.json"
            safe_output_file(path, args.overwrite_output)
            path.write_text(
                json.dumps(cad, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            output_files.append(str(path))

    return {
        "source": "live_jlcpcb_detail_plus_easyeda_cad",
        "retrieved_at": utc_now(),
        "part": normalize_live_detail(detail),
        "cad": {
            "symbol": symbol_summary,
            "footprint": footprint_summary,
            "model_3d": (
                {"available": True, "name": model.name, "uuid": model.uuid}
                if model
                else {"available": False}
            ),
            "previews": preview_status,
        },
        "output_files": output_files,
        "warnings": [
            "Verify all symbol pins and footprint geometry against the current manufacturer datasheet/package drawing.",
            "Inferred KiCad electrical pin types are heuristic and require review.",
            "The SVG endpoint shows only the first symbol unit for multi-unit devices.",
        ],
    }


def safe_kicad_name(value: str, fallback: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.+\-]", "_", (value or "").strip())
    cleaned = re.sub(r"_+", "_", cleaned).strip("._")
    return cleaned or fallback


def validate_library_name(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_.+\-]+", value):
        raise LookupError(
            "library nickname may contain only letters, digits, underscore, dot, plus, and hyphen"
        )
    return value


def ensure_kicad_project(path: Path) -> Path:
    project = path.expanduser().resolve()
    if not project.is_dir():
        raise LookupError(f"project directory does not exist: {project}")
    markers = (
        list(project.glob("*.kicad_pro"))
        + list(project.glob("*.kicad_sch"))
        + list(project.glob("*.kicad_pcb"))
    )
    if not markers:
        raise LookupError(f"no KiCad project files found in {project}")
    return project


def check_project_table_collision(
    table_path: Path, library_name: str, expected_uri: str
) -> None:
    if not table_path.is_file():
        return
    content = table_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf'\(lib\s+\(name\s+"{re.escape(library_name)}"\).*?'
        rf'\(uri\s+"([^"]+)"\)',
        re.DOTALL,
    )
    match = pattern.search(content)
    if match and match.group(1) != expected_uri:
        raise LookupError(
            f"library nickname {library_name!r} already maps to "
            f"{match.group(1)!r} in {table_path}"
        )


def command_export(args: argparse.Namespace, repo: Path) -> dict[str, Any]:
    if not args.confirm_project_write:
        raise LookupError("export requires --confirm-project-write")
    add_repo_to_import_path(repo)
    from easyeda2kicad.easyeda.easyeda_importer import (
        Easyeda3dModelImporter,
        EasyedaFootprintImporter,
        EasyedaSymbolImporter,
    )
    from easyeda2kicad.kicad.export_kicad_3d_model import Exporter3dModelKicad
    from easyeda2kicad.kicad.export_kicad_footprint import ExporterFootprintKicad
    from easyeda2kicad.kicad.export_kicad_symbol import (
        ExporterSymbolKicad,
        id_already_in_symbol_lib,
    )
    from library_tables import register_libraries

    lcsc = normalize_lcsc(args.lcsc)
    project = ensure_kicad_project(args.project)
    library_name = validate_library_name(args.library)
    detail, cad, api = load_exact_part(repo, lcsc)

    ee_symbol = EasyedaSymbolImporter(cad).get_symbol()
    ee_footprint = EasyedaFootprintImporter(cad).get_footprint()
    symbol_name = safe_kicad_name(
        args.symbol_name or detail.get("componentModelEn") or ee_symbol.info.name,
        lcsc,
    )
    package_name = safe_kicad_name(ee_footprint.info.name, lcsc)
    ee_symbol.info.name = symbol_name
    ee_symbol.info.package = package_name
    ee_symbol.info.prefix = detail.get("componentDesignator") or ee_symbol.info.prefix
    ee_symbol.info.datasheet = detail.get("dataManualUrl") or ee_symbol.info.datasheet
    ee_symbol.info.lcsc_id = lcsc
    ee_symbol.info.manufacturer = (
        detail.get("componentBrandEn") or ee_symbol.info.manufacturer
    )
    ee_symbol.info.mpn = detail.get("componentModelEn") or ee_symbol.info.mpn
    ee_symbol.info.description = detail.get("describe") or ee_symbol.info.description
    ee_footprint.info.name = package_name
    ee_footprint.info.lcsc_id = lcsc
    ee_footprint.info.manufacturer = ee_symbol.info.manufacturer
    ee_footprint.info.mpn = ee_symbol.info.mpn
    ee_footprint.info.description = ee_symbol.info.description

    library_dir = project / "jlcpcb"
    symbol_path = library_dir / f"{library_name}.kicad_sym"
    footprint_dir = library_dir / f"{library_name}.pretty"
    footprint_path = footprint_dir / f"{package_name}.kicad_mod"
    model_dir = library_dir / "3dmodels"
    expected_symbol_uri = f"${{KIPRJMOD}}/jlcpcb/{library_name}.kicad_sym"
    expected_footprint_uri = f"${{KIPRJMOD}}/jlcpcb/{library_name}.pretty"
    check_project_table_collision(
        project / "sym-lib-table", library_name, expected_symbol_uri
    )
    check_project_table_collision(
        project / "fp-lib-table", library_name, expected_footprint_uri
    )
    if footprint_path.exists() and not args.overwrite:
        raise LookupError(
            f"footprint exists; pass --overwrite to replace: {footprint_path}"
        )
    if symbol_path.exists() and id_already_in_symbol_lib(
        str(symbol_path), symbol_name
    ):
        if not args.overwrite:
            raise LookupError(
                f"symbol {symbol_name!r} exists; pass --overwrite to replace it"
            )

    # Keep the plugin's native "LCSC Part" field and add the conventional
    # schematic/BOM field used by the installed kicad-bom workflow.
    symbol_exporter = ExporterSymbolKicad(
        symbol=ee_symbol,
        lib_path=str(symbol_path),
        custom_fields={"LCSC": lcsc},
    )
    footprint_exporter = ExporterFootprintKicad(footprint=ee_footprint)
    model_exporter = None
    model_files: list[str] = []
    warnings = [
        "Generated CAD requires kicad-symbol and kicad-footprint review against authoritative manufacturer documents.",
        "Pin electrical types include heuristic inference.",
    ]
    if args.include_3d:
        model = Easyeda3dModelImporter(
            cad, download_raw_3d_model=True, api=api
        ).output
        model_exporter = Exporter3dModelKicad(model_3d=model)
        if not model_exporter.output:
            footprint_exporter.output.model_3d = None
            warnings.append(
                "No exportable 3D model was available; footprint model reference omitted."
            )
        else:
            model_name = safe_kicad_name(model_exporter.output.name, lcsc)
            model_exporter.output.name = model_name
            if footprint_exporter.output.model_3d:
                footprint_exporter.output.model_3d.name = model_name
            for suffix in (".wrl", ".step"):
                candidate = model_dir / f"{model_name}{suffix}"
                if candidate.exists() and not args.overwrite:
                    raise LookupError(
                        f"3D model exists; pass --overwrite to replace: {candidate}"
                    )
    else:
        footprint_exporter.output.model_3d = None

    library_dir.mkdir(parents=True, exist_ok=True)
    footprint_dir.mkdir(parents=True, exist_ok=True)
    symbol_exporter.save_to_lib(
        lib_path=str(symbol_path),
        footprint_lib_name=library_name,
        overwrite=args.overwrite,
    )
    model_reference = "${KIPRJMOD}/jlcpcb/3dmodels"
    footprint_exporter.export(
        footprint_full_path=str(footprint_path),
        model_3d_path=model_reference,
    )
    if model_exporter and model_exporter.output:
        model_exporter.export(output_dir=str(model_dir), overwrite=args.overwrite)
        model_files = [
            str(path)
            for path in (
                model_dir / f"{model_exporter.output.name}.wrl",
                model_dir / f"{model_exporter.output.name}.step",
            )
            if path.exists()
        ]
        warnings.append(
            "STEP is copied from the source and may need transform review when the source model has nonzero translation."
        )

    register_libraries(str(project), library_name)
    for table_path, expected_uri in (
        (project / "sym-lib-table", expected_symbol_uri),
        (project / "fp-lib-table", expected_footprint_uri),
    ):
        content = (
            table_path.read_text(encoding="utf-8") if table_path.is_file() else ""
        )
        if (
            f'(name "{library_name}")' not in content
            or expected_uri not in content
        ):
            raise LookupError(
                f"library registration could not be verified in {table_path}"
            )

    return {
        "source": "live_jlcpcb_detail_plus_easyeda_cad",
        "retrieved_at": utc_now(),
        "project": str(project),
        "library": library_name,
        "part": {
            "lcsc": lcsc,
            "mpn": ee_symbol.info.mpn,
            "manufacturer": ee_symbol.info.manufacturer,
            "datasheet": ee_symbol.info.datasheet,
        },
        "written": {
            "symbol_library": str(symbol_path),
            "symbol_name": symbol_name,
            "footprint": str(footprint_path),
            "footprint_name": package_name,
            "models": model_files,
            "symbol_library_table": str(project / "sym-lib-table"),
            "footprint_library_table": str(project / "fp-lib-table"),
        },
        "warnings": warnings,
    }


def positive_int(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be greater than zero")
    return number


def build_parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(
        description=(
            "Search JLCPCB/LCSC parts and inspect or import EasyEDA-derived KiCad CAD."
        )
    )
    configured_repo = os.environ.get("JLCPCB_TOOLS_REPO")
    root.add_argument(
        "--repo",
        type=Path,
        default=Path(configured_repo) if configured_repo else None,
        help="plugin checkout path (overrides JLCPCB_TOOLS_REPO; no default checkout)",
    )
    root.add_argument("--compact", action="store_true", help="emit compact JSON")
    subparsers = root.add_subparsers(dest="command", required=True)

    local = subparsers.add_parser(
        "local-search", help="search the local FTS snapshot"
    )
    local.add_argument("query", nargs="?", default="")
    local.add_argument("--db", type=Path)
    local.add_argument("--lcsc")
    local.add_argument("--mpn")
    local.add_argument("--package")
    local.add_argument("--manufacturer")
    local.add_argument(
        "--library-type",
        choices=("all", "Basic", "Extended", "Preferred"),
        default="all",
    )
    local.add_argument("--in-stock", action="store_true")
    local.add_argument(
        "--sort", choices=("stock", "lcsc", "mpn"), default="stock"
    )
    local.add_argument("--limit", type=positive_int, default=20)

    live = subparsers.add_parser(
        "live-search", help="query the current JLCPCB catalog"
    )
    live.add_argument("query")
    live.add_argument("--page", type=positive_int, default=1)
    live.add_argument("--limit", type=positive_int, default=20)
    live.add_argument(
        "--library-type", choices=("all", "basic", "extended"), default="all"
    )

    detail = subparsers.add_parser(
        "detail", help="get exact live detail and CAD summary"
    )
    detail.add_argument("lcsc")
    detail.add_argument("--include-pins", action="store_true")
    detail.add_argument("--include-pads", action="store_true")
    detail.add_argument("--output-dir", type=Path)
    detail.add_argument("--save-raw-cad", action="store_true")
    detail.add_argument("--overwrite-output", action="store_true")

    export = subparsers.add_parser(
        "export", help="write a selected part into a KiCad project library"
    )
    export.add_argument("lcsc")
    export.add_argument("--project", type=Path, required=True)
    export.add_argument("--library", default="JLCPCB")
    export.add_argument("--symbol-name")
    export.add_argument("--include-3d", action="store_true")
    export.add_argument("--overwrite", action="store_true")
    export.add_argument("--confirm-project-write", action="store_true")
    return root


def main() -> None:
    root = build_parser()
    args = root.parse_args()
    try:
        repo = require_repo(args.repo)
        handlers = {
            "local-search": command_local_search,
            "live-search": command_live_search,
            "detail": command_detail,
            "export": command_export,
        }
        result = handlers[args.command](args, repo)
        emit(result, compact=args.compact)
    except Exception as exc:  # CLI boundary: always return machine-readable failure.
        emit(
            {"error": str(exc), "command": getattr(args, "command", None)},
            compact=args.compact,
        )
        raise SystemExit(2) from None


if __name__ == "__main__":
    main()
