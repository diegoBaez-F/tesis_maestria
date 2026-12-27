#!/usr/bin/env python3
"""Genera las figuras de ventilación y exposición a partir del expediente H1."""

import argparse
from pathlib import Path

import matplotlib
import pandas as pd
import pyarrow.parquet as pq

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


OUT = Path(__file__).resolve().parents[1] / "figuras"
START = pd.Timestamp("2019-04-01T00:00Z")
END = pd.Timestamp("2020-05-01T00:00Z")
METEO = ["era5_blh_m", "dinac_wspd_ms", "era5_wspd_ms"]


def save_cycles(expediente):
    # Leer solo las columnas meteorológicas del producto horario de desarrollo.
    weather = pq.read_table(
        expediente / "cache/master_desarrollo_completo_hourly.parquet",
        columns=["datetime_utc", *METEO],
        filters=[("datetime_utc", ">=", START), ("datetime_utc", "<", END)],
    ).to_pandas().set_index("datetime_utc")
    expected = pd.date_range(START, END, freq="h", inclusive="left")
    if not weather.index.equals(expected) or weather.isna().any().any():
        raise ValueError("El producto meteorológico no cubre todas las horas de desarrollo")

    fig, (layer, wind) = plt.subplots(1, 2, figsize=(7.45, 3.12), sharex=True)
    months = weather.index.month
    for selection, label, color in (
        (months.isin(range(4, 10)), "Abril a septiembre", "#245881"),
        (~months.isin(range(4, 10)), "Octubre a marzo", "#9a4b23"),
    ):
        season = weather.loc[selection]
        by_hour = season.groupby(season.index.hour)
        median = by_hour.median()
        low = by_hour["era5_blh_m"].quantile(0.25)
        high = by_hour["era5_blh_m"].quantile(0.75)
        layer.fill_between(median.index, low, high, color=color, alpha=0.14, linewidth=0)
        layer.plot(median.index, median["era5_blh_m"], color=color, label=label)
        wind.plot(median.index, median["dinac_wspd_ms"], color=color)
        wind.plot(median.index, median["era5_wspd_ms"], color=color, linestyle="--")

    for ax in (layer, wind):
        ax.set(xlim=(0, 23), xticks=[0, 4, 8, 12, 16, 20, 23], xlabel="Hora UTC")
        ax.grid(axis="y", color="#dddddd", linewidth=0.6)
        ax.spines[["top", "right"]].set_visible(False)
    layer.set(ylabel="Altura de la capa límite (m)", ylim=(0, None))
    wind.set(ylabel="Rapidez del viento (m/s)", ylim=(0, None))
    fig.legend(*layer.get_legend_handles_labels(), loc="upper center", ncols=2, frameon=False)
    wind.plot([], [], color="#404040", label="DINAC")
    wind.plot([], [], color="#404040", linestyle="--", label="ERA5 a 10 m")
    wind.legend(loc="lower right", frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.89))
    fig.savefig(OUT / "fig_05_ciclos_ventilacion.pdf", bbox_inches="tight")
    plt.close(fig)


def save_regimes(expediente):
    regimes = pd.read_csv(
        expediente / "tablas/04_regimenes_fisicos_desarrollo.tsv", sep="\t"
    ).set_index("grupo_pm25").loc[["nucleo_urbano_9", "Cerrito"]]
    fig, ax = plt.subplots(figsize=(7.45, 1.95))
    left = [0.0] * len(regimes)
    for column, label, color, ink in (
        ("pct_pm90_solo_baja_ventilacion", "Solo ventilación baja", "#245881", "white"),
        ("pct_pm90_ambos_concurrentes", "Ambas condiciones", "#684773", "white"),
        ("pct_pm90_solo_fuego_ruta", "Solo exposición alta", "#9a4b23", "white"),
        ("pct_pm90_otro_sin_ambos", "Ninguna condición", "#d9d9d9", "#282828"),
    ):
        widths = regimes[column].tolist()
        bars = ax.barh(["Núcleo urbano", "Cerrito"], widths, left=left, height=0.53,
                       color=color, label=label)
        ax.bar_label(bars, labels=[f"{v:.2f}".replace(".", ",") for v in widths],
                     label_type="center", color=ink, fontsize=9)
        left = [start + width for start, width in zip(left, widths)]

    ax.invert_yaxis()
    ax.set(xlim=(0, 100), xlabel="Proporción de horas (%)")
    ax.xaxis.set_major_locator(MultipleLocator(20))
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.03), ncols=2, frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "fig_05_exposicion_ventilacion.pdf", bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expediente", type=Path, help="Directorio del expediente H1")
    args = parser.parse_args()
    plt.rcParams.update({"font.size": 9.5, "pdf.fonttype": 42})
    save_cycles(args.expediente)
    save_regimes(args.expediente)


if __name__ == "__main__":
    main()
