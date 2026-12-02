#!/usr/bin/env python3
"""Genera y comprueba la Figura 2.9 con NumPy y Matplotlib.

Los dos paneles son ejemplos idealizados en el plano tangente a 25 grados
sur. Los vectores se calculan en SI, con componentes este y norte.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Arc, FancyArrowPatch
import numpy as np


OMEGA = 7.292115e-5    # s^-1
LATITUDE = -25.0       # grados
F = 2 * OMEGA * np.sin(np.deg2rad(LATITUDE))
RD = 287.05            # J kg^-1 K^-1
G0 = 9.81              # m s^-2
RHO = 1.20             # kg m^-3
LAYER_DEPTH = 600.0    # m
TURN = np.deg2rad(25)  # giro horario respecto del viento geostrófico
P_LOWER, P_UPPER = 85000.0, 70000.0  # Pa
DISTANCE = 500_000.0   # m
TV_CONTRAST = 4.0      # K, incremento de temperatura virtual media hacia el norte
BLUE, BROWN, CHARCOAL = "#245881", "#9a4b23", "#282828"
GRID = "#dedede"
OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_balances_viento.pdf"


def rotate_left(vector):
    """Producto de la vertical unitaria con un vector horizontal."""
    east, north = vector
    return np.array([-north, east])


def stationary_balances():
    geostrophic = np.array([10.0, 0.0])
    # El gradiente se fija una sola vez y se aplica a los dos balances.
    pressure_gradient = -RHO * F * rotate_left(geostrophic)
    pressure = -pressure_gradient / RHO
    coriolis_geo = -F * rotate_left(geostrophic)

    # Proyección normal al viento y giro horario en el hemisferio sur.
    speed = np.linalg.norm(geostrophic) * np.cos(TURN)
    wind = speed * np.array([np.cos(TURN), -np.sin(TURN)])
    drag_rate = abs(F) * np.tan(TURN)
    drag_coefficient = LAYER_DEPTH * drag_rate / speed
    coriolis = -F * rotate_left(wind)
    drag = -(drag_coefficient / LAYER_DEPTH) * np.linalg.norm(wind) * wind

    residual_geo = np.linalg.norm(pressure + coriolis_geo)
    residual_drag = np.linalg.norm(pressure + coriolis + drag)
    np.testing.assert_allclose(pressure + coriolis_geo, 0, rtol=0, atol=1e-15)
    np.testing.assert_allclose(pressure + coriolis + drag, 0, rtol=0, atol=1e-15)
    assert F < 0 and pressure[1] < 0 and coriolis_geo[1] > 0 and wind[1] < 0
    assert np.dot(wind, pressure_gradient) < 0
    np.testing.assert_allclose(np.dot(coriolis, wind), 0, rtol=0, atol=1e-15)
    np.testing.assert_allclose(
        np.dot(wind, pressure_gradient),
        -RHO * (drag_coefficient / LAYER_DEPTH) * np.linalg.norm(wind)**3,
        rtol=1e-12, atol=0,
    )
    np.testing.assert_allclose(
        np.arctan2(wind[1], wind[0]) - np.arctan2(geostrophic[1], geostrophic[0]),
        -TURN, rtol=0, atol=1e-14,
    )
    # Recuperar la rapidez a partir del coeficiente, sin volver a usar el ángulo.
    pressure_squared = np.dot(pressure, pressure)
    drag_per_depth = drag_coefficient / LAYER_DEPTH
    discriminant = F**4 + 4 * drag_per_depth**2 * pressure_squared
    speed_squared = 2 * pressure_squared / (F**2 + np.sqrt(discriminant))
    np.testing.assert_allclose(np.linalg.norm(wind)**2, speed_squared, rtol=1e-12, atol=0)
    print(f"f = {F:.12e} s^-1, C_d = {drag_coefficient:.9f}")
    print(f"Gradiente de presión (E, N) = {pressure_gradient} Pa/m")
    print(f"Viento con arrastre (E, N) = {wind} m/s, rapidez = {speed:.8f} m/s")
    print(f"Residuos geostrófico y con arrastre: {residual_geo:.3e}, {residual_drag:.3e} m/s²")
    return geostrophic, wind, pressure, coriolis_geo, coriolis, drag


def thermal_wind():
    lower = np.array([0.0, -10.0])
    gradient = np.array([0.0, TV_CONTRAST / DISTANCE])
    log_ratio = np.log(P_LOWER / P_UPPER)
    difference = (RD / F) * log_ratio * rotate_left(gradient)
    upper = lower + difference

    # Comprobación independiente construyendo el geopotencial de los niveles
    # mediante la hipsometría y tomando diferencias espaciales centradas.
    lower_gradient = -F * rotate_left(lower)

    def geopotential(position):
        phi_lower = np.dot(lower_gradient, position)
        mean_tv = 288.0 + np.dot(gradient, position)
        return np.array([phi_lower, phi_lower + RD * mean_tv * log_ratio])

    offsets = DISTANCE / 2 * np.eye(2)
    geopotential_gradients = np.column_stack([
        (geopotential(offset) - geopotential(-offset)) / DISTANCE
        for offset in offsets
    ])
    lower_check, upper_check = [
        rotate_left(gradient_phi) / F for gradient_phi in geopotential_gradients
    ]
    np.testing.assert_allclose((lower, upper), (lower_check, upper_check), rtol=0, atol=1e-12)
    np.testing.assert_allclose(upper - lower, difference, rtol=0, atol=1e-12)
    thickness_north = np.diff(geopotential(offsets[1]))[0] / G0
    thickness_south = np.diff(geopotential(-offsets[1]))[0] / G0
    thickness_contrast = thickness_north - thickness_south
    assert P_LOWER > P_UPPER and thickness_contrast > 0 and difference[0] > 0
    np.testing.assert_allclose(difference[1], 0, rtol=0, atol=1e-14)
    np.testing.assert_allclose(thickness_contrast, RD * TV_CONTRAST * log_ratio / G0,
                               rtol=0, atol=1e-12)
    print(f"850 hPa (E, N) = {lower} m/s; 700 hPa (E, N) = {upper} m/s")
    print(f"Diferencia (E, N) = {difference} m/s")
    print(f"Incremento de espesor geopotencial en 500 km = {thickness_contrast:.8f} m")
    return lower, upper, difference


def arrow(ax, start, end, color, width=1.55, size=10):
    patch = FancyArrowPatch(
        start, end, color=color, linewidth=width, arrowstyle="-|>",
        mutation_scale=size, shrinkA=0, shrinkB=0, zorder=3,
    )
    ax.add_patch(patch)


def plot_stationary(fig, geostrophic, wind, pressure, coriolis_geo, coriolis, drag):
    fig.text(.045, .94, "(a) Geostrofía y arrastre", fontsize=11)
    fig.text(.045, .885, f"Altura fija a {abs(LATITUDE):g}° S", fontsize=9, color=CHARCOAL)
    winds = fig.add_axes([.045, .50, .435, .35])
    winds.set(xlim=(-1.3, 13.4), ylim=(-5.2, 3.0), aspect="equal")
    winds.set_axis_off()
    for level in (-3.45, -.7, 2.05):
        winds.hlines(level, -1.2, 13.25, color=GRID, lw=.75)
    winds.text(-1.1, 2.24, "Presión alta", fontsize=8.5)
    winds.text(-1.1, -3.70, "Presión baja", va="top", fontsize=8.5)
    arrow(winds, (0, 0), geostrophic, BLUE)
    arrow(winds, (0, 0), wind, CHARCOAL)
    winds.text(10.25, .10, r"$\mathbf{u}_g$", color=BLUE, va="center")
    winds.text(8.43, -4.01, r"$\mathbf{V}$", color=CHARCOAL, va="center")
    angle = np.rad2deg(TURN)
    winds.add_patch(Arc((0, 0), 6.6, 6.6, theta1=-angle, theta2=0, color=CHARCOAL, lw=.8))
    winds.text(3.65, -.77, f"{angle:g}°", fontsize=8.5, va="center")
    arrow(winds, (11.75, -3.26), (11.75, -2.0), CHARCOAL, width=.75, size=6)
    arrow(winds, (11.75, -3.26), (13.0, -3.26), CHARCOAL, width=.75, size=6)
    winds.text(11.75, -1.92, "N", ha="center", va="bottom", fontsize=8)
    winds.text(13.02, -3.33, "E", va="top", fontsize=8)

    # Ambos diagramas usan una escala común de aceleración por unidad de masa.
    scale = 1e4
    diagrams = (
        (.075, "Geostrofía", [(pressure, BROWN), (coriolis_geo, BLUE)]),
        (.262, "Con arrastre", [(pressure, BROWN), (coriolis, BLUE), (drag, CHARCOAL)]),
    )
    for left, title, terms in diagrams:
        ax = fig.add_axes([left, .143, .17, .255])
        ax.set(xlim=(-5.0, 5.0), ylim=(-7.1, 7.1), aspect="equal")
        ax.set_axis_off()
        ax.set_title(title, fontsize=9, pad=3)
        ax.axhline(0, color=GRID, lw=.6)
        ax.plot(0, 0, "o", color=CHARCOAL, ms=2, zorder=4)
        for term, color in terms:
            arrow(ax, (0, 0), term * scale, color)
    reference = fig.add_axes([.048, .449, .417, .034])
    reference.set(xlim=(0, 32), ylim=(0, 1))
    reference.set_axis_off()
    reference.text(0, .50, "Aceleraciones", va="center", fontsize=8.5)
    # Tras fijar la relación de aspecto, medir la barra en la misma escala.
    ax.apply_aspect()
    extent = ax.transData.transform([(0, 0), (5, 0)])
    length = (extent[1, 0] - extent[0, 0]) / reference.bbox.width * 32
    reference.hlines(.5, 15.8, 15.8 + length, color=CHARCOAL, lw=.85)
    reference.vlines([15.8, 15.8 + length], .28, .72, color=CHARCOAL, lw=.7)
    reference.text(16.6 + length, .5, r"$5\times10^{-4}\ \mathrm{m\,s^{-2}}$",
                   va="center", fontsize=8.5)
    handles = [
        Line2D([], [], lw=1.5, color=color, label=name)
        for color, name in ((BROWN, "Por presión"), (BLUE, "Coriolis"), (CHARCOAL, "Arrastre"))
    ]
    fig.legend(handles=handles, loc="center", bbox_to_anchor=(.254, .084), ncols=3,
               frameon=False, fontsize=8.5, handlelength=1.2, columnspacing=.9)


def plot_thermal(fig, lower, upper, difference):
    fig.text(.543, .94, "(b) Viento térmico", fontsize=11)
    layer = f"{P_LOWER/100:g}–{P_UPPER/100:g} hPa"
    fig.text(.543, .885, f"{layer} a {abs(LATITUDE):g}° S", fontsize=9, color=CHARCOAL)
    ax = fig.add_axes([.613, .237, .335, .590])
    ax.set(xlim=(-3.1, 10.5), ylim=(-12.7, 2.4), aspect="equal")
    ax.set(xticks=[0, 5, 10], yticks=[-10, -5, 0])
    ax.set_xlabel("Componente este (m/s)", fontsize=9)
    ax.set_ylabel("Componente norte (m/s)", fontsize=9, labelpad=3)
    ax.grid(color=GRID, lw=.55)
    ax.tick_params(labelsize=8.5, length=3, width=.75)
    arrow(ax, (0, 0), upper, CHARCOAL)
    arrow(ax, (0, 0), lower, BLUE)
    arrow(ax, lower, lower + difference, BROWN)
    ax.plot(0, 0, "o", color=CHARCOAL, ms=2.5, zorder=4)
    ax.text(.4, -5.4, r"$\mathbf{u}_g(850)$", va="center", color=BLUE, fontsize=9)
    ax.text(.4, -6.41, "prescrito", va="center", color=BLUE, fontsize=8)
    ax.text(5.36, -4.55, r"$\mathbf{u}_g(700)$", color=CHARCOAL, fontsize=9)
    ax.text(3.62, -11.2, r"$\Delta\mathbf{u}_g$", color=BROWN, ha="center",
            va="center", fontsize=9)
    fig.text(.755, .089, "El espesor aumenta hacia el norte",
             ha="center", fontsize=8.5)
    contrast = f"aumenta {TV_CONTRAST:g} K en {DISTANCE/1000:g} km"
    fig.text(.755, .049, r"$\overline{T_v}^{\,\ln p}$ " + contrast,
             ha="center", fontsize=8.5)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()
    stationary = stationary_balances()
    thermal = thermal_wind()
    matplotlib.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 10,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True,
    })
    fig = plt.figure(figsize=(6.25, 3.85))
    plot_stationary(fig, *stationary)
    plot_thermal(fig, *thermal)
    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
