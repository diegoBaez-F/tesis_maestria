#!/usr/bin/env python3
"""Genera las curvas cinemáticas para un viento horizontal que gira con el tiempo."""

import argparse
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_curvas_flujo.pdf"
BLUE, BROWN, CHARCOAL, GRID = "#245881", "#9a4b23", "#282828", "#dedede"
U = 5                           # m/s
A_Y = Fraction(1, 1800)          # m/s²
T_FINAL = 3600                   # s
METRES_PER_KILOMETRE = 1000
SECONDS_PER_MINUTE = 60


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    t = np.linspace(0, T_FINAL, 361)
    t_release = T_FINAL - t
    x = U * t / METRES_PER_KILOMETRE
    trajectory = float(A_Y) * t**2 / (2 * METRES_PER_KILOMETRE)
    emission_line = float(A_Y) * (T_FINAL**2 - t_release**2) / (2 * METRES_PER_KILOMETRE)
    streamline = float(A_Y) * T_FINAL * t / METRES_PER_KILOMETRE
    xmax = U * T_FINAL / METRES_PER_KILOMETRE
    ymax_trajectory = A_Y * T_FINAL**2 / (2 * METRES_PER_KILOMETRE)

    assert xmax == 18 and ymax_trajectory == Fraction(18, 5)
    assert 2 * ymax_trajectory == Fraction(36, 5) and A_Y * T_FINAL == 2
    np.testing.assert_allclose([trajectory[-1], emission_line[-1], streamline[-1]], [3.6, 3.6, 7.2])
    x_normalized = t / T_FINAL
    np.testing.assert_allclose(trajectory / float(ymax_trajectory), x_normalized**2)
    np.testing.assert_allclose(emission_line / float(ymax_trajectory), 2*x_normalized - x_normalized**2)
    np.testing.assert_allclose(streamline / float(ymax_trajectory), 2*x_normalized)

    plt.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 9,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True,
    })
    fig, ax = plt.subplots(figsize=(6.25, 3.35))
    fig.subplots_adjust(left=.10, right=.97, bottom=.15, top=.75)
    ax.plot(x, trajectory, color=BLUE, lw=1.6, label=r"Trayectoria desde $t=0$")
    ax.plot(x, emission_line, color=BROWN, lw=1.6, linestyle=(0, (4, 2)),
            label=r"Línea de emisión en $t_*$")
    ax.plot(x, streamline, color=CHARCOAL, lw=1.45, linestyle="-.",
            label=r"Línea de corriente en $t_*$")

    for minutes in (15, 30, 45):
        time = SECONDS_PER_MINUTE * minutes
        xpos = U * time / METRES_PER_KILOMETRE
        trail_y = float(A_Y) * time**2 / (2 * METRES_PER_KILOMETRE)
        emitted_y = float(A_Y) * (T_FINAL**2 - (T_FINAL-time)**2) / (2 * METRES_PER_KILOMETRE)
        ax.plot(xpos, trail_y, "o", ms=3.4, color=BLUE)
        ax.plot(xpos, emitted_y, "D", ms=3.7, markerfacecolor="white", markeredgecolor=BROWN)
        ax.annotate(f"{minutes} min", (xpos, trail_y), xytext=(0, -8),
                    textcoords="offset points", ha="center", va="top", fontsize=8, color=BLUE)
        ax.annotate(f"{minutes} min", (xpos, emitted_y), xytext=(3, -6),
                    textcoords="offset points", ha="left", va="top", fontsize=8, color=BROWN)

    ax.plot(0, 0, "o", ms=4, color=CHARCOAL)
    ax.annotate("Fuente", (0, 0), xytext=(5, 15), textcoords="offset points", ha="left",
                arrowprops={"arrowstyle": "-", "color": CHARCOAL, "lw": .65})
    ax.plot(18, 3.6, "o", ms=4, color=CHARCOAL)
    ax.annotate("Parcela más antigua", (18, 3.6), xytext=(13.4, 4.8),
                ha="left", va="center", fontsize=8.3,
                arrowprops={"arrowstyle": "-", "color": CHARCOAL, "lw": .65})
    ax.set(xlim=(-1.0, 19.0), ylim=(-1.0, 7.9), xticks=(0, 3, 6, 9, 12, 15, 18),
           yticks=(0, 2, 4, 6), xlabel=r"$x$ (km)", ylabel=r"$y$ (km)")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(color=GRID, lw=.55)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(.53, .99),
               ncols=3, handlelength=2.0, columnspacing=1.4, frameon=False, fontsize=8.5)
    fig.text(.53, .855,
             r"Círculos para el tiempo recorrido y rombos para la edad en $t_*=60$ min.",
             ha="center", fontsize=8.5)

    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print("Extremos a x = 18 km: trayectoria y emisión 3,6 km, corriente 7,2 km.")
    print("Viento final: (5, 2) m/s.")
    print(args.output)


if __name__ == "__main__":
    main()
