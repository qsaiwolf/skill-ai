#!/usr/bin/env python3
"""Deterministic video bitrate/size, aspect crop, print DPI, and timecode calculator."""
import argparse
import json
import math


def calc_file_size(v_kbps: float, a_kbps: float, duration_s: float) -> dict:
    if v_kbps < 0 or a_kbps < 0 or duration_s <= 0:
        raise ValueError("Invalid bitrate or duration.")
    total_kbps = v_kbps + a_kbps
    mb = (total_kbps * duration_s) / (8.0 * 1024.0)
    gb = mb / 1024.0
    return {
        "total_kbps": round(total_kbps, 1),
        "duration_s": duration_s,
        "estimated_size_MB": round(mb, 2),
        "estimated_size_GB": round(gb, 4),
    }


def calc_aspect_crop(src_w: int, src_h: int, ratio_str: str) -> dict:
    parts = ratio_str.split(":")
    if len(parts) != 2:
        raise ValueError("ratio must be W:H like 9:16")
    rw, rh = float(parts[0]), float(parts[1])
    target_ar = rw / rh
    src_ar = src_w / src_h
    if src_ar > target_ar:
        # source is wider: crop width, keep full height
        crop_h = src_h
        crop_w = int(round(src_h * target_ar))
    else:
        crop_w = src_w
        crop_h = int(round(src_w / target_ar))
    # Force even dimensions for yuv420p encoders
    crop_w -= crop_w % 2
    crop_h -= crop_h % 2
    x_off = (src_w - crop_w) // 2
    y_off = (src_h - crop_h) // 2
    return {
        "crop_w": crop_w,
        "crop_h": crop_h,
        "ffmpeg_crop_filter": f"crop={crop_w}:{crop_h}:{x_off}:{y_off}",
    }


def calc_print_size(px_w: int, px_h: int, dpi: float = 300.0) -> dict:
    if min(px_w, px_h, dpi) <= 0:
        raise ValueError("Dimensions and DPI must be positive.")
    w_in = px_w / dpi
    h_in = px_h / dpi
    return {
        "dpi": dpi,
        "max_print_in": f"{round(w_in, 2)} x {round(h_in, 2)}",
        "max_print_cm": f"{round(w_in * 2.54, 2)} x {round(h_in * 2.54, 2)}",
        "megapixels": round((px_w * px_h) / 1e6, 2),
    }


def calc_timecode(frames: int, fps: float) -> dict:
    if frames < 0 or fps <= 0:
        raise ValueError("Invalid frames or fps.")
    fps_int = int(round(fps))
    f = frames % fps_int
    total_sec = frames // fps_int
    s = total_sec % 60
    m = (total_sec // 60) % 60
    h = total_sec // 3600
    return {
        "frames": frames,
        "fps": fps,
        "timecode": f"{h:02d}:{m:02d}:{s:02d}:{f:02d}",
        "seconds": round(frames / fps, 3),
    }


def main():
    p = argparse.ArgumentParser(description="Video & Photo Production Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    sz = sub.add_parser("size")
    sz.add_argument("--v-kbps", type=float, required=True)
    sz.add_argument("--a-kbps", type=float, default=192.0)
    sz.add_argument("--duration-s", type=float, required=True)

    sc = sub.add_parser("scale")
    sc.add_argument("--src-w", type=int, required=True)
    sc.add_argument("--src-h", type=int, required=True)
    sc.add_argument("--target-ratio", required=True)

    pr = sub.add_parser("printdpi")
    pr.add_argument("--px-w", type=int, required=True)
    pr.add_argument("--px-h", type=int, required=True)
    pr.add_argument("--dpi", type=float, default=300.0)

    tc = sub.add_parser("timecode")
    tc.add_argument("--frames", type=int, required=True)
    tc.add_argument("--fps", type=float, required=True)

    args = p.parse_args()
    if args.cmd == "size":
        res = calc_file_size(args.v_kbps, args.a_kbps, args.duration_s)
    elif args.cmd == "scale":
        res = calc_aspect_crop(args.src_w, args.src_h, args.target_ratio)
    elif args.cmd == "printdpi":
        res = calc_print_size(args.px_w, args.px_h, args.dpi)
    elif args.cmd == "timecode":
        res = calc_timecode(args.frames, args.fps)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
