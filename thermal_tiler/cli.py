#!/usr/bin/env python3
"""CLI for thermal-stencil-tiler."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from .engine import StencilPrintConfig, build_stencil_pack, export_100mm_calibration_pdf


def main() -> None:
    p = argparse.ArgumentParser(description="True-Size 300 DPI Tattoo Thermal Stencil & Multi-Page PDF Tiler")
    p.add_argument("--image", type=Path, help="Input photo or tattoo flash")
    p.add_argument("--out-dir", type=Path, default=Path("runs/stencil_out"), help="Output directory")
    p.add_argument("--width-cm", type=float, default=14.0, help="Exact physical print width in cm (e.g. 5 to 60)")
    p.add_argument("--weight-px", type=float, default=0.0, help="0.2 px SEDF line-weight adjustment (-2.0 to +4.0 px)")
    p.add_argument("--needle", default="5RL", choices=["1RL", "3RL", "5RL", "7RL", "9RL", "11RL", "14RL"])
    p.add_argument("--paper", default="A4", choices=["A4", "Letter"])
    p.add_argument("--no-mirror", action="store_true", help="Disable horizontal transfer mirror")
    p.add_argument("--calibration-only", type=Path, default=None, help="Export standalone 100.0 mm printer calibration PDF")
    args = p.parse_args()

    if args.calibration_only:
        out_pdf = export_100mm_calibration_pdf(args.calibration_only, paper=args.paper)
        print(json.dumps({"calibration_pdf": str(out_pdf), "paper": args.paper}, indent=2))
        return

    if not args.image:
        p.error("--image is required unless --calibration-only is specified.")

    cfg = StencilPrintConfig(
        width_cm=args.width_cm,
        weight_px=args.weight_px,
        needle=args.needle,
        mirror=not args.no_mirror,
        paper=args.paper,
    )
    rep = build_stencil_pack(args.image, args.out_dir, cfg)
    print(json.dumps(rep, indent=2))


if __name__ == "__main__":
    main()
