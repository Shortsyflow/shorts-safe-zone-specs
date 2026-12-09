# Contributing to Shortsy Safe-Zone Specs (`shorts-safe-zone-specs`)

Thank you for helping keep vertical video safe-zone margins accurate across mobile devices and editing tools.

## Scope

This repository maintains MIT-licensed `1080×1920` (9:16) transparent PNG/SVG overlays and machine-readable JSON bounds (`safe-zones.json`) for **YouTube Shorts**, **Instagram Reels**, **TikTok**, and **Cross-Platform Universal** (`organic` and `+4.5%` / `+86 px` sponsored `ad` presets).

## Guidelines for Coordinate or Overlay Changes

1. **Do not claim single-device screenshots as universal pixel locks.** Platform UI chrome shifts across `16:9`, `19.5:9` (iPhone), and `20:9` (Android) aspect ratios, OS display/font scaling, expanded captions, and platform A/B UI tests. Document observed device model, OS, app version, and viewport ratio in your PR description.
2. **Keep JSON, SVGs, PNGs, and Docs in 1:1 parity.**
   - Update `safe-zones.json` (`exclusions_px`, `exclusions_pct`, `safe_box_px`, `safe_box_pct`, and `presets.organic` / `presets.ad`).
   - Re-generate affected SVG and `1080×1920` 8-bit RGBA PNG overlays so transparent safe interiors (`alpha == 0`) and exclusion shading match `safe-zones.json`.
   - Keep `cross-platform-universal` equal to the exact rectangular intersection of `youtube-shorts`, `instagram-reels`, and `tiktok` for both `organic` and `ad` variants.
   - Update `METHODOLOGY.md` and `CHANGELOG.md` as needed.
3. **Run the Automated Validator before opening a PR:**

```bash
python scripts/validate_safe_zones.py
```

Expected output:

```text
PASS: Shortsy Safe-Zone Spec v1.2.0 verified (4 platforms x 2 presets = 8 SVG/PNG pairs).
```

## License

By contributing, you agree that your contributions will be licensed under the repository's [MIT License](./LICENSE).
