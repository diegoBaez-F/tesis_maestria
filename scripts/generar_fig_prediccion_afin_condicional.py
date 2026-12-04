#!/usr/bin/env python3
"""Figura del ejemplo poblacional de Brockwell y Davis (1987), §2.7."""
import argparse
from io import BytesIO
import os
from pathlib import Path
from tempfile import TemporaryDirectory

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_prediccion_afin_condicional.pdf"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    with TemporaryDirectory(prefix="tesis-mpl-") as cache:
        os.environ["MPLCONFIGDIR"] = cache
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt
        import numpy as np

        plt.rcParams.update({
            "font.family": "DejaVu Sans",
            "font.size": 9,
            "mathtext.fontset": "dejavusans",
            "pdf.fonttype": 42,
            "axes.spines.top": False,
            "axes.spines.right": False,
        })

        fig, (curves, errors) = plt.subplots(
            ncols=2, figsize=(8, 3.45), gridspec_kw={"width_ratios": [1.2, 1]}
        )
        fig.subplots_adjust(left=0.085, right=0.97, bottom=0.235, top=0.86, wspace=0.44)

        color = "#205874"
        x = np.linspace(-2.3, 2.3, 401)
        curves.plot(x, x**2, color=color, lw=2.1,
                    label=r"Media condicional $m(x)=x^2$")
        curves.axhline(1, color="#262626", linestyle="--", lw=1.6,
                       label=r"Predictor afín $\ell(x)=1$")
        curves.set(xlabel=r"Valor del regresor $x$", ylabel=r"Predicción",
                   ylim=(0, 5.55), xlim=(-2.35, 2.35), xticks=(-2, -1, 0, 1, 2))
        curves.set_title("(a) Funciones predictoras", loc="left", pad=10, fontweight="bold")
        curves.grid(axis="y", color="#dedede", linewidth=0.65)
        curves.set_axisbelow(True)
        curves.legend(loc="upper center", frameon=False, fontsize=8.1, handlelength=2.4)

        base_error, gap = 1, 2
        errors.bar([0, 1], [base_error, base_error], width=0.47,
                   color="#7aa6ba", edgecolor=color, linewidth=0.8)
        errors.bar(1, gap, bottom=base_error, width=0.47,
                   color="#eeeeee", edgecolor="#454545", linewidth=0.8, hatch="///")
        errors.text(0, base_error + 0.10, "1", ha="center", va="bottom")
        errors.text(1, base_error + gap + 0.10, "3", ha="center", va="bottom")
        errors.text(1, base_error + gap/2, "+2", ha="center", va="center",
                    bbox={"facecolor": "white", "edgecolor": "none", "pad": 2.1})
        errors.set(xlim=(-0.59, 1.59), ylim=(0, 3.55), ylabel="Error cuadrático medio",
                   yticks=(0, 1, 2, 3), xticks=(0, 1),
                   xticklabels=("Media\ncondicional", "Predicción\nafín"))
        errors.set_title("(b) Descomposición del error", loc="left", pad=10, fontweight="bold")
        errors.grid(axis="y", color="#dedede", linewidth=0.65)
        errors.set_axisbelow(True)

        def vector_bytes():
            output = BytesIO()
            fig.savefig(output, format="pdf", metadata={
                "CreationDate": None,
                "ModDate": None,
                "Creator": "generar_figura.py",
                "Title": "Predicción afín y media condicional",
            })
            return output.getvalue()

        payload = vector_bytes()
        if vector_bytes() != payload:
            raise RuntimeError("El PDF difiere entre exportaciones con parámetros idénticos.")
        args.output.write_bytes(payload)
        plt.close(fig)


if __name__ == "__main__":
    main()
