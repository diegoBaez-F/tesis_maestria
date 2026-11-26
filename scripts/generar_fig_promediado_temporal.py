#!/usr/bin/env python3
"""Genera la figura reproducible sobre el efecto del tiempo de promediado.

Construye una señal sintética determinista de concentración másica de PM2.5
(en ug m^-3) a resolución de 1 min durante un intervalo de 6 h, calcula por
agregación exacta en bloques contiguos los promedios de 15 min, 1 h y 6 h, y
compila la figura vectorial `figuras/fig_02_promediado_temporal.pdf` mediante
XeLaTeX + TikZ usando únicamente la biblioteca estándar de Python.
"""

from __future__ import annotations

import math
import random
import shutil
import subprocess
import tempfile
from pathlib import Path


SEED = 20261126
TOTAL_HOURS = 6
MINUTES_PER_HOUR = 60
N_MINUTES = TOTAL_HOURS * MINUTES_PER_HOUR  # 360 subintervalos de 1 min
Y_MAX = 100.0


def generar_senal_1min() -> list[float]:
    """Genera 360 promedios elementales contiguos (1 min) en [0, 6] h.

    La señal combina:
      1. Fondo urbano suave con modulación lenta (15-21 ug m^-3).
      2. Excursión aguda y breve centrada en t = 1.35 h (~9 min de anchura),
         representativa de un penacho local intenso.
      3. Episodio sostenido entre ~3.0 h y ~4.6 h con subestructura bimodal,
         representativo de acumulación o transporte de escala horaria.
      4. Fluctuaciones rápidas correlacionadas (proceso autorregresivo de
         orden 1 más agitación local modulada por la amplitud de la señal),
         representativas de turbulencia de microescala.
    """
    rng = random.Random(SEED)
    valores: list[float] = []
    ar_state = 0.0

    for m in range(N_MINUTES):
        # Punto medio del subintervalo [m, m+1] min expresado en horas
        t = (m + 0.5) / MINUTES_PER_HOUR

        # 1. Fondo suave
        fondo = (
            16.5
            + 2.8 * math.sin(2.0 * math.pi * (t - 0.4) / 6.0)
            + 1.5 * math.cos(2.0 * math.pi * t / 2.7)
        )

        # 2. Pico agudo y breve alrededor de t = 1.35 h
        pico_breve = 64.0 * math.exp(-0.5 * ((t - 1.35) / 0.065) ** 2)

        # 3. Episodio sostenido con subestructura interna entre 3.0 h y 4.6 h
        episodio_a = 42.0 * math.exp(-0.5 * ((t - 3.42) / 0.26) ** 2)
        episodio_b = 34.0 * math.exp(-0.5 * ((t - 4.12) / 0.22) ** 2)
        pulso_menor = 16.0 * math.exp(-0.5 * ((t - 5.22) / 0.11) ** 2)

        base = fondo + pico_breve + episodio_a + episodio_b + pulso_menor

        # 4. Fluctuación turbulenta autorregresiva (heterocedástica moderada)
        ar_state = 0.58 * ar_state + rng.gauss(0.0, 1.0)
        escala_turb = 1.9 + 0.085 * (base - 14.0)
        ruido_alta_frec = rng.gauss(0.0, 0.45 * escala_turb)

        rho = max(4.0, min(96.0, base + escala_turb * ar_state * 0.65 + ruido_alta_frec))
        valores.append(rho)

    return valores


def agregar_bloques(serie: list[float], tam_bloque: int) -> list[float]:
    """Calcula promedios exactos en bloques contiguos y disjuntos."""
    if len(serie) % tam_bloque != 0:
        raise ValueError(f"La longitud {len(serie)} no es múltiplo de {tam_bloque}.")
    n_bloques = len(serie) // tam_bloque
    return [
        sum(serie[i * tam_bloque : (i + 1) * tam_bloque]) / tam_bloque
        for i in range(n_bloques)
    ]


def coords_escalon(promedios: list[float], dt_horas: float) -> str:
    """Devuelve coordenadas TikZ de una función escalonada en [0, 6] h."""
    pts: list[str] = []
    for k, val in enumerate(promedios):
        t0 = k * dt_horas
        t1 = (k + 1) * dt_horas
        pts.append(f"({t0:.5f},{val:.4f})")
        pts.append(f"({t1:.5f},{val:.4f})")
    return " -- ".join(pts)


def coords_alta_res(serie_1min: list[float]) -> str:
    """Devuelve polilínea continua de los registros de 1 min en [0, 6] h."""
    dt = 1.0 / MINUTES_PER_HOUR
    pts = [f"(0.00000,{serie_1min[0]:.4f})"]
    for m, val in enumerate(serie_1min):
        t_mid = (m + 0.5) * dt
        pts.append(f"({t_mid:.5f},{val:.4f})")
    pts.append(f"(6.00000,{serie_1min[-1]:.4f})")
    return " -- ".join(pts)


def construir_tex(
    s_1m: list[float],
    s_15m: list[float],
    s_1h: list[float],
    s_6h: list[float],
) -> str:
    """Construye el documento standalone XeLaTeX/TikZ de los cuatro paneles."""
    traza_a = coords_alta_res(s_1m)
    traza_b = coords_escalon(s_15m, 0.25)
    traza_c = coords_escalon(s_1h, 1.0)
    traza_d = coords_escalon(s_6h, 6.0)

    paneles = [
        ("a", r"(a) Señal de alta resolución ($\delta t = 1\text{ min}$)", traza_a, "0.55pt", False),
        ("b", r"(b) Promedio cada $15\text{ min}$ ($\Delta t = 15\text{ min}$)", traza_b, "0.90pt", True),
        ("c", r"(c) Promedio horario ($\Delta t = 1\text{ h}$)", traza_c, "0.95pt", True),
        ("d", r"(d) Promedio en $6\text{ h}$ ($\Delta t = 6\text{ h}$)", traza_d, "1.00pt", True),
    ]

    # Dimensiones de cada panel en cm: ancho 12.6 cm (escala x: 2.1 cm/h), alto 3.1 cm (escala y: 0.031 cm / (ug m^-3))
    sep_vertical = 3.65
    bloques_tikz: list[str] = []

    for idx, (_, titulo, traza, grosor, mostrar_relleno) in enumerate(paneles):
        y_shift = -idx * sep_vertical
        es_ultimo = idx == len(paneles) - 1

        etiquetas_x = ""
        if es_ultimo:
            etiquetas_x = r"""
      \foreach \x in {0,1,2,3,4,5,6} {
        \node[below, font=\small] at (\x, -0.10*32.258) {\x};
      }
      \node[below, font=\small] at (3.0, -0.46*32.258) {Tiempo (h)};"""

        relleno = ""
        if mostrar_relleno:
            relleno = f"\\fill[black!6] (0,0) -- {traza} -- (6,0) -- cycle;"

        bloque = f"""
    \\begin{{scope}}[yshift={y_shift:.3f}cm, x=2.1cm, y=0.031cm]
      % Rejilla de referencia tenue
      \\foreach \\x in {{1,2,3,4,5}} {{
        \\draw[black!12, line width=0.3pt] (\\x, 0) -- (\\x, {Y_MAX:.1f});
      }}
      \\foreach \\y in {{25,50,75}} {{
        \\draw[black!12, line width=0.3pt] (0, \\y) -- (6, \\y);
      }}
      {relleno}
      % Señal o promedio por bloques
      \\draw[black, line width={grosor}, line join=round] {traza};
      % Marco y marcas interiores
      \\draw[black, line width=0.55pt] (0,0) rectangle (6,{Y_MAX:.1f});
      \\foreach \\x in {{1,2,3,4,5}} {{
        \\draw[black, line width=0.45pt] (\\x, 0) -- ++(0, 3.2pt);
        \\draw[black, line width=0.45pt] (\\x, {Y_MAX:.1f}) -- ++(0, -3.2pt);
      }}
      \\foreach \\y in {{0,25,50,75,100}} {{
        \\node[left, font=\\footnotesize] at (-0.06, \\y) {{\\y}};
      }}
      \\foreach \\y in {{25,50,75}} {{
        \\draw[black, line width=0.45pt] (0, \\y) -- ++(3.2pt, 0);
        \\draw[black, line width=0.45pt] (6, \\y) -- ++(-3.2pt, 0);
      }}
      % Identificador del panel
      \\node[anchor=north east, font=\\footnotesize, fill=white, fill opacity=0.88, text opacity=1, inner sep=2pt] at (5.92, 95.5) {{{titulo}}};{etiquetas_x}
    \\end{{scope}}"""
        bloques_tikz.append(bloque)

    centro_vertical = -1.5 * sep_vertical + 0.5 * (Y_MAX * 0.031)
    cuerpo = "\n".join(bloques_tikz)

    return rf"""\documentclass[border=4pt]{{standalone}}
\usepackage{{fontspec}}
\usepackage{{amsmath}}
\usepackage{{tikz}}
\begin{{document}}
\begin{{tikzpicture}}
{cuerpo}
  % Etiqueta vertical común centrada en los cuatro paneles
  \node[rotate=90, anchor=south, font=\small] at (-1.08cm, {centro_vertical:.3f}cm) {{Concentración de $\text{{PM}}_{{2,5}}$ ($\mu\text{{g}}\,\text{{m}}^{{-3}}$)}};
\end{{tikzpicture}}
\end{{document}}
"""


def main() -> None:
    if shutil.which("xelatex") is None:
        raise RuntimeError("No se encontró 'xelatex' en el PATH.")

    raiz_repo = Path(__file__).resolve().parents[1]
    ruta_salida = raiz_repo / "figuras" / "fig_02_promediado_temporal.pdf"
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    s_1m = generar_senal_1min()
    s_15m = agregar_bloques(s_1m, 15)
    s_1h = agregar_bloques(s_1m, 60)
    s_6h = agregar_bloques(s_1m, 360)

    # Comprobaciones exactas de conservación de la media y cotas anidadas
    media_1m = sum(s_1m) / len(s_1m)
    media_15m = sum(s_15m) / len(s_15m)
    media_1h = sum(s_1h) / len(s_1h)
    media_6h = s_6h[0]
    assert math.isclose(media_1m, media_15m, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(media_15m, media_1h, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(media_1h, media_6h, rel_tol=0.0, abs_tol=1e-12)
    assert max(s_1m) >= max(s_15m) >= max(s_1h) >= max(s_6h)
    assert min(s_1m) <= min(s_15m) <= min(s_1h) <= min(s_6h)

    tex_src = construir_tex(s_1m, s_15m, s_1h, s_6h)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir)
        tex_file = tmp_path / "fig_02_promediado_temporal.tex"
        tex_file.write_text(tex_src, encoding="utf-8")

        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_file.name],
            cwd=tmp_path,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        shutil.copy2(tmp_path / "fig_02_promediado_temporal.pdf", ruta_salida)

    print(f"Figura generada en: {ruta_salida}")
    print(
        f"Resumen (ug m^-3) | media global = {media_6h:.2f} | "
        f"máx (1m, 15m, 1h, 6h) = ({max(s_1m):.1f}, {max(s_15m):.1f}, {max(s_1h):.1f}, {max(s_6h):.1f}) | "
        f"mín (1m, 15m, 1h, 6h) = ({min(s_1m):.1f}, {min(s_15m):.1f}, {min(s_1h):.1f}, {min(s_6h):.1f})"
    )
    print("Promedios horarios (1 h):", [round(v, 1) for v in s_1h])


if __name__ == "__main__":
    main()
