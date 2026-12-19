#!/usr/bin/env python3
"""Figura 4.2: Red de monitoreo del LME–FIUNA con mapa principal e inset regional."""
import argparse
import csv
from datetime import datetime, timezone
import json
from math import cos, radians
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon, Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter, MultipleLocator

ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "fig_04_estaciones_fiuna.pdf"
STAMP = datetime(2026, 12, 19, tzinfo=timezone.utc)

# Dominios geográficos (oeste, este, sur, norte) en grados WGS 84.
# Mapa principal: dominio completo de la red FIUNA (Asunción, área metropolitana y Cerrito).
MAIN_BOUNDS = (-57.935, -57.415, -25.374, -24.924)
# Inset: contexto regional (Paraguay y países limítrofes).
REGIONAL_BOUNDS = (-63.40, -53.70, -28.10, -18.70)

STYLES = {
    "Tráfico": ("#a63631", "o"),
    "Fondo urbano": ("#1f6985", "s"),
    "Fondo rural": ("#2f6f4e", "^"),
}

BG_EXTERIOR = "#f8f8f5"
BG_PARAGUAY = "#edf2e8"
BG_PARAGUAY_INSET = "#e4ecde"
INK = "#203139"
MUTED_INK = "#56646b"
ADMIN_INK = "#58675b"
BORDER = "#525b61"
RIVER = "#4c8aad"
RIVER_CASING = "#cfe2ec"
RIVER_INK = "#326785"
DEPT = "#859681"
GRID = "#dce1df"
SPINE = "#5e686d"
EXTENT_COLOR = "#8f2d28"


def resolve_data_dirs():
    """Localiza los insumos existentes sin modificar archivos de datos."""
    local_data = ROOT / "datos_fig_04_estaciones_fiuna"
    stations_candidates = [
        local_data / "estaciones_fiuna.tsv",
        ROOT / "estaciones_fiuna.tsv",
    ]
    carto_candidates = [
        local_data / "cartografia.geojson",
        Path("/tmp/tesis_rev_metodologia/ensayos_rechazados/datos_fig_04_estaciones_fiuna/cartografia.geojson"),
        ROOT.parent.parent.parent / "tesis_maestria/scripts/datos_fig_04_estaciones_fiuna/cartografia.geojson",
    ]
    stations_path = next((p for p in stations_candidates if p.exists()), None)
    carto_path = next((p for p in carto_candidates if p.exists()), None)
    if stations_path is None or carto_path is None:
        raise FileNotFoundError("No se encontraron estaciones_fiuna.tsv o cartografia.geojson.")
    return stations_path, carto_path


def load_stations(stations_path: Path):
    with stations_path.open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    for row in rows:
        row["id"] = int(row["id"])
        row["latitud"] = float(row["latitud"])
        row["longitud"] = float(row["longitud"])
    assert [row["id"] for row in rows] == list(range(1, 12))
    return rows


def iter_lines(geometry):
    gtype = geometry["type"]
    if gtype == "LineString":
        return [geometry["coordinates"]]
    if gtype == "MultiLineString":
        return geometry["coordinates"]
    raise ValueError(f"Geometría lineal no soportada: {gtype}")


def fmt_lon(x, decimals):
    val = f"{abs(x):.{decimals}f}".replace(".", ",")
    return f"{val}° O"


def fmt_lat(y, decimals):
    val = f"{abs(y):.{decimals}f}".replace(".", ",")
    return f"{val}° S"


def halo(width=2.6, color=BG_PARAGUAY):
    return [pe.withStroke(linewidth=width, foreground=color)]


BOUNDARY_RIVER_IDS = {
    1159116483,  # Río Pilcomayo (tramo limítrofe)
    1159129191,  # Río Paraná (límite oriental PY–BR)
    1159129199,  # Río Paraná (límite suroriental PY–AR)
    1159118169,  # Río Paraguay (eje divisorio y limítrofe)
}


def iter_boundary_river_segments(feature):
    """ Conserva únicamente tramos fluviales que actúan como límites naturales de Paraguay/Asunción. """
    ne_id = feature["properties"].get("ne_id")
    if ne_id not in BOUNDARY_RIVER_IDS:
        return []
    segments = []
    for coords in iter_lines(feature["geometry"]):
        if ne_id == 1159116483:  # Pilcomayo: solo desde el trifinio Esmeralda (-62,64°) hasta Asunción
            pts = [p for p in coords if p[0] >= -62.65]
        elif ne_id == 1159129199:  # Paraná: excluir bifurcaciones internas en Brasil al norte de Salto del Guairá (-24,06°)
            if min(p[1] for p in coords) > -24.065:
                continue
            pts = coords
        elif ne_id == 1159118169:  # Paraguay: excluir tramo argentino aguas abajo de Confluencia (-27,32°) y Pantanal interno
            pts = [p for p in coords if -27.32 <= p[1] <= -19.88]
        else:
            pts = coords
        if len(pts) >= 2:
            segments.append(pts)
    return segments


def draw_cartography(
    ax,
    features,
    bounds,
    paraguay_fill=BG_PARAGUAY,
    river_lw=1.75,
    river_casing=True,
    border_lw=0.72,
    dept_lw=0.62,
):
    west, east, south, north = bounds
    ax.set(xlim=(west, east), ylim=(south, north), facecolor=BG_EXTERIOR)
    ax.set_aspect(1.0 / cos(radians((south + north) / 2.0)))

    for f in features:
        if f["properties"]["tipo"] == "pais":
            ax.fill(
                *zip(*f["geometry"]["coordinates"][0]),
                facecolor=paraguay_fill,
                edgecolor="none",
                zorder=1.0,
            )

    for f in features:
        if f["properties"]["tipo"] == "departamento":
            ax.plot(
                *zip(*f["geometry"]["coordinates"][0]),
                color=DEPT,
                lw=dept_lw,
                ls="-",
                zorder=2.2,
            )

    for f in features:
        if f["properties"]["tipo"] == "rio":
            for coords in iter_boundary_river_segments(f):
                xs, ys = zip(*coords)
                if river_casing:
                    ax.plot(
                        xs,
                        ys,
                        color=RIVER_CASING,
                        lw=river_lw + 1.0,
                        solid_capstyle="round",
                        solid_joinstyle="round",
                        zorder=3.0,
                    )
                ax.plot(
                    xs,
                    ys,
                    color=RIVER,
                    lw=river_lw,
                    solid_capstyle="round",
                    solid_joinstyle="round",
                    zorder=3.1,
                )

    for f in features:
        if f["properties"]["tipo"] == "limite":
            for coords in iter_lines(f["geometry"]):
                ax.plot(
                    *zip(*coords),
                    color=BORDER,
                    lw=border_lw,
                    ls=(0, (3.4, 2.2)),
                    zorder=3.6,
                )


def draw_scale_bar(ax, bounds, km, x_right_frac, y_frac, tick_h_frac=0.015, fontsize=7.4, bg=BG_PARAGUAY):
    west, east, south, north = bounds
    lat = south + y_frac * (north - south)
    lon_right = west + x_right_frac * (east - west)
    span = km / (111.32 * cos(radians(lat)))
    lon_left = lon_right - span
    lon_mid = 0.5 * (lon_left + lon_right)
    tick_h = tick_h_frac * (north - south)

    ax.plot(
        [lon_left, lon_right],
        [lat, lat],
        color=bg,
        lw=4.0,
        solid_capstyle="butt",
        zorder=6.0,
    )
    ax.plot(
        [lon_left, lon_right],
        [lat, lat],
        color=INK,
        lw=1.7,
        solid_capstyle="butt",
        zorder=6.2,
    )
    for x_tick, h in ((lon_left, tick_h), (lon_mid, 0.65 * tick_h), (lon_right, tick_h)):
        ax.plot(
            [x_tick, x_tick],
            [lat - 0.45 * h, lat + 0.55 * h],
            color=INK,
            lw=0.82,
            zorder=6.3,
        )
    ax.text(
        lon_mid,
        lat + 0.72 * tick_h,
        f"{km} km",
        ha="center",
        va="bottom",
        fontsize=fontsize,
        color=INK,
        path_effects=halo(2.5, bg),
        zorder=6.4,
    )


def draw_north_arrow(ax, bounds, x_frac=0.945, y_frac=0.925):
    west, east, south, north = bounds
    cx = west + x_frac * (east - west)
    cy = south + y_frac * (north - south)
    dy = 0.036 * (north - south)
    dx = 0.34 * dy / cos(radians((south + north) / 2.0))

    left_wing = Polygon(
        [(cx, cy + dy * 0.55), (cx - dx, cy - dy * 0.45), (cx, cy - dy * 0.20)],
        closed=True,
        facecolor=INK,
        edgecolor=INK,
        lw=0.45,
        zorder=6.5,
    )
    right_wing = Polygon(
        [(cx, cy + dy * 0.55), (cx + dx, cy - dy * 0.45), (cx, cy - dy * 0.20)],
        closed=True,
        facecolor="#ffffff",
        edgecolor=INK,
        lw=0.55,
        zorder=6.5,
    )
    ax.add_patch(left_wing)
    ax.add_patch(right_wing)
    ax.text(
        cx,
        cy + dy * 0.66,
        "N",
        ha="center",
        va="bottom",
        fontsize=7.7,
        fontweight="bold",
        color=INK,
        path_effects=halo(2.4, BG_PARAGUAY),
        zorder=6.6,
    )


def plot_stations(ax, stations, sizes, rim_lw=0.95, zorder=5.8):
    for s in stations:
        color, marker = STYLES[s["clase"]]
        size = sizes.get(s["clase"], 44) if isinstance(sizes, dict) else sizes
        ax.scatter(
            s["longitud"],
            s["latitud"],
            s=size * 1.35,
            c="#1b2930",
            marker=marker,
            alpha=0.16,
            linewidths=0,
            zorder=zorder - 0.1,
        )
        ax.scatter(
            s["longitud"],
            s["latitud"],
            s=size,
            c=color,
            marker=marker,
            edgecolors="#ffffff",
            linewidths=rim_lw,
            zorder=zorder,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    stations_path, carto_path = resolve_data_dirs()
    stations = load_stations(stations_path)
    features = json.loads(carto_path.read_text(encoding="utf-8"))["features"]

    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["DejaVu Serif"],
        "font.size": 8.0,
        "pdf.fonttype": 42,
        "axes.unicode_minus": False,
    })

    # Proporción exacta alineada con MAIN_BOUNDS (W/H físico = 1,0460).
    fig = plt.figure(figsize=(6.8, 6.35))
    ax = fig.add_axes([0.090, 0.185, 0.805, 0.757])

    # --- MAPA PRINCIPAL: RED COMPLETA LME–FIUNA (ESTACIONES 1–11) ---
    draw_cartography(
        ax,
        features,
        MAIN_BOUNDS,
        paraguay_fill=BG_PARAGUAY,
        river_lw=1.75,
        river_casing=True,
        border_lw=0.75,
        dept_lw=0.65,
    )

    ax.xaxis.set_major_locator(MultipleLocator(0.1))
    ax.yaxis.set_major_locator(MultipleLocator(0.1))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: fmt_lon(x, 1)))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: fmt_lat(y, 1)))
    ax.tick_params(
        axis="x",
        bottom=True,
        top=False,
        labelbottom=True,
        labelsize=7.5,
        colors=INK,
        length=2.8,
        width=0.65,
        pad=2.5,
    )
    ax.tick_params(
        axis="y",
        left=False,
        right=True,
        labelleft=False,
        labelright=True,
        labelsize=7.5,
        colors=INK,
        length=2.8,
        width=0.65,
        pad=2.5,
    )
    ax.grid(color=GRID, lw=0.38, zorder=1.6)
    for spine in ax.spines.values():
        spine.set_color(SPINE)
        spine.set_linewidth(0.8)

    # Toponimia territorial e hidrográfica en el mapa principal.
    ax.text(
        -57.605,
        -25.055,
        "Presidente Hayes",
        fontsize=8.4,
        color=ADMIN_INK,
        ha="center",
        va="center",
        path_effects=halo(2.6, BG_PARAGUAY),
        zorder=4.1,
    )
    ax.text(
        -57.596,
        -25.251,
        "Asunción",
        fontsize=7.9,
        color=ADMIN_INK,
        ha="center",
        va="center",
        path_effects=halo(2.5, BG_PARAGUAY),
        zorder=4.1,
    )
    ax.text(
        -57.468,
        -25.205,
        "Central",
        fontsize=8.4,
        color=ADMIN_INK,
        ha="center",
        va="center",
        path_effects=halo(2.6, BG_PARAGUAY),
        zorder=4.1,
    )
    ax.text(
        -57.427,
        -25.080,
        "Cordillera",
        fontsize=7.7,
        color=ADMIN_INK,
        ha="right",
        va="center",
        path_effects=halo(2.5, BG_PARAGUAY),
        zorder=4.1,
    )
    ax.text(
        -57.825,
        -25.295,
        "ARGENTINA",
        fontsize=8.0,
        color=MUTED_INK,
        ha="center",
        va="center",
        path_effects=halo(2.5, BG_EXTERIOR),
        zorder=4.1,
    )
    ax.text(
        -57.552,
        -25.165,
        "Río Paraguay",
        fontsize=7.6,
        style="italic",
        color=RIVER_INK,
        rotation=67,
        ha="center",
        va="center",
        path_effects=halo(2.4, BG_PARAGUAY),
        zorder=4.2,
    )
    ax.text(
        -57.742,
        -25.222,
        "Río Pilcomayo",
        fontsize=7.3,
        style="italic",
        color=RIVER_INK,
        rotation=-53,
        ha="center",
        va="center",
        path_effects=halo(2.4, BG_EXTERIOR),
        zorder=4.2,
    )

    # Estaciones (1–11) con alta jerarquía visual.
    station_sizes = {"Tráfico": 42, "Fondo urbano": 40, "Fondo rural": 58}
    plot_stations(ax, stations, station_sizes, rim_lw=0.9, zorder=5.8)

    # Etiquetas "ID · Sitio" con líneas guía finas donde hay proximidad metropolitana.
    # Formato: id -> (lon_text, lat_text, ha, va, use_leader, bg_halo)
    callouts = {
        11: (-57.558, -24.9546, "right", "center", False, BG_PARAGUAY),
        10: (-57.533, -25.2435, "left", "center", True, BG_PARAGUAY),
        9: (-57.531, -25.2655, "left", "center", True, BG_PARAGUAY),
        5: (-57.526, -25.2930, "left", "center", True, BG_PARAGUAY),
        2: (-57.526, -25.3165, "left", "center", True, BG_PARAGUAY),
        1: (-57.498, -25.3475, "center", "top", True, BG_PARAGUAY),
        3: (-57.5843, -25.3545, "center", "top", True, BG_PARAGUAY),
        4: (-57.668, -25.3350, "right", "center", True, BG_EXTERIOR),
        7: (-57.674, -25.3080, "right", "center", True, BG_EXTERIOR),
        8: (-57.678, -25.2815, "right", "center", True, BG_EXTERIOR),
        6: (-57.6033, -25.2765, "center", "bottom", True, BG_PARAGUAY),
    }
    for s in stations:
        tx, ty, ha, va, leader, bg_col = callouts[s["id"]]
        label_text = f"{s['id']} · {s['nombre_corto']}"
        weight = "bold" if s["id"] == 11 else "normal"
        arrow = (
            dict(
                arrowstyle="-",
                color="#5c6a70",
                lw=0.55,
                shrinkA=1.5,
                shrinkB=3.2,
            )
            if leader
            else None
        )
        ax.annotate(
            label_text,
            (s["longitud"], s["latitud"]),
            xytext=(tx, ty),
            textcoords="data",
            ha=ha,
            va=va,
            fontsize=7.35 if s["id"] != 11 else 7.8,
            fontweight=weight,
            color=INK,
            arrowprops=arrow,
            path_effects=halo(2.6, bg_col),
            zorder=6.3,
        )

    draw_north_arrow(ax, MAIN_BOUNDS, x_frac=0.942, y_frac=0.930)
    draw_scale_bar(ax, MAIN_BOUNDS, km=10, x_right_frac=0.285, y_frac=0.052, tick_h_frac=0.012, bg=BG_EXTERIOR)

    # --- INSET REGIONAL ACOPLADO EN ESQUINA NOROESTE: PARAGUAY Y PAÍSES LIMÍTROFES ---
    # Proporción física exacta de REGIONAL_BOUNDS (W/H = 0,9470) dentro de ax (W/H = 1,0460):
    # w_in = 0,444 -> h_in = 0,444 * 1,0460 / 0,9470 = 0,4904.
    inset_rect = [0.0, 0.510, 0.444, 0.490]
    buffer_patch = Rectangle(
        (0.0, inset_rect[1] - 0.008),
        inset_rect[2] + 0.007,
        inset_rect[3] + 0.008,
        transform=ax.transAxes,
        facecolor="#ffffff",
        edgecolor="none",
        zorder=7.0,
    )
    ax.add_patch(buffer_patch)

    ax_in = ax.inset_axes(inset_rect, zorder=7.5)
    draw_cartography(
        ax_in,
        features,
        REGIONAL_BOUNDS,
        paraguay_fill=BG_PARAGUAY_INSET,
        river_lw=0.68,
        river_casing=False,
        border_lw=0.58,
        dept_lw=0.34,
    )

    ax_in.xaxis.set_major_locator(FixedLocator([-62, -58, -54]))
    ax_in.yaxis.set_major_locator(FixedLocator([-28, -24, -20]))
    ax_in.xaxis.set_major_formatter(FuncFormatter(lambda x, _: fmt_lon(x, 0)))
    ax_in.yaxis.set_major_formatter(FuncFormatter(lambda y, _: fmt_lat(y, 0)))
    ax_in.tick_params(
        axis="x",
        bottom=False,
        top=True,
        labelbottom=False,
        labeltop=True,
        labelsize=6.7,
        colors=MUTED_INK,
        length=2.2,
        width=0.55,
        pad=2.0,
    )
    ax_in.tick_params(
        axis="y",
        left=True,
        right=False,
        labelleft=True,
        labelright=False,
        labelsize=6.7,
        colors=MUTED_INK,
        length=2.2,
        width=0.55,
        pad=2.0,
    )
    ax_in.grid(color=GRID, lw=0.30, zorder=1.5)
    for side, spine in ax_in.spines.items():
        spine.set_color("#3e4c53" if side in ("right", "bottom") else SPINE)
        spine.set_linewidth(0.95 if side in ("right", "bottom") else 0.8)

    # Toponimia regional (Paraguay y países limítrofes).
    ax_in.text(
        -59.65,
        -22.15,
        "PARAGUAY",
        fontsize=7.1,
        fontweight="bold",
        color=INK,
        ha="center",
        va="center",
        path_effects=halo(2.3, BG_PARAGUAY_INSET),
        zorder=4.5,
    )
    ax_in.text(
        -61.35,
        -19.25,
        "BOLIVIA",
        fontsize=6.5,
        color=MUTED_INK,
        ha="center",
        va="center",
        path_effects=halo(2.1, BG_EXTERIOR),
        zorder=4.4,
    )
    ax_in.text(
        -55.05,
        -21.55,
        "BRASIL",
        fontsize=6.5,
        color=MUTED_INK,
        ha="center",
        va="center",
        path_effects=halo(2.1, BG_EXTERIOR),
        zorder=4.4,
    )
    ax_in.text(
        -60.45,
        -26.25,
        "ARGENTINA",
        fontsize=6.5,
        color=MUTED_INK,
        ha="center",
        va="center",
        path_effects=halo(2.1, BG_EXTERIOR),
        zorder=4.4,
    )
    ax_in.text(
        -57.42,
        -23.65,
        "Río Paraguay",
        fontsize=5.9,
        style="italic",
        color=RIVER_INK,
        rotation=-78,
        ha="center",
        va="center",
        path_effects=halo(2.0, BG_PARAGUAY_INSET),
        zorder=4.4,
    )

    # Rectángulo del dominio del mapa principal en el contexto regional.
    mw, me, ms, mn = MAIN_BOUNDS
    ax_in.add_patch(
        Rectangle(
            (mw, ms),
            me - mw,
            mn - ms,
            facecolor=(0.56, 0.18, 0.16, 0.18),
            edgecolor=EXTENT_COLOR,
            lw=1.1,
            zorder=6.2,
        )
    )
    ax_in.annotate(
        "Asunción",
        (mw, (ms + mn) / 2.0),
        xytext=(-59.35, -25.10),
        textcoords="data",
        ha="right",
        va="center",
        fontsize=6.6,
        color=INK,
        arrowprops=dict(arrowstyle="-", color=EXTENT_COLOR, lw=0.65, shrinkA=1.0, shrinkB=1.5),
        path_effects=halo(2.1, BG_EXTERIOR),
        zorder=6.5,
    )
    draw_scale_bar(
        ax_in,
        REGIONAL_BOUNDS,
        km=200,
        x_right_frac=0.36,
        y_frac=0.075,
        tick_h_frac=0.018,
        fontsize=6.4,
        bg=BG_EXTERIOR,
    )

    # --- LEYENDA SIMÉTRICA ALINEADA POR LÍNEA BASE SUPERIOR Y PIE ---
    station_handles = [
        Line2D(
            [],
            [],
            marker=marker,
            ls="",
            markerfacecolor=color,
            markeredgecolor="#ffffff",
            markeredgewidth=0.8,
            markersize=6.6,
            label=label,
        )
        for label, (color, marker) in STYLES.items()
    ]
    carto_handles = [
        Line2D([], [], color=RIVER, lw=1.75, label="Ríos limítrofes"),
        Line2D([], [], color=BORDER, ls=(0, (3.4, 2.2)), lw=0.9, label="Límite internacional"),
        Line2D([], [], color=DEPT, lw=0.85, label="Límite departamental / capital"),
        Rectangle(
            (0, 0),
            1,
            1,
            facecolor=(0.56, 0.18, 0.16, 0.18),
            edgecolor=EXTENT_COLOR,
            lw=1.0,
            label="Dominio del mapa principal",
        ),
    ]

    leg1 = fig.legend(
        handles=station_handles,
        title="Clasificación funcional",
        loc="upper left",
        bbox_to_anchor=(0.088, 0.128),
        ncol=2,
        frameon=False,
        fontsize=7.5,
        title_fontsize=7.7,
        handletextpad=0.45,
        columnspacing=1.20,
        labelspacing=0.45,
    )
    leg1.get_title().set_fontweight("bold")
    leg1.get_title().set_color(INK)

    leg2 = fig.legend(
        handles=carto_handles,
        title="Elementos cartográficos",
        loc="upper right",
        bbox_to_anchor=(0.915, 0.128),
        ncol=2,
        frameon=False,
        fontsize=7.45,
        title_fontsize=7.7,
        handletextpad=0.5,
        columnspacing=1.15,
        labelspacing=0.45,
    )
    leg2.get_title().set_fontweight("bold")
    leg2.get_title().set_color(INK)

    fig.text(
        0.50,
        0.014,
        "WGS 84 · Cartografía Natural Earth 1:10 millones",
        ha="center",
        va="bottom",
        fontsize=7.2,
        color=MUTED_INK,
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(
        args.output,
        metadata={
            "Title": "Red de monitoreo del LME–FIUNA",
            "CreationDate": STAMP,
            "ModDate": STAMP,
        },
    )
    plt.close(fig)


if __name__ == "__main__":
    main()
