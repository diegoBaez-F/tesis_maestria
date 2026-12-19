#!/usr/bin/env python3
"""Reconstrucción de marcas repetidas de Cerrito mediante anclas temporales."""
from datetime import datetime, timezone
from pathlib import Path
import argparse
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / "figuras/fig_04_reconstruccion_anclas.pdf"
DATA = ROOT / "datos_fig_04_anclas/casos.tsv"
STAMP = datetime(2026, 12, 19, tzinfo=timezone.utc)
INK = "#253b44"
LEFT = "#276b91"
RIGHT = "#b46a25"
CANDIDATE = "#777777"


def minutes(value, anchor):
    return (datetime.fromisoformat(value) - anchor).total_seconds() / 60


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    with DATA.open(encoding="utf-8") as source:
        cases = {r["grupo"]: r for r in csv.DictReader(source, delimiter="\t")}
    assert set(cases) == {"M030", "M005"}
    plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                         "font.size": 8.5, "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.5))
    fig.subplots_adjust(left=0.105, right=0.965, bottom=0.28, top=0.83, wspace=0.31)

    for ax, key, title in zip(axes, ("M030", "M005"),
                             ("(a) Reconstrucción compatible",
                              "(b) Reconstrucción indeterminada")):
        row = cases[key]
        a = datetime.fromisoformat(row["marca_previa"])
        b = datetime.fromisoformat(row["marca_posterior"])
        ia, ib = int(float(row["id_previo"])), int(float(row["id_posterior"]))
        first, last = int(float(row["id_inicial"])), int(float(row["id_final"]))
        n = ib - ia
        stop = minutes(row["marca_posterior"], a)
        repeated = minutes(row["utc"], a)
        x = list(range(first - ia, last - ia + 1))
        left = [5 * i for i in x]
        right = [stop + 5 * (i - n) for i in x]
        assert left[0] == minutes(row["inicio_izquierda"], a)
        assert left[-1] == minutes(row["fin_izquierda"], a)
        assert right[0] == minutes(row["inicio_derecha"], a)
        assert right[-1] == minutes(row["fin_derecha"], a)

        ax.axvspan(x[0] - 0.35, x[-1] + 0.35, color="#f1f3f4", zorder=0)
        ax.plot(x, [repeated] * len(x), color=CANDIDATE, lw=0.9,
                ls=":", marker="o" if key == "M030" else None,
                markersize=2.8, zorder=2)
        ax.plot([0] + x, [0] + left, color=LEFT, lw=1.7,
                marker="o" if key == "M030" else None, markersize=3, zorder=3)
        ax.plot(x + [n], right + [stop], color=RIGHT, lw=1.35,
                ls="--", marker="x" if key == "M030" else None,
                markersize=3.5, zorder=4)
        ax.scatter([0, n], [0, stop], marker="D", s=30,
                   facecolors=INK, edgecolors="white", linewidths=0.65, zorder=5)
        ax.set_title(title, loc="left", fontsize=9.0, fontweight="bold", pad=17)
        ax.text(0.0, 1.025, f"{a.day:02d}/{a.month:02d}/{a.year} · Cerrito",
                transform=ax.transAxes, fontsize=8, color=INK, va="bottom")
        ax.set_xlabel("Incremento del ID desde el ancla anterior", fontsize=7.6)
        ax.tick_params(labelsize=8, length=3)
        ax.grid(axis="y", color="#d9dfe1", lw=0.45)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for spine in ("left", "bottom"):
            ax.spines[spine].set_color("#849096")

        if key == "M030":
            assert left == right and row["compatible_dos_anclas_sin_colision"] == "True"
            ax.set(xlim=(-0.65, n + 0.65), ylim=(-4, 64), xticks=[0, 2, 4, 6, 8, 11],
                   yticks=[0, 15, 30, 45, 60])
            ax.annotate("22:50", (0, 0), xytext=(2, 26), textcoords="offset points",
                        ha="left", va="bottom", fontsize=7.6, color=INK)
            ax.annotate("23:45", (n, stop), xytext=(-4, 6), textcoords="offset points",
                        ha="right", va="bottom", fontsize=7.6, color=INK)
            ax.text(0.58, 0.25, "Coincidencia de\nlas propuestas",
                    transform=ax.transAxes, ha="center", va="center", fontsize=8,
                    color=INK, bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
            ax.text(0.5, -0.27, "0 colisiones · asignable",
                    transform=ax.transAxes, ha="center", fontsize=8.0, color=INK)
        else:
            assert left[0] - right[0] == 500
            assert row["colisiones_izquierda"] == row["colisiones_derecha"] == "100"
            ax.set(xlim=(-6, n+6), ylim=(-555, 640), xticks=[0, 25, 50, 75, 112],
                   yticks=[-500, -250, 0, 250, 500])
            ax.annotate("06:10", (0, 0), xytext=(4, 15), textcoords="offset points",
                        ha="left", fontsize=7.6, color=INK)
            ax.annotate("07:10", (n, stop), xytext=(-4, 6), textcoords="offset points",
                        ha="right", fontsize=7.6, color=INK)
            q = 52
            ax.annotate("", (q, left[q-1]), (q, right[q-1]),
                        arrowprops=dict(arrowstyle="<->", lw=0.9, color=INK))
            ax.text(q+4, (left[q-1]+right[q-1])/2, "500 min", ha="left",
                    va="center", fontsize=7.7, color=INK,
                    bbox=dict(facecolor="white", edgecolor="none", pad=1))
            ax.text(0.5, -0.27, "100 colisiones por propuesta · indeterminada",
                    transform=ax.transAxes, ha="center", fontsize=7.6, color=INK)

    axes[0].set_ylabel("Minutos desde el ancla anterior", fontsize=8.5)
    legend = [
        Line2D([], [], marker="D", color=INK, ls="", markersize=5, label="Anclas (UTC candidata)"),
        Line2D([], [], color=CANDIDATE, ls=":", lw=1.2, label="Marca candidata repetida"),
        Line2D([], [], color=LEFT, lw=1.7, label="Propuesta desde el ancla anterior"),
        Line2D([], [], color=RIGHT, ls="--", lw=1.35, label="Propuesta desde el ancla posterior"),
    ]
    fig.legend(handles=legend, loc="lower center", bbox_to_anchor=(0.52, 0.008),
               ncol=2, frameon=False, fontsize=8.0, handlelength=2.4,
               columnspacing=1.2, handletextpad=0.5)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, metadata={"Title": "Reconstrucción temporal por dos anclas",
                                       "CreationDate": STAMP, "ModDate": STAMP})
    plt.close(fig)


if __name__ == "__main__":
    main()
