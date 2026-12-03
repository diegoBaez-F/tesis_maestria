#!/usr/bin/env python3
"""Genera la varianza de Taylor y dos medidas de difusividad adimensional."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import LogLocator, NullFormatter


OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_dispersion_taylor.pdf"
BLUE, BROWN, CHARCOAL, GRID = "#245881", "#9a4b23", "#282828", "#dedede"


def variance_integral(xi):
    """Evalúa xi − 1 + exp(−xi) con su serie local cerca de cero."""
    xi = np.asarray(xi, dtype=float)
    near_zero = xi < 1.0e-3
    result = np.empty_like(xi)
    small = xi[near_zero]
    result[near_zero] = small**2 * (1/2 - small*(1/6 - small*(1/24 - small/120)))
    result[~near_zero] = xi[~near_zero] + np.expm1(-xi[~near_zero])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    xi = np.geomspace(.01, 100, 601)
    variance = 2 * variance_integral(xi)
    slope = -np.expm1(-xi)
    accumulated = variance / (2 * xi)

    crossing, late = np.array([2.0, 10.0])
    ratio_at_crossing = 2 * variance_integral(crossing) / crossing**2
    log_slope = crossing * (-np.expm1(-crossing)) / variance_integral(crossing)
    np.testing.assert_allclose(crossing**2, 2 * crossing)
    np.testing.assert_allclose(ratio_at_crossing, .5676676416183064, rtol=1.e-12)
    np.testing.assert_allclose(log_slope, 1.52318831191153, rtol=1.e-12)
    slope_at_late = -np.expm1(-late)
    accumulated_at_late = variance_integral(late) / late
    np.testing.assert_allclose([slope_at_late, accumulated_at_late],
                               [.9999546000702375, .9000045399929762], rtol=1.e-12)
    assert np.all((accumulated > 0) & (accumulated < slope) & (slope <= 1))
    short, long = 1.e-8, 1.e8
    np.testing.assert_allclose([2*variance_integral(short)/short**2,
                                -np.expm1(-short)/short],
                               [1, 1], rtol=1.e-8)
    np.testing.assert_allclose([variance_integral(long)/long, -np.expm1(-long)],
                               [1, 1], rtol=2.e-8)

    plt.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 9,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True,
    })
    fig, (left, right) = plt.subplots(1, 2, figsize=(6.25, 3.25), sharex=True)
    fig.subplots_adjust(left=.145, right=.975, bottom=.19, top=.89, wspace=.39)
    left.plot(xi, variance, color=BLUE, lw=1.65, label="Solución exacta")
    left.plot(xi, xi**2, color=BROWN, lw=1.4, linestyle=(0, (4, 2)), label=r"Balística $\xi^2$")
    left.plot(xi, 2*xi, color=CHARCOAL, lw=1.35, linestyle="-.", label=r"Difusiva $2\xi$")
    left.plot(crossing, crossing**2, "o", ms=4, markerfacecolor="white", markeredgecolor=CHARCOAL)
    left.annotate(r"$\xi=2$", (crossing, crossing**2), xytext=(13, -17),
                  textcoords="offset points", va="center", fontsize=8.5,
                  arrowprops={"arrowstyle": "-", "color": CHARCOAL, "lw": .65})
    left.set_yscale("log")
    left.set(ylim=(5.e-5, 2.e4), ylabel=r"$\sigma_X^2/(\sigma_V^2 T_L^2)$")
    left.yaxis.set_major_locator(LogLocator(base=10, numticks=6))
    left.yaxis.set_minor_formatter(NullFormatter())
    left.set_title("(a) Varianza del desplazamiento", loc="left", fontsize=10, pad=8)
    left.legend(loc="upper left", frameon=False, fontsize=8, handlelength=2.3)

    right.plot(xi, slope, color=BLUE, lw=1.65, label=r"$K_L(t)/K_\infty$")
    right.plot(xi, accumulated, color=BROWN, lw=1.4, linestyle=(0, (4, 2)),
               label=r"$\sigma_X^2/(2tK_\infty)$")
    right.set(ylim=(0, 1.06), yticks=(0, .25, .50, .75, 1),
              yticklabels=("0", "0,25", "0,50", "0,75", "1"), ylabel="Difusividad normalizada")
    right.set_title("(b) Convergencia", loc="left", fontsize=10, pad=8)
    right.legend(loc="lower right", bbox_to_anchor=(.99, .055), frameon=False,
                 fontsize=8.5, handlelength=2.3)

    for ax in (left, right):
        ax.set_xscale("log")
        ax.set(xlim=(.01, 100), xticks=(.01, .1, 1, 10, 100), xlabel=r"$\xi=t/T_L$")
        ax.grid(color=GRID, lw=.55)

    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print(f"xi = 2: cociente = {ratio_at_crossing:.9f}, pendiente logarítmica = {log_slope:.9f}.")
    print(f"xi = 10: pendiente relativa = {slope_at_late:.10f}, acumulada = {accumulated_at_late:.10f}.")
    print(f"Déficit de pendiente respecto de K∞: {(1-slope_at_late)*100:.6f} %.")
    print(f"Diferencia de varianza respecto de la asíntota: {(1-accumulated_at_late)*100:.6f} %.")
    print(f"Diferencia de varianza respecto del valor exacto: {(1/accumulated_at_late-1)*100:.6f} %.")
    print(args.output)


if __name__ == "__main__":
    main()
