![Shortsy Safe-Zone Specs v1.2.0](banner.png)

# Shortsy Safe-Zone Reference Pack (`v1.2.0`)

Transparent `1080Ã—1920` (9:16) PNG & SVG safe-zone overlays plus machine-readable JSON bounds for **YouTube Shorts**, **Instagram Reels**, **TikTok**, and a combined **Cross-Platform Universal** overlay (`852Ã—1060 px` organic / `852Ã—974 px` sponsored ad).

Drop any PNG onto the top video track in **Adobe Premiere Pro**, **Adobe After Effects**, **DaVinci Resolve**, **CapCut Desktop**, or **Final Cut Pro** to keep captions, opening hooks, lower thirds, and speaker faces clear of mobile app chromeâ€”or read `safe-zones.json` directly in **FFmpeg**, **Remotion**, or automated rendering pipelines.

> **Reference guide disclaimer:** Platform UI chrome varies by device aspect ratio (`16:9`, `19.5:9`, `20:9`), OS version (iOS/Android), system font scaling, expanded caption state, and active platform A/B UI tests. These overlays are practical reference guides rather than universal pixel guarantees.

## Quickstart

Clone the repository and validate all 8 SVG/PNG pairs plus `safe-zones.json` locally using Python 3.8+ (zero external dependencies):

```bash
git clone https://github.com/shortsyflow/shorts-safe-zone-specs.git
cd shorts-safe-zone-specs
python scripts/validate_safe_zones.py
```

Or read coordinates directly in FFmpeg (`drawbox`) or Node/Remotion (`safe-zones.json`):

```bash
ffmpeg -i input_9x16.mp4 -i cross-platform-universal-1080x1920-safe-zone.png -filter_complex "[0:v][1:v]overlay=0:0" -c:a copy preview_safe_zone.mp4
```

## Included Files (`Organic` + `Sponsored Ad` Presets)

Download the complete bundle via `shortsy-safe-zone-pack-v1.2.0.zip` on GitHub Releases (or from `https://shortsyflow.com/guides/youtube-shorts-safe-zones-2026` once synced), or pick individual `1080Ã—1920` overlays below.

### Organic Presets (`variant = "organic"`)

| Platform | Transparent PNG (`1080Ã—1920`) | Vector SVG (`1080Ã—1920`) | Safe Box (`x, y, w Ã— h`) |
| --- | --- | --- | --- |
| **Cross-Platform Universal** | [`cross-platform-universal-1080x1920-safe-zone.png`](./cross-platform-universal-1080x1920-safe-zone.png) | [`cross-platform-universal-1080x1920-safe-zone.svg`](./cross-platform-universal-1080x1920-safe-zone.svg) | `x=48, y=240, 852Ã—1060 px` (Shorts âˆ© Reels âˆ© TikTok) |
| **YouTube Shorts** | [`youtube-shorts-1080x1920-safe-zone.png`](./youtube-shorts-1080x1920-safe-zone.png) | [`youtube-shorts-1080x1920-safe-zone.svg`](./youtube-shorts-1080x1920-safe-zone.svg) | `x=48, y=240, 852Ã—1060 px` |
| **Instagram Reels** | [`instagram-reels-1080x1920-safe-zone.png`](./instagram-reels-1080x1920-safe-zone.png) | [`instagram-reels-1080x1920-safe-zone.svg`](./instagram-reels-1080x1920-safe-zone.svg) | `x=48, y=210, 882Ã—1150 px` |
| **TikTok** | [`tiktok-1080x1920-safe-zone.png`](./tiktok-1080x1920-safe-zone.png) | [`tiktok-1080x1920-safe-zone.svg`](./tiktok-1080x1920-safe-zone.svg) | `x=48, y=220, 872Ã—1120 px` |

### Sponsored / Paid Ad Presets (`variant = "ad"`, `+4.5%` / `+86 px` Bottom CTA Margin)

Paid vertical ads render a persistent **Sponsored CTA button bar** directly above the organic channel handle and caption block (`bottomPct = min(44.0, organicBottomPct + 4.5)` â†’ `+86 px` on `1920 px`):

| Platform (`Ad` Preset) | Transparent PNG (`1080Ã—1920`) | Vector SVG (`1080Ã—1920`) | Ad Safe Box (`x, y, w Ã— h`) |
| --- | --- | --- | --- |
| **Cross-Platform Universal (Ad)** | [`cross-platform-universal-ad-1080x1920-safe-zone.png`](./cross-platform-universal-ad-1080x1920-safe-zone.png) | [`cross-platform-universal-ad-1080x1920-safe-zone.svg`](./cross-platform-universal-ad-1080x1920-safe-zone.svg) | `x=48, y=240, 852Ã—974 px` (bottom `706 px`) |
| **YouTube Shorts (Ad)** | [`youtube-shorts-ad-1080x1920-safe-zone.png`](./youtube-shorts-ad-1080x1920-safe-zone.png) | [`youtube-shorts-ad-1080x1920-safe-zone.svg`](./youtube-shorts-ad-1080x1920-safe-zone.svg) | `x=48, y=240, 852Ã—974 px` (bottom `706 px`) |
| **Instagram Reels (Ad)** | [`instagram-reels-ad-1080x1920-safe-zone.png`](./instagram-reels-ad-1080x1920-safe-zone.png) | [`instagram-reels-ad-1080x1920-safe-zone.svg`](./instagram-reels-ad-1080x1920-safe-zone.svg) | `x=48, y=210, 882Ã—1064 px` (bottom `646 px`) |
| **TikTok (Ad)** | [`tiktok-ad-1080x1920-safe-zone.png`](./tiktok-ad-1080x1920-safe-zone.png) | [`tiktok-ad-1080x1920-safe-zone.svg`](./tiktok-ad-1080x1920-safe-zone.svg) | `x=48, y=220, 872Ã—1034 px` (bottom `666 px`) |

- **Machine-Readable Spec:** [`safe-zones.json`](./safe-zones.json) (`version: "1.2.0"`, backwards-compatible root organic keys + `presets.organic` & `presets.ad`)
- **Automated Consistency Validator:** [`scripts/validate_safe_zones.py`](./scripts/validate_safe_zones.py) (zero-dependency Python stdlib check across JSON, SVGs, and PNG alpha pixels)

---

## NLE & Compositor Import Instructions

Always create a **`1080Ã—1920` (9:16)** timeline or composition first, align your captions, titles, and speaker faces inside the dashed emerald safe box, and **hide, disable, or mark the overlay as a Guide Layer before final export**.

### Adobe Premiere Pro
1. Open **Sequence â†’ Sequence Settings** and verify Frame Size is `1080` horizontal Ã— `1920` vertical (`9:16`).
2. Import your chosen `.png` overlay (`Ctrl/Cmd + I`) and drag it onto the highest video track (e.g., `V4`), stretching it across the full sequence duration.
3. Optional: right-click the track header and choose **Lock Track** so you never nudge the guide while positioning Essential Graphics captions.
4. Before exporting (`Ctrl/Cmd + M`), click the **Toggle Track Output (eye icon)** on the overlay track to hide itâ€”or right-click the clip and uncheck **Enable**.

### Adobe After Effects
1. Create or open a `1080 Ã— 1920` (`9:16`, square pixels) composition (**Composition â†’ Composition Settings**, `Ctrl/Cmd + K`).
2. Import your chosen `.png` overlay (`Ctrl/Cmd + I`) and place it at **Layer 1** (top of the layer stack), confirming Transform Scale is `100%, 100%` and Position is `540, 960`.
3. Right-click the overlay layer and select **Guide Layer** (a blue grid icon appears next to the layer name), then click the **Lock** toggle.
4. Guide Layers are automatically omitted by both the **Render Queue** and **Adobe Media Encoder** unless explicitly overridden in Render Settings, preventing accidental burn-in.

### DaVinci Resolve
1. Open **File â†’ Project Settings â†’ Master Settings**, set Timeline Resolution to `1080 Ã— 1920` (or check **Use vertical resolution**).
2. Drag the `.png` overlay into the **Media Pool** and drop it onto your topmost video track (`V3`/`V4`) in the Edit page.
3. Verify in **Inspector â†’ Transform** that Zoom is `1.000` and Position is `0, 0`, then lock the track with the padlock icon.
4. Before rendering on the **Deliver** page, disable the overlay track header (or select the PNG clip and press `D`) so the guide is excluded from export.

### CapCut Desktop
1. Click **Ratio** beneath the preview player and select **`9:16`** (exports at `1080p` â†’ `1080Ã—1920`).
2. Click **Import**, select the `.png` overlay, and drag it onto the **topmost overlay track** above your video and text layers; extend its duration to match the timeline.
3. Check **Video â†’ Basic â†’ Scale** is `100%` and Position is `X: 0, Y: 0`, then click the **Lock** icon on the overlay track while aligning captions inside the green safe box.
4. Before clicking **Export**, click the **Hide Track (eye icon)** on the guide track (or delete the guide clip) so it does not burn into the finished MP4.

### Final Cut Pro
1. Create a **New Project** (`Cmd + N`), set Video Format to **Vertical** and Resolution to `1080 Ã— 1920`.
2. Import the `.png` overlay (`Cmd + I`) and connect it as a **Connected Clip** above your primary storyline and title layers (`Q`), extending it to the end of the project.
3. Confirm in the Video Inspector that **Spatial Conform** is set to **Fit** (or **None** at `100%` scale) so it aligns `1:1` with the `1080Ã—1920` frame.
4. Before **File â†’ Share**, select the overlay clip and press **`V`** to disable it so it is omitted from the exported file.

---

## Programmatic Pipelines (`safe-zones.json`)

```js
import spec from "./safe-zones.json";

const organicBox = spec.platforms["cross-platform-universal"].presets.organic.safe_box_px;
// { x: 48, y: 240, x2: 900, y2: 1300, width: 852, height: 1060 }

const adBox = spec.platforms["cross-platform-universal"].presets.ad.safe_box_px;
// { x: 48, y: 240, x2: 900, y2: 1214, width: 852, height: 974 }
```

### FFmpeg Preview QA (`overlay` & `drawbox` â€” Tested on FFmpeg 2025-03-31)

Use these commands strictly on QA preview files (`preview_*.mp4`)â€”never keep the guide overlay in final production renders:

```bash
# 1. Composite transparent PNG guide (organic) over a 1080x1920 vertical clip
ffmpeg -i input_9x16.mp4 -i cross-platform-universal-1080x1920-safe-zone.png \
  -filter_complex "[0:v][1:v]overlay=0:0" -c:a copy preview_safe_zone.mp4

# 2. Draw exact Universal Organic safe box (x=48, y=240, w=852, h=1060) directly
ffmpeg -i input_9x16.mp4 \
  -vf "drawbox=x=48:y=240:w=852:h=1060:color=0x10b981@0.85:t=4" \
  -c:a copy preview_drawbox_organic.mp4

# 3. Draw Universal Sponsored Ad safe box (852x974) + amber +86 px CTA danger zone
ffmpeg -i input_9x16.mp4 \
  -vf "drawbox=x=48:y=240:w=852:h=974:color=0x10b981@0.85:t=4,drawbox=x=0:y=1214:w=1080:h=86:color=0xf59e0b@0.35:t=fill" \
  -c:a copy preview_drawbox_ad.mp4
```

### Remotion React Overlay Component (`SafeZoneGuide.tsx`)

Drop `<SafeZoneGuide />` inside any `1080Ã—1920` `<Composition>` during Remotion Studio preview (gated on `getRemotionEnvironment().isStudio` so guides never burn into `remotion render` outputs):

```tsx
import React from "react";
import { AbsoluteFill, getRemotionEnvironment } from "remotion";
import spec from "./safe-zones.json";

type PlatformKey = keyof typeof spec.platforms;
type VariantKey = "organic" | "ad";

export const SafeZoneGuide: React.FC<{
  platform?: PlatformKey;
  variant?: VariantKey;
  studioOnly?: boolean;
}> = ({ platform = "cross-platform-universal", variant = "organic", studioOnly = true }) => {
  if (studioOnly && !getRemotionEnvironment().isStudio) return null;

  const preset = spec.platforms[platform].presets[variant];
  const { exclusions_px: ex, safe_box_px: box } = preset;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: ex.top, background: "rgba(239,68,68,0.34)" }} />
      <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: ex.bottom, background: "rgba(239,68,68,0.34)" }} />
      <div style={{ position: "absolute", top: box.y, height: box.height, left: 0, width: ex.left, background: "rgba(239,68,68,0.22)" }} />
      <div style={{ position: "absolute", top: box.y, height: box.height, right: 0, width: ex.right, background: "rgba(239,68,68,0.34)" }} />
      <div
        style={{
          position: "absolute",
          left: box.x,
          top: box.y,
          width: box.width,
          height: box.height,
          border: "4px dashed #10B981",
          boxSizing: "border-box",
        }}
      />
    </AbsoluteFill>
  );
};
```

---

## Automated Validation

Verify `safe-zones.json` invariants, SVG viewBox/rect alignment, and decoded RGBA PNG alpha boundaries using only Python's standard library:

```bash
python scripts/validate_safe_zones.py
```

---

## Publication & Release Checklist (`v1.2.0`)

Before marking `https://github.com/shortsyflow/shorts-safe-zone-specs` live or opening downstream awesome-list PRs:

1. **Validate locally:** Run `python scripts/validate_safe_zones.py` and confirm `PASS: Shortsy Safe-Zone Spec v1.2.0 verified (4 platforms x 2 presets = 8 SVG/PNG pairs)`.
2. **Sync Marketing V4 downloads:** Mirror all `v1.2.0` assets and rebuild `shortsy-safe-zone-pack-v1.2.0.zip` in `marketing/v4/public/downloads/safe-zones/`.
3. **Create public GitHub repo (owner action):** Initialize `https://github.com/shortsyflow/shorts-safe-zone-specs` (public, `MIT` license, default branch `main`, description: *"MIT-licensed 1080x1920 vertical video safe-zone PNG/SVG overlays and JSON bounds (organic + sponsored ad presets) for YouTube Shorts, Instagram Reels, TikTok, FFmpeg, and Remotion."*).
4. **Configure repo metadata:** Set website URL to `https://shortsyflow.com/guides/youtube-shorts-safe-zones-2026` and topics `youtube-shorts`, `instagram-reels`, `tiktok`, `safe-zone`, `vertical-video`, `ffmpeg`, `remotion`, `video-editing`.
5. **Tag & release `v1.2.0`:** Push `main`, tag `v1.2.0`, publish GitHub Release `v1.2.0` attaching `shortsy-safe-zone-pack-v1.2.0.zip`, and verify HTTP 200 raw asset links.
6. **Respect awesome-list cool-off gates:** Wait `>=7 days` after repository creation before opening `transitive-bullshit/awesome-ffmpeg` (`GH-14`), and verify minimum organic star/age bars before `GH-17` / `GH-18`.

---

## Device, OS & Platform UI Variance Limitations
- **Viewport aspect ratio:** Devices span `16:9` (`1.78`), `19.5:9` (`2.17`, modern iPhones), and `20:9` (`2.22`, modern Android flagships). Narrower/taller screens crop left/right edges when scaling to fill, while shorter screens push bottom captions higher onto the frame.
- **OS & accessibility settings:** iOS Dynamic Type, Android display/font scaling, punch-hole/Dynamic Island cutouts, and gesture navigation bars alter top and bottom clearance.
- **Dynamic UI chrome & A/B tests:** Expanded multi-line descriptions, shopping/product anchors, related-video pills, topic chips, and remix buttons can temporarily extend exclusion zones beyond default collapsed presets.

## Live Interactive Browser Preview
Drop a real video frame or clip into Shortsy's 100% browser-local (zero-upload, no-signup) safe-zone checker:
- Interactive checker: https://shortsyflow.com/tools/shorts-safe-zone-checker
- Full 2026 spec & direct downloads: https://shortsyflow.com/guides/youtube-shorts-safe-zones-2026

## Methodology, Contributing & Versioning
- See [`METHODOLOGY.md`](./METHODOLOGY.md) for measurement assumptions, `organic` vs `ad` math, and non-guarantee notices.
- See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for guidelines on submitting coordinate or overlay updates.
- See [`CHANGELOG.md`](./CHANGELOG.md) for release history (`v1.0.0` â†’ `v1.2.0`).
- Repository settings & GitHub topics metadata: [`repo-metadata.json`](./repo-metadata.json).

## License
MIT License â€” Copyright (c) 2026 Shortsy. Free for commercial, open-source, agency, and creator workflows. Attribution to [Shortsy](https://shortsyflow.com) is appreciated but not required.
