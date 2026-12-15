from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from thermal_tiler import StencilPrintConfig, build_stencil_pack, export_100mm_calibration_pdf, adjust_line_weight_sedf

ROOT = Path(__file__).resolve().parent.parent


def test_31_step_monotonic_sedf_and_tiling(tmp_path: Path = ROOT / "runs/test_tmp"):
    # 1. Verify strictly monotonic ink pixel count across -2.0 to +4.0 px in 0.2 px steps (31 steps)
    canvas = np.zeros((240, 240), dtype=np.uint8)
    cv2.circle(canvas, (120, 120), 75, 255, 7)
    cv2.circle(canvas, (120, 120), 38, 255, 6)
    cv2.line(canvas, (30, 120), (210, 120), 255, 6)
    base_mask = canvas > 127

    counts = []
    steps = [round(-2.0 + 0.2 * i, 1) for i in range(31)]
    for w_px in steps:
        adj = adjust_line_weight_sedf(base_mask, w_px)
        counts.append(int(adj.sum()))
    for i in range(1, len(counts)):
        assert counts[i] > counts[i - 1], f"Non-monotonic at step {steps[i]}: {counts[i-1]} -> {counts[i]}"

    # 2. Verify 26 cm sleeve/back auto-tiles into 2x2 A4 PDF + pure 1-bit PNG
    rep = build_stencil_pack(
        ROOT / "examples/flash_sample.jpg",
        tmp_path,
        StencilPrintConfig(width_cm=26.0, weight_px=0.4, needle="7RL", paper="A4"),
    )
    assert rep["pdf_tiles"] == "2x2"
    png_im = Image.open(rep["files"]["thermal_300dpi_png"])
    assert png_im.mode == "1"
    assert Path(rep["files"]["tiled_pdf"]).stat().st_size > 5000
    assert Path(rep["files"]["vector_svg"]).stat().st_size > 500

    # 3. Verify 100mm calibration PDF
    cal_pdf = export_100mm_calibration_pdf(tmp_path / "cal_100mm.pdf", paper="A4")
    assert cal_pdf.exists() and cal_pdf.stat().st_size > 1200


if __name__ == "__main__":
    test_31_step_monotonic_sedf_and_tiling()
    print("REPO 2 TESTS PASSED.")
