#!/usr/bin/env python3
"""Esquema vectorial de los tres ejes del diseño de investigación."""
from datetime import datetime, timezone
from pathlib import Path
import argparse

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_04_diseno_investigacion.pdf"
STAMP = datetime(2026, 12, 18, tzinfo=timezone.utc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["DejaVu Serif"],
        "mathtext.fontset": "dejavuserif",
        "pdf.fonttype": 42,
        "font.size": 9,
    })

    fig = plt.figure(figsize=(6.2, 3.55))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 6.2), ylim=(0, 3.55), aspect="equal")
    ax.axis("off")

    ink = "#263c4a"
    colors = ("#e6eef2", "#edf1e7", "#f2ece3")

    def box(x, y, width, height, fill):
        ax.add_patch(FancyBboxPatch(
            (x, y), width, height, boxstyle="round,pad=0.03,rounding_size=0.065",
            facecolor=fill, edgecolor=ink, linewidth=0.9, zorder=2,
        ))

    def arrow(x, top, bottom):
        ax.add_patch(FancyArrowPatch(
            (x, top), (x, bottom), arrowstyle="-|>", mutation_scale=10,
            linewidth=0.9, color=ink, zorder=1, shrinkA=0, shrinkB=0,
        ))

    def center(x, y, label, **kwargs):
        ax.text(x, y, label, ha="center", va="center", color=ink,
                zorder=3, **kwargs)

    box(0.15, 2.80, 5.90, 0.56, "#f5f6f7")
    center(3.10, 3.17, "Fuentes de información", fontweight="bold", fontsize=10)
    center(3.10, 2.96, "Observaciones superficiales · Meteorología · Incendios y satélites",
           fontsize=8.5)

    columns = [
        (0.15, "I. Caracterización\nobservacional y física",
         "Registros superficiales\ny WRF–CHIMERE",
         "Variabilidad y\nrepresentatividad\nProcesos atmosféricos"),
        (2.17, "II. Predicción horaria\ncon aprendizaje\nautomático",
         "Historia y predictores\nadmisibles al emitir",
         r"Pronóstico de PM$_{2,5}$"),
        (4.19, "III. Integración\nfísico-estadística",
         "WRF–CHIMERE\ny observaciones",
         "Estimación superficial\nPronóstico con insumos\nadmisibles"),
    ]
    for (x, title, inputs, outcome), fill in zip(columns, colors):
        middle = x + 0.93
        arrow(middle, 2.77, 2.46)
        box(x, 0.83, 1.86, 1.60, fill)
        center(middle, 2.15, title, fontsize=8.5, fontweight="bold", linespacing=1.15)
        ax.plot([x + 0.12, x + 1.74], [1.86, 1.86], color=ink,
                linewidth=0.5, alpha=0.75, zorder=3)
        center(middle, 1.63, inputs, fontsize=8.3, linespacing=1.18)
        center(middle, 1.16, outcome, fontsize=8.2, linespacing=1.15)
        arrow(middle, 0.80, 0.48)

    box(0.15, 0.08, 5.90, 0.37, "#f5f6f7")
    center(3.10, 0.265, "Evaluación según la tarea, el soporte y la procedencia temporal",
           fontweight="bold", fontsize=8.8)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, metadata={
        "Title": "Diseño de la investigación",
        "CreationDate": STAMP,
        "ModDate": STAMP,
    })
    plt.close(fig)


if __name__ == "__main__":
    main()
