"""thermal-stencil-tiler: True-size 300 DPI tattoo thermal stencil & multi-page PDF tiler."""
from .engine import StencilPrintConfig, build_stencil_pack, export_100mm_calibration_pdf, adjust_line_weight_sedf

__all__ = ["StencilPrintConfig", "build_stencil_pack", "export_100mm_calibration_pdf", "adjust_line_weight_sedf"]
__version__ = "0.2.0"
