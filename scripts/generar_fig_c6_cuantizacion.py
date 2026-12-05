#!/usr/bin/env python3
"""Reconstrucción por centro más cercano, con empates al centro superior."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "mathtext.fontset": "dejavuserif", "pdf.fonttype": 42,
                     "font.size": 9})
centers = np.arange(-2, 3)
edges = (centers[:-1] + centers[1:]) / 2
z = np.unique(np.r_[np.linspace(-4, 4, 1601),
                     np.nextafter(edges, -np.inf), edges])
decoded = centers[np.searchsorted(edges, z, side="right")]
fig, axs = plt.subplots(1, 2, figsize=(6.2, 2.38), constrained_layout=True)

axs[0].plot(z, z, "--", color="0.43", lw=0.9, label="Identidad")
axs[0].step(z, decoded, where="post", color="#265982", lw=1.75,
            label="Valor reconstruido")
axs[0].set(ylabel="Reconstrucción", ylim=(-4, 4), title="(a) Valores representables")
axs[0].legend(loc="upper left", frameon=False, fontsize=8)
axs[1].plot(z, abs(z - decoded), color="#265982", lw=1.65)
axs[1].axhline(0.5, ls="--", color="0.43", lw=0.9, label=r"$\Delta/2$")
axs[1].set(ylabel="Error absoluto", ylim=(-0.02, 2.1), title="(b) Error de representación")
axs[1].legend(loc="upper center", frameon=False, fontsize=8)
for ax in axs:
    ax.axvspan(-2, 2, color="0.93", zorder=-1)
    ax.set(xlabel=r"Entrada normalizada $z$", xlim=(-4, 4), xticks=[-4, -2, 0, 2, 4])
    ax.spines[["right", "top"]].set_visible(False)
stamp = datetime(2026, 12, 5, tzinfo=timezone.utc)
path = Path(__file__).resolve().parents[1] / "figuras" / "fig_c6_cuantizacion.pdf"
fig.savefig(path, metadata={"Title": "Cuantización uniforme y saturación",
                           "CreationDate": stamp, "ModDate": stamp})
