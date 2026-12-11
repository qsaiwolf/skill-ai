#!/usr/bin/env python3
"""Deterministic 3D texel density, VRAM texture budget, and camera FOV calculator."""
import argparse
import json
import math


def calc_texel_density(tex_px: int, uv_coverage: float, world_m: float) -> dict:
    if tex_px <= 0 or not (0 < uv_coverage <= 1.0) or world_m <= 0:
        raise ValueError("Invalid texel density inputs.")
    eff_px = tex_px * math.sqrt(uv_coverage)
    td = eff_px / world_m
    return {
        "texture_px": tex_px,
        "uv_coverage": uv_coverage,
        "world_size_m": world_m,
        "texel_density_px_per_m": round(td, 1),
        "texel_density_px_per_cm": round(td / 100.0, 2),
    }


def calc_vram(width: int, height: int, channels: int = 4, count: int = 1, mipmaps: bool = True) -> dict:
    if min(width, height, channels, count) <= 0:
        raise ValueError("Dimensions must be positive.")
    base_bytes = width * height * channels
    factor = 1.3333 if mipmaps else 1.0
    total_mb = (base_bytes * factor * count) / (1024.0 * 1024.0)
    # BC7/DXT5 compressed (~4:1 to 8:1)
    bc7_mb = total_mb / 4.0
    return {
        "resolution": f"{width}x{height}",
        "count": count,
        "uncompressed_VRAM_MB": round(total_mb, 2),
        "bc7_compressed_VRAM_MB": round(bc7_mb, 2),
    }


def calc_fov(focal_mm: float, sensor_mm: float = 36.0) -> dict:
    if focal_mm <= 0 or sensor_mm <= 0:
        raise ValueError("Focal length and sensor width must be positive.")
    fov_rad = 2.0 * math.atan(sensor_mm / (2.0 * focal_mm))
    return {
        "focal_length_mm": focal_mm,
        "sensor_width_mm": sensor_mm,
        "horizontal_fov_deg": round(math.degrees(fov_rad), 2),
    }


def main():
    p = argparse.ArgumentParser(description="3D Pipeline & Blender Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    td = sub.add_parser("texel")
    td.add_argument("--tex-px", type=int, required=True)
    td.add_argument("--uv-coverage", type=float, default=0.75)
    td.add_argument("--world-m", type=float, required=True)

    vr = sub.add_parser("vram")
    vr.add_argument("--width", type=int, required=True)
    vr.add_argument("--height", type=int, required=True)
    vr.add_argument("--channels", type=int, default=4)
    vr.add_argument("--count", type=int, default=1)

    fv = sub.add_parser("fov")
    fv.add_argument("--focal-mm", type=float, required=True)
    fv.add_argument("--sensor-mm", type=float, default=36.0)

    args = p.parse_args()
    if args.cmd == "texel":
        res = calc_texel_density(args.tex_px, args.uv_coverage, args.world_m)
    elif args.cmd == "vram":
        res = calc_vram(args.width, args.height, args.channels, args.count)
    elif args.cmd == "fov":
        res = calc_fov(args.focal_mm, args.sensor_mm)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
