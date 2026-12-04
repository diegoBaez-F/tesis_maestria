#!/usr/bin/env python3
"""Genera la cronología del ejemplo de acceso, validez y emisión de C2."""
import argparse
from pathlib import Path
import os
from tempfile import TemporaryDirectory

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_relojes_pronostico.pdf"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="tesis-mpl-") as cache:
        os.environ["MPLCONFIGDIR"] = cache
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt

        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                             "mathtext.fontset": "dejavusans", "pdf.fonttype": 42})
        # Tiempos en minutos a partir de las 07:00.
        valid_record, received_record = 0, 80
        valid_product, received_product = 180, 50
        cutoff, issue, start, end = 60, 65, 120, 180
        assert received_product < cutoff < issue < received_record
        assert (start-cutoff, end-cutoff, start-issue, end-issue) == (60, 120, 55, 115)
        assert valid_record < cutoff < valid_product

        blue, dark = "#205874", "#282828"
        fig, ax = plt.subplots(figsize=(8, 2.46))
        fig.subplots_adjust(left=.19, right=.97, bottom=.23, top=.79)
        ax.axvspan(start, end, color="#e7edf0", zorder=0)
        ax.hlines([0, 1], -5, 184, colors="#bebebe", lw=.85, zorder=1)
        ax.axvline(cutoff, color=dark, lw=1.1, linestyle="--")
        ax.axvline(issue, color="#626262", lw=1, linestyle=":")
        ax.scatter([valid_record, received_record], [1, 0], marker="o", color=dark, s=29, zorder=4)
        ax.scatter([valid_product, received_product], [1, 0], marker="D", color=blue, s=30, zorder=4)
        ax.text(cutoff-2, 1.59, "Corte 08:00", ha="right", va="center")
        ax.text(issue+2, 1.59, "Emisión 08:05", ha="left", va="center")
        ax.text((start+end)/2, 1.28, "Intervalo objetivo", ha="center", color=blue)
        ax.annotate("07:50", (received_product, 0), xytext=(-8, -10), textcoords="offset points",
                    ha="right", va="top", color=blue)
        ax.annotate("08:20", (received_record, 0), xytext=(8, -10), textcoords="offset points",
                    ha="left", va="top", color=dark)
        ax.set(xlim=(-6, 188), ylim=(-.45, 1.62), yticks=[0, 1],
               yticklabels=["Acceso efectivo", "Validez"], xticks=[0, 30, 60, 90, 120, 150, 180],
               xticklabels=["07:00", "07:30", "08:00", "08:30", "09:00", "09:30", "10:00"],
               xlabel="Hora del ejemplo")
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.tick_params(axis="y", length=0)
        handles = [plt.Line2D([], [], marker="o", color=dark, linestyle="None"),
                   plt.Line2D([], [], marker="D", color=blue, linestyle="None")]
        fig.legend(handles, ["Registro", "Producto numérico"], loc="upper center",
                   ncol=2, frameon=False, bbox_to_anchor=(.56, .99))
        fig.savefig(args.output, metadata={"Title": "Relojes y disponibilidad",
                                           "CreationDate": None, "ModDate": None,
                                           "Creator": Path(__file__).name})
        plt.close(fig)


if __name__ == "__main__":
    main()
