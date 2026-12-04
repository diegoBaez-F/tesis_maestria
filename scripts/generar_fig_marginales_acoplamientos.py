#!/usr/bin/env python3
"""Compara tres acoplamientos con marginales Bernoulli iguales."""
import argparse
from fractions import Fraction
import os
from pathlib import Path
from tempfile import TemporaryDirectory

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_marginales_acoplamientos.pdf"


def tex_fraction(x):
    return str(x) if x.denominator == 1 else rf"\frac{{{x.numerator}}}{{{x.denominator}}}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="tesis-mpl-") as cache:
        os.environ["MPLCONFIGDIR"] = cache
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt
        from matplotlib.patches import Rectangle

        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                             "mathtext.fontset": "dejavusans", "pdf.fonttype": 42,
                             "axes.spines.top": False, "axes.spines.right": False})
        titles = ("(a) Igualdad", "(b) Independencia", "(c) Complementariedad")
        intersections = (Fraction(1, 2), Fraction(1, 4), Fraction(0))
        expected_tails = (Fraction(1, 2), Fraction(3, 4), Fraction(1))
        fig, axes = plt.subplots(2, 3, figsize=(8, 3.95),
                                 gridspec_kw={"height_ratios": [1.25, 1]})
        fig.subplots_adjust(left=.105, right=.985, bottom=.145, top=.90, hspace=.45, wspace=.40)
        for i, (title, q, tail) in enumerate(zip(titles, intersections, expected_tails)):
            off = Fraction(1, 2) - q
            cells = (q, off, off, q)
            masses = (q, 2*off, q)
            assert sum(cells) == 1 and q + off == Fraction(1, 2)
            assert sum(masses) == 1 and masses[1]/2 + masses[2] == Fraction(1, 2)
            assert 1-cells[0] == tail
            top, bottom = axes[:, i]
            top.set_title(title, fontweight="bold", pad=9, fontsize=8.8)
            top.set_axis_off()
            top.set(xlim=(-.31, 2), ylim=(-.66, 2.38))
            for j in range(2):
                top.text(j+.5, 2.14, str(j), ha="center", va="center")
                top.text(-.13, 1.5-j, str(j), ha="center", va="center")
            top.text(1.91, 2.14, r"$Y_2$", ha="right", va="center")
            top.text(-.27, 2.14, r"$Y_1$", ha="center", va="center")
            for k, mass in enumerate(cells):
                row, col = divmod(k, 2)
                top.add_patch(Rectangle((col, 1-row), 1, 1, facecolor=plt.cm.Blues(.13+.95*float(mass)),
                                        edgecolor="#666666", lw=.65))
                top.text(col+.5, 1.5-row, rf"$ {tex_fraction(mass)} $", ha="center", va="center")
            top.text(.86, -.37, rf"$\mathbb{{P}}(\max(Y_1,Y_2)>1/2)={tex_fraction(tail)}$",
                     ha="center", va="center")
            positions = (0, .5, 1)
            bottom.bar(positions, [float(m) for m in masses], width=.23,
                       color="#7aa6ba", edgecolor="#205874", lw=.8)
            for x, m in zip(positions, masses):
                bottom.text(x, float(m)+.05, rf"$ {tex_fraction(m)} $", ha="center", fontsize=8.5)
            bottom.set(xlim=(-.26, 1.26), ylim=(0, 1.26), yticks=(0, .5, 1), xticks=positions,
                       xticklabels=(r"$0$", r"$1/2$", r"$1$"), xlabel=r"Media $\overline{Y}$")
            if i == 0:
                bottom.set_yticklabels(("0", "0,5", "1"))
                bottom.set_ylabel("Masa de probabilidad")
            else:
                bottom.set_yticklabels([])
            bottom.grid(axis="y", color="#dedede", lw=.65)
            bottom.set_axisbelow(True)
        fig.savefig(args.output, metadata={"Title": "Marginales y acoplamientos",
                                           "CreationDate": None, "ModDate": None,
                                           "Creator": Path(__file__).name})
        plt.close(fig)


if __name__ == "__main__":
    main()
