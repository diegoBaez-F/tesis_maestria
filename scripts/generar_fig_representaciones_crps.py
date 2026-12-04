#!/usr/bin/env python3
"""Genera los integrandos de CRPS para una ley discreta con tres átomos."""
import argparse
from fractions import Fraction as F
import os
from pathlib import Path
from tempfile import TemporaryDirectory

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_representaciones_crps.pdf"
SUPPORT = (0, 2, 4)
MASSES = (F(1, 4), F(1, 2), F(1, 4))
LEVELS = (0, F(1, 4), F(3, 4), 1)


def cdf(z):
    return sum(m for x, m in zip(SUPPORT, MASSES) if x <= z)


def pinball(u, tau):
    return tau * max(u, 0) + (1 - tau) * max(-u, 0)


def crps_controls(y):
    knots = sorted({*SUPPORT, y})
    intervals = list(zip(knots, knots[1:]))
    signed = [(cdf(left) - int(y <= left), right-left) for left, right in intervals]
    squared = sum(diff**2 * width for diff, width in signed)
    raw = sum(abs(diff) * width for diff, width in signed)
    obs_distance = sum(m*abs(x-y) for x, m in zip(SUPPORT, MASSES))
    pair_distance = sum(m*n*abs(x-z) for x, m in zip(SUPPORT, MASSES)
                        for z, n in zip(SUPPORT, MASSES))
    pinball_pieces = tuple(
        2*pinball(y-x, (lo+hi)/2)*(hi-lo)
        for x, lo, hi in zip(SUPPORT, LEVELS, LEVELS[1:])
    )
    assert squared == obs_distance-pair_distance/2 == sum(pinball_pieces)
    return squared, raw, pinball_pieces


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()

    assert crps_controls(2)[0] == F(1, 4)
    assert crps_controls(3) == (F(3, 4), F(3, 2), (F(3, 16), F(8, 16), F(1, 16)))
    assert (crps_controls(0)[0]+crps_controls(4)[0])/2 == F(5, 4)

    with TemporaryDirectory(prefix="tesis-mpl-") as cache:
        os.environ["MPLCONFIGDIR"] = cache
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt

        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                             "mathtext.fontset": "dejavusans", "pdf.fonttype": 42,
                             "axes.spines.top": False, "axes.spines.right": False})
        blue, dark, fill = "#205874", "#282828", "#dbe8ee"
        fig = plt.figure(figsize=(8, 5.65))
        gs = fig.add_gridspec(3, 2, left=.112, right=.97, bottom=.11, top=.85, hspace=.88,
                             wspace=.34, height_ratios=(1.22, 1.05, 1.22))
        handles = []
        for j, (y, label) in enumerate(((2, "(a) Observación 2"), (3, "(b) Observación 3"))):
            top = fig.add_subplot(gs[0, j])
            bottom = fig.add_subplot(gs[1, j], sharex=top)
            knots = sorted({-.45, *SUPPORT, y, 4.45})
            f_values = [cdf(z) for z in knots]
            observed = [int(y <= z) for z in knots]
            handles = [
                top.step(knots, f_values, where="post", color=blue, lw=1.7)[0],
                top.step(knots, observed, where="post", color=dark, lw=1.4, linestyle="--")[0],
            ]
            top.set_title(label, loc="left", fontweight="bold", pad=7)
            top.set(ylim=(-.04, 1.06), yticks=(0, .5, 1), yticklabels=("0", "0,5", "1"))
            top.tick_params(axis="x", labelbottom=False)
            z = 1 if y == 2 else 2.55
            # Doble flecha de la distancia vertical, separada de la altura al cuadrado.
            top.annotate("", (z, float(cdf(z))), (z, 0),
                         arrowprops={"arrowstyle": "<->", "color": "#666666", "lw": .8})
            square = [float((f-step)**2) for f, step in zip(f_values, observed)]
            bottom.step(knots, square, where="post", lw=1.4, color=blue)
            bottom.fill_between(knots, square, step="post", color=fill)
            bottom.set(xlim=(-.45, 4.45), ylim=(0, .69), xlabel=r"Umbral $z$ ($u_c$)",
                       xticks=(0, 1, 2, 3, 4), yticks=(0, .25, .5),
                       yticklabels=("0", "0,25", "0,50"))
            bottom.text(.98, .91, rf"Área $={crps_controls(y)[0]}$",
                        transform=bottom.transAxes, ha="right", va="top", fontsize=8.5)
            if j == 0:
                top.set_ylabel("CDF y escalón")
                bottom.set_ylabel(r"$(F-j_y)^2$")
        fig.legend(handles, [r"CDF pronosticada $F$", r"Escalón observado $j_y$"],
                   loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(.55, .98))
        ax = fig.add_subplot(gs[2, :])
        ax.set_title("(c) Integral por cuantiles para la observación 3",
                     fontweight="bold", loc="left", pad=7)
        for i, (x, lo, hi) in enumerate(zip(SUPPORT, LEVELS, LEVELS[1:])):
            points = [float(lo), float(hi)]
            losses = [float(2*pinball(3-x, tau)) for tau in points]
            ax.plot(points, losses, lw=1.7, color=blue)
            ax.fill_between(points, losses, color=fill)
            ax.text(sum(points)/2, -.23, (r"$3/16$", r"$8/16$", r"$1/16$")[i],
                    ha="center", va="center", fontsize=8.4)
        ax.set(xlim=(0, 1), ylim=(-.43, 1.78), xticks=(0, .25, .75, 1),
               xticklabels=(r"$0$", r"$1/4$", r"$3/4$", r"$1$"), yticks=(0, 1),
               xlabel=r"Nivel cuantílico $\tau$", ylabel=r"$2\rho_\tau$ ($u_c$)")
        ax.axhline(0, color="#888888", lw=.7)
        fig.savefig(args.output, metadata={"Title": "Representaciones del CRPS",
                                           "CreationDate": None, "ModDate": None,
                                           "Creator": Path(__file__).name})
        plt.close(fig)


if __name__ == "__main__":
    main()
