"""IEEE-journal plot style for matplotlib (Times-like serif, boxed axes, inward ticks).

Usage:
    import sys; sys.path.insert(0, "<skill>/assets")
    from ieee_style import apply_style, PALETTE, save, subcaptions
    apply_style()
    fig, ax = plt.subplots(figsize=(SINGLE_COL, 2.6))
    ...
    save(fig, "figures/fig_xxx")          # writes .pdf and .png, checks fonts
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

SINGLE_COL = 3.45   # inches, IEEE single column
DOUBLE_COL = 7.0    # inches, IEEE two-column figure*

PALETTE = {
    "blue": "#0033CC", "red": "#E3121B", "green": "#118C11",
    "magenta": "#C000C0", "orange": "#E08000", "black": "#000000", "grid": "#9A9A9A",
}
# Pair each series with a colour, a marker, and a hatch so it survives grayscale printing.
SERIES = [
    ("#0033CC", "o", "////"), ("#E3121B", "^", "\\\\\\\\"), ("#118C11", "s", "xxxx"),
    ("#C000C0", "v", "...."), ("#000000", "D", "----"),
]


def apply_style() -> None:
    mpl.rcParams.update({
        "font.family": "serif",
        # Liberation Serif is a TrueType metric clone of Times New Roman. Do NOT use Nimbus
        # Roman (OTF/CFF): it embeds with a font-type mismatch that PDF eXpress may reject.
        "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 8, "axes.labelsize": 8,
        "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7,
        "axes.linewidth": 0.8, "axes.edgecolor": "black",
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "xtick.major.size": 3.0, "ytick.major.size": 3.0,
        "xtick.major.width": 0.7, "ytick.major.width": 0.7,
        "axes.grid": True, "grid.color": PALETTE["grid"], "grid.linestyle": (0, (3, 3)),
        "grid.linewidth": 0.45, "grid.alpha": 0.8, "axes.axisbelow": True,
        "legend.frameon": True, "legend.fancybox": False,
        "legend.edgecolor": "black", "legend.framealpha": 1.0,
        "hatch.linewidth": 0.6, "lines.linewidth": 1.0,
        "savefig.dpi": 600, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })


def subcaptions(fig: plt.Figure, axes_labels: list[tuple[plt.Axes, str]], y: float) -> None:
    """Place (a), (b), ... centred under each axes at one common figure height y."""
    fig.canvas.draw()
    for ax, text in axes_labels:
        box = ax.get_position()
        fig.text((box.x0 + box.x1) / 2, y, text, ha="center", va="top")


def save(fig: plt.Figure, stem: str | Path) -> None:
    """Save PDF + PNG and warn if the PDF embeds fonts that trigger type-mismatch warnings."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    for suffix in ("pdf", "png"):
        fig.savefig(stem.with_suffix(f".{suffix}"), facecolor="white")
    plt.close(fig)
    try:
        out = subprocess.run(["pdftotext", str(stem.with_suffix(".pdf")), "/dev/null"],
                             capture_output=True, text=True).stderr
        if "Mismatch" in out:
            print(f"WARNING: font embedding problem in {stem}.pdf -> use a TrueType serif font")
    except FileNotFoundError:
        pass
