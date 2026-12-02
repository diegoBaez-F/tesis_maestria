#!/usr/bin/env python3
"""Genera la Figura 2.10 a partir de dos estados cinemáticos equiprobables."""

import argparse
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_flujo_turbulento.pdf"
THETA_MEAN = Fraction(300)  # K, uniforme en altura
W = (Fraction(1), Fraction(-1))  # m/s
THETA = (THETA_MEAN + Fraction(1, 2), THETA_MEAN - Fraction(1, 2))  # K
THETA_GRADIENT = Fraction(0)  # K/m
THERMAL_DIFFUSIVITY = Fraction(1)  # m²/s, valor ilustrativo
BLUE, BROWN, CHARCOAL, GRID = "#245881", "#9a4b23", "#282828", "#dedede"


def mean(values):
    return sum(values) / len(values)


def turbulent_fluxes():
    """Evalúa las medias, los productos y el cierre con aritmética exacta."""
    w_mean, theta_mean = mean(W), mean(THETA)
    w_prime = tuple(value - w_mean for value in W)
    theta_prime = tuple(value - theta_mean for value in THETA)
    products = tuple(w * theta for w, theta in zip(w_prime, theta_prime))
    covariance = mean(products)
    closure = -THERMAL_DIFFUSIVITY * THETA_GRADIENT

    assert w_mean == 0 and theta_mean == THETA_MEAN
    assert mean(w_prime) == mean(theta_prime) == 0
    assert w_prime[0] > 0 and theta_prime[0] > 0
    assert w_prime[1] < 0 and theta_prime[1] < 0
    assert all(product > 0 for product in products)
    assert covariance == mean(tuple(w * theta for w, theta in zip(W, THETA))) - w_mean * theta_mean
    assert covariance == Fraction(1, 2) and closure == 0
    print(f"Medias: w = {w_mean} m/s, θ = {theta_mean} K, ∂zθ = {THETA_GRADIENT} K/m")
    print(f"Productos por estado: {products} K m/s")
    print(f"Covarianza: {covariance} K m/s; cierre local: {closure} K m/s")
    return w_prime, theta_prime, covariance, closure


def decimal_label(value, _position=None):
    return f"{value:g}".replace("-", "−").replace(".", ",")


def plot_states(ax, w_prime, theta_prime):
    ax.set(xlim=(-.8, .8), ylim=(-1.45, 1.45), xticks=(-.5, 0, .5), yticks=(-1, 0, 1))
    ax.set_xlabel(r"$\theta'$ (K)")
    ax.set_ylabel(r"$w'$ (m/s)", labelpad=4)
    ax.axhline(0, color=GRID, lw=.85)
    ax.axvline(0, color=GRID, lw=.85)
    for w, theta, color, label, offset in zip(
        w_prime, theta_prime, (BROWN, BLUE), ("Ascenso", "Descenso"), ((-8, 0), (8, 0))
    ):
        ax.annotate(
            "", xy=(theta, w), xytext=(theta, 0),
            arrowprops={"arrowstyle": "-|>", "color": color, "lw": 1.35,
                        "shrinkA": 0, "shrinkB": 0},
        )
        ax.annotate(
            label, xy=(theta, w), xytext=offset, textcoords="offset points",
            ha="right" if offset[0] < 0 else "left", va="center", color=color,
        )
    ax.xaxis.set_major_formatter(FuncFormatter(decimal_label))
    ax.yaxis.set_major_formatter(FuncFormatter(decimal_label))


def plot_fluxes(ax, covariance, closure):
    ax.set(xlim=(-.04, .64), ylim=(-.58, 1.58), xticks=(0, .25, .5), yticks=(1, 0))
    ax.set_yticklabels((
        "Covarianza\n" + r"$\overline{w'\theta'}$",
        "Cierre local\n" + r"$-K_h\,\partial\bar\theta/\partial z$",
    ))
    ax.set_xlabel(r"Flujo cinemático vertical (K m/s)")
    ax.grid(axis="x", color=GRID, lw=.6)
    ax.tick_params(axis="y", length=0, pad=6)
    ax.axvline(0, color=CHARCOAL, lw=.65)
    ax.barh(1, covariance, height=.32, color=BROWN)
    ax.plot(closure, 0, marker="o", ms=5.2, mfc="white", mec=BLUE, mew=1.25)
    ax.annotate("+" + decimal_label(float(covariance)), (covariance, 1), (6, 0),
                textcoords="offset points", va="center", color=BROWN)
    ax.annotate(decimal_label(float(closure)), (closure, 0), (8, 0),
                textcoords="offset points", va="center", color=BLUE)
    ax.xaxis.set_major_formatter(FuncFormatter(decimal_label))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()
    w_prime, theta_prime, covariance, closure = turbulent_fluxes()

    plt.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 9,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True,
    })
    fig = plt.figure(figsize=(6.25, 2.85))
    fig.text(.055, .93, "(a) Fluctuaciones a una altura", fontsize=11)
    fig.text(.055, .84, r"Dos estados equiprobables, $\bar w=0$", color=CHARCOAL)
    fig.text(.53, .93, "(b) Flujo vertical", fontsize=11)
    fig.text(.53, .84, r"$\bar\theta=300\ \mathrm{K}$, $\partial_z\bar\theta=0$", color=CHARCOAL)

    states = fig.add_axes([.105, .195, .33, .57])
    fluxes = fig.add_axes([.655, .195, .30, .57])
    fluxes.spines["left"].set_visible(False)
    plot_states(states, w_prime, theta_prime)
    plot_fluxes(fluxes, covariance, closure)

    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
