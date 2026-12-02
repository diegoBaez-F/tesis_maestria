#!/usr/bin/env python3
"""Genera el esquema vectorial de un ciclo diurno idealizado sobre tierra."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator


OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_ciclo_capa_limite.pdf"
BLUE, BROWN, CHARCOAL, GRID = "#245881", "#9a4b23", "#282828", "#dedede"
RESIDUAL = "#f0efed"

# Las alturas se prescriben en metros sobre el suelo y el tiempo en horas
# desde el mediodía del primer día. No son salidas de un modelo dinámico.
SUNSET = 6
SUNRISE = 18
STABLE_EROSION = 19.25
RESIDUAL_EROSION = 21.5
RESIDUAL_TOP = 1450
CONVECTIVE_DAY = ((0, 2.5, SUNSET), (1100, RESIDUAL_TOP, RESIDUAL_TOP))
STABLE_NIGHT = ((SUNSET, 7.5, 13, SUNRISE, STABLE_EROSION), (60, 102, 215, 260, 260))
CONVECTIVE_MORNING = (
    (SUNRISE, STABLE_EROSION, 20.25, RESIDUAL_EROSION, 24),
    (0, 260, 715, RESIDUAL_TOP, 1630),
)
SURFACE_LAYER = ((0, 3, SUNSET, 9, SUNRISE, 21, 24), (76, 85, 45, 35, 45, 76, 85))
ENTRAINMENT_FRACTION = .10


def sample(profile, start=None, stop=None):
    hours, levels = profile
    times = np.linspace(hours[0] if start is None else start,
                        hours[-1] if stop is None else stop, 241)
    return times, PchipInterpolator(hours, levels)(times)


def plot_cycle(ax):
    day_t, day_top = sample(CONVECTIVE_DAY)
    night_t, stable_top = sample(STABLE_NIGHT)
    morning_t, morning_top = sample(CONVECTIVE_MORNING)
    morning_stable_t, morning_stable_top = sample(CONVECTIVE_MORNING, SUNRISE, STABLE_EROSION)
    stable_floor = PchipInterpolator(CONVECTIVE_MORNING[0], CONVECTIVE_MORNING[1])(
        np.clip(night_t, SUNRISE, STABLE_EROSION)
    )
    surface = PchipInterpolator(*SURFACE_LAYER)

    np.testing.assert_allclose(day_top[-1], RESIDUAL_TOP)
    np.testing.assert_allclose(morning_stable_top[-1], stable_top[-1])
    assert np.all(stable_floor <= stable_top) and np.all(stable_top < RESIDUAL_TOP)
    assert np.all(surface(night_t) <= stable_top)
    assert np.all(np.diff(day_top) >= -1e-12) and np.all(np.diff(morning_top) >= -1e-12)

    # El tope del aire residual se conserva mientras crece la nueva capa activa.
    # Entre el amanecer y la erosión de la capa estable, su base sigue la capa estable.
    residual_t = np.unique(np.concatenate((night_t, np.linspace(STABLE_EROSION, RESIDUAL_EROSION, 160))))
    residual_base = np.interp(residual_t, night_t, stable_top)
    after_erosion = residual_t >= STABLE_EROSION
    residual_base[after_erosion] = PchipInterpolator(*CONVECTIVE_MORNING)(
        residual_t[after_erosion]
    )
    assert np.all(residual_base <= RESIDUAL_TOP + 1e-10)
    ax.fill_between(residual_t, residual_base, RESIDUAL_TOP,
                    facecolor=RESIDUAL, edgecolor="#c7c3bf", linewidth=.55, hatch="/")
    ax.plot([SUNSET, RESIDUAL_EROSION], [RESIDUAL_TOP, RESIDUAL_TOP],
            color=CHARCOAL, linewidth=.7, linestyle=(0, (3, 3)))

    ax.fill_between(night_t, stable_floor, stable_top, color=BLUE, alpha=.26, linewidth=0)
    ax.plot(night_t, stable_top, color=BLUE, linewidth=1)
    for times, top in ((day_t, day_top), (morning_t, morning_top)):
        ax.fill_between(times, 0, top, color=BROWN, alpha=.17, linewidth=0)
        ax.fill_between(times, top, (1 + ENTRAINMENT_FRACTION) * top,
                        color=BROWN, alpha=.31, linewidth=0)
        ax.plot(times, top, color=BROWN, linewidth=1)
        ax.plot(times, (1 + ENTRAINMENT_FRACTION) * top,
                color=BROWN, linewidth=.65, linestyle=(0, (3, 2)))

    for times in (day_t, night_t, morning_t[morning_t >= STABLE_EROSION]):
        ax.fill_between(times, 0, surface(times), color=CHARCOAL, alpha=.40, linewidth=0)

    for hour, label in ((SUNSET, "Transición vespertina"), (SUNRISE, "Transición matutina")):
        ax.axvline(hour, ymax=.91, color="#77736e", linestyle=(0, (2, 3)), linewidth=.7)
        ax.text(hour, 1925, label, ha="center", va="center", fontsize=9)

    ax.text(12, 1710, "Atmósfera libre", ha="center")
    ax.text(3, 800, "Capa mezclada\nconvectiva", ha="center", color=BROWN)
    ax.text(12, 880, "Capa residual", ha="center")
    ax.text(13.4, 125, "Capa estable nocturna", ha="center", va="center", color=BLUE)
    ax.annotate("Zona de entrainment", xy=(3, 1520), xytext=(.40, 1720),
                color=BROWN, fontsize=8.7, arrowprops={"arrowstyle": "-", "color": BROWN, "lw": .7})
    ax.annotate("Capa superficial", xy=(1.6, 35), xytext=(.65, 255),
                color=CHARCOAL, fontsize=8.7, arrowprops={"arrowstyle": "-", "color": CHARCOAL, "lw": .7})

    ax.set(xlim=(0, 24), ylim=(0, 2000),
           xticks=np.arange(0, 25, 3), yticks=[0, 500, 1000, 1500, 2000])
    ax.set_xticklabels(["12", "15", "18", "21", "00", "03", "06", "09", "12"])
    ax.set_xlabel("Hora local ilustrativa")
    ax.set_ylabel("Altura sobre el suelo (m)")
    ax.grid(axis="y", color=GRID, linewidth=.55)
    print(f"Transiciones ilustrativas a las 18:00 y 06:00; tope residual: {RESIDUAL_TOP} m.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    plt.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 9,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True, "hatch.linewidth": .4,
    })
    fig, ax = plt.subplots(figsize=(6.25, 3.55))
    fig.subplots_adjust(left=.125, right=.964, bottom=.17, top=.885)
    fig.text(.125, .94, "Ciclo idealizado sobre tierra", fontsize=11)
    plot_cycle(ax)
    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
