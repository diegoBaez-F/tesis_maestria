#!/usr/bin/env python3
"""Mapa de FIUNA en tres escalas, a partir de cartografía y metadatos archivados."""
import argparse
import csv
from datetime import datetime, timezone
import json
from math import cos, radians
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter, MultipleLocator

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "datos_fig_04_estaciones_fiuna"
OUTPUT = ROOT.parent / "figuras/fig_04_estaciones_fiuna.pdf"
STAMP = datetime(2026, 12, 19, tzinfo=timezone.utc)
NATIONAL = (-63.3, -53.9, -28.0, -18.8)
REGION = (-57.82, -57.40, -25.39, -24.88)
METRO = (-57.679, -57.482, -25.367, -25.224)
STYLES = {"Tráfico": ("#a13b36", "o"),
          "Fondo urbano": ("#246c86", "s"),
          "Fondo rural": ("#386d50", "^")}
INK = "#273940"
BORDER = "#656c71"
RIVER = "#5d95b4"
DEPT = "#869880"


def load_stations():
    with (DATA / "estaciones_fiuna.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    for row in rows:
        row["id"] = int(row["id"])
        row["latitud"] = float(row["latitud"])
        row["longitud"] = float(row["longitud"])
    assert [row["id"] for row in rows] == list(range(1, 12))
    return rows


def lines(geometry):
    if geometry["type"] == "LineString":
        return [geometry["coordinates"]]
    if geometry["type"] == "MultiLineString":
        return geometry["coordinates"]
    raise ValueError(geometry["type"])


def draw_base(ax, features, bounds, step, decimals, hydro=True):
    west, east, south, north = bounds
    ax.set(xlim=(west, east), ylim=(south, north), facecolor="#fcfcfa")
    ax.set_aspect(1 / cos(radians((south + north) / 2)))
    for f in features:
        if f["properties"]["tipo"] == "pais":
            ax.fill(*zip(*f["geometry"]["coordinates"][0]),
                    facecolor="#edf2e8", edgecolor="none", zorder=0)
            continue
        if f["properties"]["tipo"] == "departamento":
            ax.plot(*zip(*f["geometry"]["coordinates"][0]),
                    color=DEPT, lw=0.5, zorder=1, alpha=0.85)
            continue
        is_river = f["properties"]["tipo"] == "rio"
        if is_river and not hydro:
            continue
        for coords in lines(f["geometry"]):
            ax.plot(*zip(*coords), color=RIVER if is_river else BORDER,
                    lw=0.85 if is_river else 0.65,
                    ls="-" if is_river else "--", zorder=1 if is_river else 2)
    ax.xaxis.set_major_locator(MultipleLocator(step))
    ax.yaxis.set_major_locator(MultipleLocator(step))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{abs(x):.{decimals}f}° O"))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{abs(y):.{decimals}f}° S"))
    ax.tick_params(labelsize=7.4, length=2.5, pad=2)
    ax.grid(color="#d5d9d9", lw=0.38, zorder=0)
    for spine in ax.spines.values():
        spine.set_color("#777777")
        spine.set_linewidth(0.65)


def scale(ax, bounds, km, x_fraction=0.93, y_fraction=0.07):
    west, east, south, north = bounds
    lat = south + y_fraction * (north - south)
    lon = west + x_fraction * (east - west)
    span = km / (111.32 * cos(radians(lat)))
    ax.plot([lon-span, lon], [lat, lat], color=INK, lw=1.9,
            solid_capstyle="butt", zorder=6)
    ax.text(lon-span/2, lat + 0.015*(north-south), f"{km} km",
            ha="center", va="bottom", fontsize=7.5, zorder=6,
            bbox=dict(facecolor="#fcfcfa", edgecolor="none", pad=0.5))


def extent(ax, bounds, label, offset=(4, 4)):
    west, east, south, north = bounds
    ax.add_patch(Rectangle((west, south), east-west, north-south,
                           fill=False, ec=INK, lw=1.05, ls=":", zorder=4))
    ax.annotate(label, (east, north), xytext=offset, textcoords="offset points",
                ha="left", va="bottom", fontsize=8, color=INK,
                bbox=dict(facecolor="#fcfcfa", edgecolor="none", pad=0.5), zorder=7)


def points(ax, stations, size):
    for s in stations:
        color, marker = STYLES[s["clase"]]
        ax.scatter(s["longitud"], s["latitud"], s=size, c=color,
                   marker=marker, edgecolors="white", linewidths=0.55,
                   zorder=5)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    stations = load_stations()
    features = json.loads((DATA / "cartografia.geojson").read_text())["features"]
    plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                         "font.size": 8, "pdf.fonttype": 42})
    fig = plt.figure(figsize=(7.1, 5.6))
    country = fig.add_axes([0.075, 0.23, 0.42, 0.68])
    region = fig.add_axes([0.575, 0.56, 0.395, 0.38])
    metro = fig.add_axes([0.575, 0.14, 0.395, 0.32])

    draw_base(country, features, NATIONAL, 2, 0)
    draw_base(region, features, REGION, 0.2, 1)
    draw_base(metro, features, METRO, 0.05, 2)
    for ax, text in ((country, "(a) Paraguay y países limítrofes"),
                     (region, "(b) Asunción y Cerrito"),
                     (metro, "(c) Área metropolitana")):
        ax.set_title(text, fontsize=9.4, fontweight="bold", pad=7)

    for lon, lat, text in [(-61.1,-19.05,"Bolivia"),(-55.3,-22.0,"Brasil"),
                           (-59.45,-23.65,"Paraguay"),(-60.0,-26.5,"Argentina")]:
        country.text(lon, lat, text, fontsize=8.5, color=INK, ha="center",
                     bbox=dict(facecolor="#fcfcfa", edgecolor="none", pad=0.8))
    country.annotate("Río Paraguay", (-57.81,-22.58), xytext=(-60.55,-22.6),
                     arrowprops=dict(arrowstyle="-", color=RIVER, lw=0.7),
                     ha="left", va="center", fontsize=8, color="#477e9c")
    extent(country, REGION, "(b)", (4, 5))
    country.annotate("Asunción", (-57.60,-25.30), xytext=(-59.6,-25.15),
                     ha="right", fontsize=8,
                     arrowprops=dict(arrowstyle="-", lw=0.7, color=INK))
    scale(country, NATIONAL, 200, x_fraction=0.34, y_fraction=0.07)

    points(region, stations, 17)
    extent(region, METRO, "(c)", (3, 3))
    region.annotate("11  Cerrito", (stations[-1]["longitud"],stations[-1]["latitud"]),
                    xytext=(-28, 10), textcoords="offset points",
                    ha="right", va="bottom", fontsize=8.4,
                    arrowprops=dict(arrowstyle="-", lw=0.6, color=STYLES["Fondo rural"][0]))
    region.text(-57.79,-25.10,"Presidente Hayes", fontsize=7.7, color=INK)
    region.text(-57.80,-25.365,"Argentina", fontsize=7.6, color=INK)
    region.annotate("Asunción",(-57.64,-25.29),xytext=(-57.80,-25.245),
                    ha="left", va="bottom", fontsize=8,
                    arrowprops=dict(arrowstyle="-", color=INK, lw=0.6))
    region.annotate("Río Paraguay",(-57.554736328125,-25.201690362506),
                    xytext=(-57.47,-25.19), ha="right", color="#477e9c",
                    arrowprops=dict(arrowstyle="-",color=RIVER,lw=0.65),fontsize=7.6)
    scale(region, REGION, 10, x_fraction=0.95, y_fraction=0.64)

    metro.text(-57.665,-25.235,"Asunción",fontsize=7.8,color=INK,va="top")
    metro.text(-57.51,-25.30,"Central",fontsize=7.8,color=INK,ha="center")
    points(metro, stations[:-1], 29)
    offsets={1:(9,-5),2:(9,1),3:(0,-10),4:(-8,-7),5:(8,-8),
             6:(6,8),7:(-3,-10),8:(-9,7),9:(11,0),10:(7,7)}
    for s in stations[:-1]:
        metro.annotate(str(s["id"]), (s["longitud"],s["latitud"]),
                       xytext=offsets[s["id"]], textcoords="offset points",
                       ha="center", va="center", fontsize=8, color=INK,zorder=6)
    scale(metro,METRO,5)

    handles=[Line2D([],[],marker=marker,ls="",color=color,markersize=5.6,
                    label=label) for label,(color,marker) in STYLES.items()]
    handles.extend([Line2D([],[],color=BORDER,ls="--",lw=0.9,label="Límite internacional"),
                    Line2D([],[],color=DEPT,lw=0.7,label="Límite departamental / capital"),
                    Line2D([],[],color=RIVER,lw=1.15,label="Hidrografía")])
    fig.legend(handles=handles,loc="lower left",bbox_to_anchor=(0.085,0.09),
               ncol=2,frameon=False,fontsize=8,handletextpad=0.5,columnspacing=1.35)
    fig.text(0.5,0.022,"WGS 84 · Cartografía Natural Earth 1:10 millones",
             ha="center",fontsize=7.5,color="#555555")
    args.output.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(args.output,metadata={"Title":"Red de monitoreo del LME–FIUNA",
                                     "CreationDate":STAMP,"ModDate":STAMP})
    plt.close(fig)


if __name__ == "__main__":
    main()
