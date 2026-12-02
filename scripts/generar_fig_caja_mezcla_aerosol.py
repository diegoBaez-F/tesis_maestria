#!/usr/bin/env python3
"""Genera la solución analítica de aerosol en una caja de altura creciente."""

import argparse
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_caja_mezcla_aerosol.pdf"
BLUE, BROWN, CHARCOAL, GRID = "#245881", "#9a4b23", "#282828", "#dedede"
H0, H1 = 200, 800          # m
C0 = 30                    # µg/m³
EXTERIOR = (10, 30, 50)    # µg/m³
GROWTH_RATE = 100           # m/h, caso auxiliar con emisiones
EMISSION = 2000             # µg/(m² h), caso auxiliar con emisiones
UG_PER_MG = 1000


def concentration(height, exterior):
    """Concentración para densidad constante, sin subsidencia ni otras fuentes."""
    return exterior + (C0 - exterior) * H0 / height


def check_solution(heights, exterior, c_final, i_final):
    final_mass = C0 * H0 + exterior * (H1 - H0)
    assert Fraction(final_mass, H1) == c_final
    assert Fraction(final_mass, UG_PER_MG) == i_final
    values = concentration(heights, exterior)
    np.testing.assert_allclose(values * heights, C0 * H0 + exterior * (heights - H0))
    np.testing.assert_allclose(values[[0, -1]], [C0, c_final])
    assert np.all(np.diff(heights * values) > 0)
    if exterior != C0:
        assert np.all(np.diff(values) * (exterior - C0) > 0)
    else:
        np.testing.assert_array_equal(values, C0)
    print(f"Exterior {exterior}: C final = {c_final} µg/m³, I final = {i_final} mg/m²")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    heights = np.linspace(H0, H1, 301)
    assert Fraction(C0 * H0, UG_PER_MG) == 6
    assert EXTERIOR[0] + Fraction(EMISSION, GROWTH_RATE) == EXTERIOR[1]
    # Durante el crecimiento, la masa emitida por m² es E(h-h0)/(dh/dt).
    emitted_mass = EMISSION * (heights - H0) / GROWTH_RATE
    np.testing.assert_allclose(concentration(heights, EXTERIOR[0]) + emitted_mass / heights,
                               concentration(heights, EXTERIOR[1]))
    print("Contenido inicial: 6 mg/m². Caso auxiliar de emisión: coincide con Ce = 30 µg/m³.")

    plt.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 9,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True,
    })
    fig, (left, right) = plt.subplots(1, 2, figsize=(6.25, 3.25))
    fig.subplots_adjust(left=.12, right=.965, bottom=.17, top=.75, wspace=.40)

    plot_cases = zip(EXTERIOR, (15, 30, 45), (12, 24, 36),
                     (BLUE, CHARCOAL, BROWN), ("-", "--", "-."))
    for exterior, c_final, i_final, color, style in plot_cases:
        check_solution(heights, exterior, c_final, i_final)
        values = concentration(heights, exterior)
        left.plot(heights, values, color=color, linestyle=style,
                  lw=1.5, label=f"{exterior}")
        right.plot(heights, heights * values / UG_PER_MG, color=color, linestyle=style, lw=1.5)
        for ax, value in ((left, c_final), (right, i_final)):
            ax.plot(H1, value, "o", ms=3, color=color)
            ax.annotate(str(value), (H1, value), xytext=(5, 0), textcoords="offset points",
                        va="center", color=color, fontsize=8.5)

    left.set_title("(a) Concentración", loc="left", fontsize=11, pad=8)
    right.set_title("(b) Contenido de columna", loc="left", fontsize=11, pad=8)
    left.set(ylim=(10, 49), yticks=[10, 20, 30, 40], ylabel=r"$C_m$ ($\mu$g m$^{-3}$)")
    right.set(ylim=(0, 40), yticks=[0, 10, 20, 30, 40], ylabel=r"$I_f$ (mg m$^{-2}$)")
    for ax in (left, right):
        ax.set(xlim=(182, 885), xticks=(200, 400, 600, 800), xlabel="Altura de mezcla (m)")
        ax.grid(color=GRID, lw=.55)
    left.plot(H0, C0, marker="o", ms=3, color=CHARCOAL)
    right.plot(H0, C0 * H0 / UG_PER_MG, marker="o", ms=3, color=CHARCOAL)
    right.annotate("6", (H0, C0 * H0 / UG_PER_MG), xytext=(6, -8),
                   textcoords="offset points", va="top", fontsize=8.5)

    fig.legend(*left.get_legend_handles_labels(),
               title=r"Concentración exterior $C_e$ ($\mu$g m$^{-3}$)",
               loc="upper center", bbox_to_anchor=(.52, .995), ncols=3, frameon=False,
               handlelength=2.3, columnspacing=1.9)
    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
