#!/usr/bin/env python3
"""Ilustra las acciones óptimas bajo pérdidas y restricciones de C2."""
import argparse
from fractions import Fraction
import os
from pathlib import Path
from tempfile import TemporaryDirectory

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_perdidas_decisiones.pdf"


def pinball(y, a, tau):
    u = y - a
    return tau * max(u, 0) + (1 - tau) * max(-u, 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()

    v = Fraction(1, 4)
    assert [v+(m-min(2, max(0, m)))**2 for m in (1, 3)] == [v, Fraction(5, 4)]
    tau = Fraction(3, 5)
    r_atom = lambda a: (pinball(0, a, tau) + 3*pinball(2, a, tau))/4
    assert (r_atom(0), r_atom(2)) == (Fraction(9, 10), Fraction(1, 5))
    for a in (0, Fraction(1, 2), 1, 2):
        assert (pinball(0, a, Fraction(1, 2)) + pinball(2, a, Fraction(1, 2)))/2 == Fraction(1, 2)
    pstar = Fraction(1, 3)
    assert 1-pstar == 2*pstar == Fraction(2, 3)
    assert 1**2+(1-2)**2 == 2

    with TemporaryDirectory(prefix="tesis-mpl-") as cache:
        os.environ["MPLCONFIGDIR"] = cache
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt
        import numpy as np

        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                             "mathtext.fontset": "dejavusans", "pdf.fonttype": 42,
                             "axes.spines.top": False, "axes.spines.right": False})
        blue, dark, gray = "#205874", "#282828", "#777777"
        fig, ((quad, quant), (alert, joint)) = plt.subplots(2, 2, figsize=(8, 5.55))
        fig.subplots_adjust(left=.115, right=.975, top=.925, bottom=.105, hspace=.65, wspace=.43)
        for ax in (quad, quant, alert, joint):
            ax.grid(axis="y", color="#dedede", lw=.65)
            ax.set_axisbelow(True)
        actions = np.linspace(-.4, 3.5, 391)
        quad.axvspan(0, 2, color="#e7edf0", lw=0)
        quad.plot(actions, float(v)+(actions-1)**2, color=dark, lw=1.6, label=r"$m=1$")
        quad.plot(actions, float(v)+(actions-3)**2, color=blue, lw=1.6, linestyle="--",
                  label=r"$m=3$")
        quad.scatter([1, 2], [float(v), 1+float(v)], color=[dark, blue], s=24, zorder=4)
        quad.scatter([3], [float(v)], facecolors="white", edgecolors=blue, s=26, zorder=4)
        quad.text(.04, 2.95, r"$A=[0,2]$", fontsize=8)
        quad.set(xlim=(-.35, 3.45), ylim=(0, 3.35), xticks=(0, 1, 2, 3), yticks=(0, 1, 2, 3),
                 xlabel=r"Acción $a$ ($u_c$)", ylabel=r"Riesgo ($u_c^2$)")
        quad.set_title("(a) Recorte cuadrático", loc="left", fontweight="bold")
        quad.text(1.0, .52, r"$m=1$", ha="center", fontsize=8, color=dark)
        quad.text(3.0, .52, r"$m=3$", ha="center", fontsize=8, color=blue)

        def loss_curve(y, t):
            return t*np.maximum(y-actions, 0)+(1-t)*np.maximum(actions-y, 0)

        quant.plot(actions, .25*loss_curve(0, .6)+.75*loss_curve(2, .6),
                   color=blue, lw=1.7, label=r"$\tau=3/5$, masas $1/4,3/4$")
        quant.plot(actions, .5*loss_curve(0, .5)+.5*loss_curve(2, .5),
                   color=dark, lw=1.5, linestyle="--", label=r"$\tau=1/2$, masas iguales")
        quant.scatter([2], [.2], color=blue, s=24, zorder=4)
        quant.hlines(.5, 0, 2, color=gray, lw=3, zorder=1)
        quant.set(xlim=(-.4, 3.25), ylim=(0, 1.55), xticks=(0, 1, 2, 3),
                  yticks=(0, .5, 1, 1.5), yticklabels=("0", "0,5", "1", "1,5"),
                  xlabel=r"Acción $a$ ($u_c$)", ylabel=r"Riesgo ($u_c$)")
        quant.set_title("(b) Pérdida cuantílica", loc="left", fontweight="bold")
        quant.legend(loc="upper right", fontsize=7.9, frameon=False)

        p = np.linspace(0, 1, 241)
        alert.plot(p, 1-p, color=blue, lw=1.7, label="Alertar")
        alert.plot(p, 2*p, color=dark, lw=1.6, linestyle="--", label="Omitir")
        alert.axvline(float(pstar), color=gray, lw=.9, linestyle=":")
        alert.scatter([float(pstar)], [2*float(pstar)], color=dark, s=23, zorder=4)
        alert.set(xlim=(0, 1), ylim=(0, 2.22), xticks=(0, float(pstar), 1),
                  xticklabels=(r"$0$", r"$1/3$", r"$1$"), yticks=(0, 1, 2),
                  xlabel=r"Probabilidad de excedencia $p$", ylabel="Riesgo (unidades de costo)")
        alert.set_title("(c) Decisión de alerta", loc="left", fontweight="bold")
        alert.legend(loc="upper left", fontsize=8, frameon=False)

        t = np.linspace(0, 2, 201)
        joint.plot(t, t*t+(t-2)**2, color=blue, lw=1.7)
        joint.scatter([1], [2], color=blue, s=24, zorder=4)
        joint.annotate("mínimo 2", (1, 2), xytext=(1.24, 1.3),
                       arrowprops={"arrowstyle": "-", "color": gray}, fontsize=8)
        joint.set(xlim=(-.1, 2.1), ylim=(0, 4.75), xticks=(0, 1, 2), yticks=(0, 2, 4),
                  xlabel=r"Acción común $t$ ($u_c$)", ylabel=r"Riesgo ($u_c^2$)")
        joint.set_title("(d) Restricción conjunta", loc="left", fontweight="bold")
        fig.savefig(args.output, metadata={"Title": "Pérdidas y decisiones",
                                           "CreationDate": None, "ModDate": None,
                                           "Creator": Path(__file__).name})
        plt.close(fig)


if __name__ == "__main__":
    main()
