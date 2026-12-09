#!/usr/bin/env python3
"""Validate mathematical and visual consistency of Shortsy Safe-Zone Pack v1.2.0."""
from __future__ import annotations
import json, struct, sys, xml.etree.ElementTree as ET, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W, H = 1080, 1920

def _decode_png_rgba(path: Path) -> tuple[int, int, bytes]:
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path.name}: invalid PNG signature")
    pos = 8
    width = height = bit_depth = color_type = 0
    idat_chunks = []
    while pos < len(raw):
        length = struct.unpack(">I", raw[pos : pos + 4])[0]
        ctype = raw[pos + 4 : pos + 8]
        cdata = raw[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, *_ = struct.unpack(">IIBBBBB", cdata)
        elif ctype == b"IDAT":
            idat_chunks.append(cdata)
        elif ctype == b"IEND":
            break
    if (width, height) != (W, H) or bit_depth != 8 or color_type != 6:
        raise ValueError(f"{path.name}: expected {W}x{H} 8-bit RGBA (6)")
    decompressed = zlib.decompress(b"".join(idat_chunks))
    stride = width * 4
    out = bytearray(height * stride)
    idx = 0
    for y in range(height):
        flt = decompressed[idx]; idx += 1
        row_start = y * stride; prev_start = (y - 1) * stride
        for x in range(stride):
            val = decompressed[idx + x]
            a = out[row_start + x - 4] if x >= 4 else 0
            b = out[prev_start + x] if y > 0 else 0
            c = out[prev_start + x - 4] if (y > 0 and x >= 4) else 0
            if flt == 0: recon = val
            elif flt == 1: recon = (val + a) & 0xFF
            elif flt == 2: recon = (val + b) & 0xFF
            elif flt == 3: recon = (val + ((a + b) // 2)) & 0xFF
            elif flt == 4:
                p = a + b - c; pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                recon = (val + pr) & 0xFF
            else: raise ValueError(f"{path.name}: unsupported PNG filter {flt}")
            out[row_start + x] = recon
        idx += stride
    return width, height, bytes(out)

def _alpha_at(rgba: bytes, x: int, y: int) -> int:
    return rgba[(y * W + x) * 4 + 3]

def _check_box_geometry(name: str, obj: dict) -> None:
    ex, ep, sb, sp = obj["exclusions_px"], obj["exclusions_pct"], obj["safe_box_px"], obj["safe_box_pct"]
    assert sb["x"] == ex["left"] and sb["y"] == ex["top"]
    assert sb["x2"] == W - ex["right"] and sb["y2"] == H - ex["bottom"]
    assert sb["width"] == sb["x2"] - sb["x"] and sb["height"] == sb["y2"] - sb["y"]
    assert abs(ep["top"] - round(ex["top"] / H * 100, 2)) <= 0.01
    assert abs(ep["bottom"] - round(ex["bottom"] / H * 100, 2)) <= 0.01
    assert abs(sp["width"] - round(sb["width"] / W * 100, 2)) <= 0.01
    assert abs(sp["height"] - round(sb["height"] / H * 100, 2)) <= 0.01

def _check_svg_and_png(label: str, sb: dict, files: dict, version: str) -> None:
    svg_path, png_path = ROOT / files["svg"], ROOT / files["png"]
    assert svg_path.exists() and png_path.exists()
    root = ET.parse(svg_path).getroot()
    assert root.attrib.get("viewBox") == f"0 0 {W} {H}"
    assert f"v{version}" in svg_path.read_text(encoding="utf-8")
    rects = root.findall(".//{http://www.w3.org/2000/svg}rect")
    assert any(int(float(r.attrib.get("x", -1))) == sb["x"] and int(float(r.attrib.get("y", -1))) == sb["y"] and int(float(r.attrib.get("width", -1))) == sb["width"] and int(float(r.attrib.get("height", -1))) == sb["height"] for r in rects)
    _, _, rgba = _decode_png_rgba(png_path)
    assert _alpha_at(rgba, sb["x"] + sb["width"] // 2 + 120, sb["y"] + sb["height"] // 2 + 120) == 0
    assert _alpha_at(rgba, 540, 20) > 0 and _alpha_at(rgba, 540, 1900) > 0 and _alpha_at(rgba, 1060, 700) > 0

def main() -> int:
    spec = json.loads((ROOT / "safe-zones.json").read_text(encoding="utf-8"))
    version, platforms = spec["version"], spec["platforms"]
    for variant in ("organic", "ad"):
        indiv = [platforms[k]["presets"][variant]["safe_box_px"] for k in ("youtube-shorts", "instagram-reels", "tiktok")]
        univ_sb = platforms["cross-platform-universal"]["presets"][variant]["safe_box_px"]
        assert (univ_sb["x"], univ_sb["y"], univ_sb["x2"], univ_sb["y2"]) == (max(b["x"] for b in indiv), max(b["y"] for b in indiv), min(b["x2"] for b in indiv), min(b["y2"] for b in indiv))
    checked = 0
    for key, pdata in platforms.items():
        _check_box_geometry(f"{key}[root]", pdata)
        org, ad = pdata["presets"]["organic"], pdata["presets"]["ad"]
        _check_box_geometry(f"{key}[organic]", org); _check_box_geometry(f"{key}[ad]", ad)
        assert ad["exclusions_px"]["bottom"] == org["exclusions_px"]["bottom"] + 86
        _check_svg_and_png(f"{key}[organic]", org["safe_box_px"], org["files"], version)
        _check_svg_and_png(f"{key}[ad]", ad["safe_box_px"], ad["files"], version)
        checked += 2
    print(f"PASS: Shortsy Safe-Zone Spec v{version} verified ({len(platforms)} platforms x 2 presets = {checked} SVG/PNG pairs).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
