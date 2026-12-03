#!/usr/bin/env python3
"""Genera la Figura 2.15 para dos estratos con flujos advectivos opuestos."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_solapamiento_vertical.pdf"
BLUE, BROWN, CHARCOAL, GRID = "#245881", "#9a4b23", "#282828", "#dedede"
Z = np.array([0, 500, 1000])                      # m
AIR_DENSITY = 1.15                               # kg m⁻³
WIND = np.array([-4, 12])                         # m s⁻¹, normal a la sección
CONCENTRATION = np.array([[36, 4], [30, 10], [4, 36], [20, 20]])  # µg m⁻³
TITLES = ("Predominio inferior", "Compensación exacta", "Predominio superior")
COLORS = (BLUE, CHARCOAL, BROWN)
MG_PER_MICROGRAM = 1e-3
KG_PER_MILLIGRAM = 1e-6


def signed(value):
    """Devuelve un rótulo con signo explícito para los valores distintos de cero."""
    if value == 0:
        return "0"
    return f"{value:+.0f}".replace("-", "−")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    thickness = np.diff(Z)
    air_mass = AIR_DENSITY * thickness
    air_weights = air_mass / air_mass.sum()
    wind_mean = air_weights @ WIND
    load = CONCENTRATION * thickness * MG_PER_MICROGRAM
    total_load = load.sum(axis=1)
    flux = load * WIND
    net = flux.sum(axis=1)
    gross = np.abs(flux).sum(axis=1)
    effective = net / total_load

    # El cuarto perfil es el control uniforme. La figura muestra los otros tres.
    np.testing.assert_allclose(wind_mean, 4)
    np.testing.assert_allclose(total_load, 20)
    np.testing.assert_allclose(flux, [[-72, 24], [-60, 60], [-8, 216], [-40, 120]])
    np.testing.assert_allclose(net, [-48, 0, 208, 80])
    np.testing.assert_allclose(gross, [96, 120, 224, 160])
    np.testing.assert_allclose(effective, [-2.4, 0, 10.4, 4])
    assert np.all((WIND.min() <= effective) & (effective <= WIND.max()))
    assert np.all(np.abs(net) < gross)

    # Comprobación independiente por la covarianza vertical de (2.106).
    q = load * KG_PER_MILLIGRAM / air_mass
    q_mean = q @ air_weights
    covariance = (q - q_mean[:, None]) @ (air_weights * (WIND - wind_mean))
    np.testing.assert_allclose(wind_mean + covariance / q_mean, effective, atol=1e-14)

    plt.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 9,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True, "axes.unicode_minus": True,
    })
    fig = plt.figure(figsize=(6.25, 4.65))
    profiles = fig.add_gridspec(1, 4, left=.115, right=.982, bottom=.607, top=.844,
                                wspace=.35)
    summary = fig.add_gridspec(1, 3, left=.115, right=.982, bottom=.132, top=.402,
                               wspace=.23)
    fig.text(.107, .957, "(a) Perfiles verticales", fontsize=10, ha="left")
    fig.text(.982, .957, r"$I_f=20\ \mathrm{mg\,m^{-2}}$ en los tres perfiles",
             fontsize=9, ha="right")
    fig.text(.107, .483, "(b) Flujo por unidad de anchura", fontsize=10, ha="left")
    fig.text(.548, .034, r"Flujo normal ($\mathrm{mg\,m^{-1}\,s^{-1}}$)",
             fontsize=9, ha="center")
    fig.text(.426, .524, r"Concentración de aerosol ($\mathrm{\mu g\,m^{-3}}$)",
             fontsize=9, ha="center")
    fig.text(.89, .524, r"Viento normal ($\mathrm{m\,s^{-1}}$)", fontsize=8.7, ha="center")

    concentration_axes = []
    for index, (title, color, profile) in enumerate(zip(TITLES, COLORS, CONCENTRATION)):
        shared = concentration_axes[0] if concentration_axes else None
        ax = fig.add_subplot(profiles[0, index], sharey=shared)
        concentration_axes.append(ax)
        ax.stairs(profile, Z, orientation="horizontal", baseline=None, color=color, lw=1.65)
        ax.set(xlim=(0, 40), xticks=(0, 10, 20, 30, 40))
        ax.set_title(title, fontsize=8.1, pad=8)
        ax.grid(color=GRID, lw=.55)
        ax.tick_params(axis="both", length=3, labelsize=8)
        if index == 0:
            ax.set_ylabel("Altura (m)")
        else:
            ax.tick_params(axis="y", labelleft=False, length=0)

    wind_ax = fig.add_subplot(profiles[0, 3], sharey=concentration_axes[0])
    wind_ax.stairs(WIND, Z, orientation="horizontal", baseline=None,
                   color=CHARCOAL, lw=1.65)
    wind_ax.axvline(wind_mean, color="#555555", lw=.95, ls=(0, (3, 2)))
    wind_ax.text(wind_mean, .68, "Media +4", transform=wind_ax.get_xaxis_transform(),
                 va="center", ha="center", fontsize=8.2,
                 bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.4})
    wind_ax.set(xlim=(-7, 15), xticks=(-4, 0, 4, 8, 12))
    wind_ax.set_title("Perfil común", fontsize=8.1, pad=8)
    wind_ax.grid(color=GRID, lw=.55)
    wind_ax.tick_params(axis="x", length=3, labelsize=8)
    wind_ax.tick_params(axis="y", labelleft=False, length=0)
    concentration_axes[0].set(ylim=(-35, 1035), yticks=(0, 250, 500, 750, 1000))

    for index, (title, color) in enumerate(zip(TITLES, COLORS)):
        ax = fig.add_subplot(summary[0, index])
        lower, upper = flux[index]
        ax.barh([3, 2], [lower, upper], color=color, height=.44)
        ax.plot(net[index], 1, marker="D", ms=5.0, color=CHARCOAL, zorder=4)
        ax.barh(0, gross[index], height=.44, facecolor="white", edgecolor=CHARCOAL,
                linewidth=.85, hatch="///", zorder=3)
        ax.axvline(0, color=CHARCOAL, lw=.72, zorder=2)
        for row, value in enumerate((gross[index], net[index], upper, lower)):
            label = f"{value:.0f}" if row == 0 else signed(value)
            offset = 6 if row == 1 else 4
            positive = value >= 0
            ax.annotate(label, (value, row), xytext=(offset if positive else -offset, 0),
                        textcoords="offset points", ha="left" if positive else "right",
                        va="center", fontsize=8)
        ax.set(xlim=(-170, 320), xticks=(-80, 0, 80, 160, 240), ylim=(-.53, 3.53),
               yticks=(0, 1, 2, 3), yticklabels=("Bruto", "Neto", "Superior", "Inferior"))
        ax.set_title(title, fontsize=8.1, pad=8)
        ax.grid(axis="x", color=GRID, lw=.55)
        ax.tick_params(axis="both", length=3, labelsize=8)
        ax.tick_params(axis="y", length=0, labelleft=index == 0)
        ax.spines["left"].set_visible(False)

    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    for i, title in enumerate((*TITLES, "Perfil uniforme (control)")):
        print(f"{title}: I_f={total_load[i]:g}, flujos={flux[i]}, "
              f"neto={net[i]:g}, bruto={gross[i]:g}, U_ef={effective[i]:g}.")
    print(args.output)


if __name__ == "__main__":
    main()
