# thermal-stencil-tiler

[![License: MIT](https://img.shields.io/badge/License-MIT-8b5cf6.svg)](LICENSE)
[![Open Stencil Bench](https://img.shields.io/badge/Online_AI_Stencil_Bench-tattoostencil.ink-dc4a24)](https://tattoostencil.ink/)
[![Free 100mm Calibration PDF](https://img.shields.io/badge/100mm_Scale_Test-tattoostencil.ink%2Fprint--calibration-10b981)](https://tattoostencil.ink/print-calibration)

**True-Size 300 DPI 1-Bit Thermal Tattoo Stencil Generator, 31-Step `0.2 px` Euclidean Line-Weight Engine, 4-Color Topographic Shading Map & Multi-Page PDF Auto-Tiler.**

![4-Layer Thermal Stencil Pack](assets/banner.jpg)

Standard image editors export anti-aliased grey pixels that bloom into purple puddles on **Spirit 4-ply thermal transfer paper**, and OS print dialogs silently shrink stencils by 4–8% via *"Fit to Printable Area"*.

`thermal-stencil-tiler` packages the open-source print geometry & thermal physics pipeline from **[STENCIL/BENCH (tattoostencil.ink)](https://tattoostencil.ink/)**:

- **31 Calibrated `0.2 px` Steps (`−2.0` to `+4.0 px`)**: Continuous 2D Signed Euclidean Distance Field (`SEDF`) stroke thinning/thickening re-thresholded to pure 1-bit black—never a grey blur.
- **Thermal Hectograph De-Blobbing**: Simulates `~0.35 mm` thermal head heat bloom (Brother PocketJet PJ-863 `300 DPI` / Phomemo M08F `203 DPI`) and hollows congested puddles automatically.
- **4-Layer Studio Output**:
  1. `*_thermal_300dpi.png` — True 1-bit mirrored `300 DPI` PNG with embedded `100 mm` verification bar.
  2. `*_spirit_purple.png` — Realistic Spirit 4-ply purple carbon transfer sheet preview.
  3. `*_4color_shading.png` — CIELAB iso-luminance topographic map (`Cutline`, `Core Shadow`, `Midtone`, `Highlight`).
  4. `*_tiled_300dpi.pdf` + `*_vector.svg` — Multi-page A4/Letter `300 DPI` PDF with `10 mm` overlap margins, corner registration crosshairs, and a `100.0 mm` steel-ruler check bar on every page.

## Need Neural Photo-to-Stencil or Curved-Skin Unwrapping?

This CLI handles local print preparation, `0.2 px` line-weight calibration, and multi-page tiling. For **AI photo linework extraction** (portraits, pets, complex realism) and **unwrapping tattoos from curved skin photos**, use our live browser studio:

- **[Tattoo Stencil Maker (STENCIL/BENCH)](https://tattoostencil.ink/tattoo-stencil-maker)** — `$0` instant `0.2s` local trace & free `100 mm` test PDF; full-res `300 DPI` export packs start at **`$4.99` one-time for 20 stencils** (never expires; tweaking `0.2 px` line weight, size, or mirror uses `0` credits).
- **[AI Tattoo Extractor from Skin Photo](https://tattoostencil.ink/tattoo-extractor)** — Strip skin tone, body hair, glare, and 3D limb curvature into a flat `#FFFFFF` studio flash.
- **[Line-Weight & Needle Grouping Guide](https://tattoostencil.ink/line-weight-guide)** · **[Printer Scale Calibration Guide](https://tattoostencil.ink/print-calibration)**

## Quick Start

```bash
pip install -e .

# 1. Print a standalone 100.0 mm steel-ruler printer calibration sheet (A4 or Letter)
thermal-stencil-tiler --calibration-only assets/calibration_100mm_a4.pdf --paper A4

# 2. Generate a 26 cm auto-tiled 2x2 A4 thermal stencil pack (+0.4 px weight for 7RL)
thermal-stencil-tiler \
  --image examples/flash_sample.jpg \
  --width-cm 26.0 \
  --weight-px 0.4 \
  --needle 7RL \
  --paper A4 \
  --out-dir runs/sleeve_pack
```

## License

MIT License. Maintained by **[STENCIL/BENCH (tattoostencil.ink)](https://tattoostencil.ink/)**.
