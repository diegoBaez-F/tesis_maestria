#!/usr/bin/env python3
"""Genera la Figura 2.5: velocidad terminal de sedimentación gravitatoria.

Calcula numéricamente desde primeros principios la velocidad terminal de
sedimentación gravitatoria v_t(D_p; rho_p) de partículas esféricas (chi = 1)
en aire a condiciones atmosféricas de referencia (T = 298 K, p = 101 325 Pa),
incluyendo el empuje hidrostático y el factor de corrección por deslizamiento
de Cunningham (parametrización de Allen y Raabe, 1982).

Ejecuta verificaciones numéricas automáticas de:
  - Recorrido libre medio molecular del aire y número de Knudsen.
  - Condición de validez del régimen de arrastre lineal (Re_p < 0,1) en todo
    el dominio [0,01; 20] um y determinación numérica del diámetro en Re_p = 0,1.
  - Contraste frente a las Tablas 9.3 y 9.4 y el ejemplo de la p. 392 de
    Seinfeld y Pandis (2016), distinguiendo formulaciones con y sin empuje.
  - Resolución numérica por bisección de los diámetros geométricos D_p que
    comparten la velocidad terminal correspondiente a D_ca = 2,5 um.

Exporta la figura vectorial `figuras/fig_02_velocidad_sedimentacion.pdf`
mediante XeLaTeX + TikZ empleando únicamente la biblioteca estándar de Python.
"""

from __future__ import annotations

import math
import shutil
import subprocess
import tempfile
from pathlib import Path


# Constantes físicas y condiciones atmosféricas de referencia (SI)
R_GAS = 8.314462618          # Constante universal de los gases [J mol^-1 K^-1]
T_REF = 298.0                # Temperatura absoluta de referencia [K]
P_REF = 101_325.0            # Presión atmosférica de referencia [Pa] (1 atm)
M_AIRE = 0.0289647           # Masa molar media del aire seco [kg mol^-1]
MU_AIRE = 1.8e-5             # Viscosidad dinámica de referencia [kg m^-1 s^-1] (Seinfeld y Pandis, p. 365)
G_STD = 9.80665              # Aceleración gravitatoria estándar [m s^-2]
RHO_0 = 1_000.0              # Densidad unitaria de referencia [kg m^-3] (1,00 g cm^-3)

# Dominio granulométrico [m] y densidades ilustrativas [g cm^-3]
DP_MIN_UM = 0.01
DP_MAX_UM = 20.0
DCA_REF_UM = 2.5
DENSIDADES_GCM3 = (0.50, 1.00, 1.50, 2.65)


def densidad_aire(t_k: float = T_REF, p_pa: float = P_REF) -> float:
    """Densidad del aire seco ideal [kg m^-3]."""
    return p_pa * M_AIRE / (R_GAS * t_k)


def recorrido_libre_medio_aire(
    t_k: float = T_REF,
    p_pa: float = P_REF,
    mu_pas: float = MU_AIRE,
) -> float:
    """Recorrido libre medio del aire según ec. (9.6) de Seinfeld y Pandis [m]."""
    vel_termica_factor = math.sqrt(8.0 * M_AIRE / (math.pi * R_GAS * t_k))
    return 2.0 * mu_pas / (p_pa * vel_termica_factor)


def knudsen(dp_m: float, lam_m: float) -> float:
    """Número de Knudsen con la convención Kn = 2 * lambda / D_p."""
    return 2.0 * lam_m / dp_m


def cunningham(dp_m: float, lam_m: float) -> float:
    """Factor de corrección por deslizamiento de Cunningham (Allen y Raabe, 1982)."""
    kn = knudsen(dp_m, lam_m)
    return 1.0 + kn * (1.257 + 0.4 * math.exp(-1.1 / kn))


def tiempo_relajacion_esfera(dp_m: float, rho_p_kgm3: float, lam_m: float) -> float:
    """Tiempo de relajación dinámica tau_rel [s] de una esfera en régimen de Stokes."""
    return rho_p_kgm3 * (dp_m ** 2) * cunningham(dp_m, lam_m) / (18.0 * MU_AIRE)


def velocidad_terminal_esfera(
    dp_m: float,
    rho_p_kgm3: float,
    lam_m: float,
    rho_a_kgm3: float,
    incluir_empuje: bool = True,
) -> float:
    """Velocidad terminal de sedimentación gravitatoria v_t [m s^-1] (Re_p < 0,1)."""
    tau = tiempo_relajacion_esfera(dp_m, rho_p_kgm3, lam_m)
    factor_flotabilidad = (1.0 - rho_a_kgm3 / rho_p_kgm3) if incluir_empuje else 1.0
    return tau * G_STD * factor_flotabilidad


def reynolds_particula(dp_m: float, u_rel_ms: float, rho_a_kgm3: float) -> float:
    """Número de Reynolds de partícula basado en el diámetro."""
    return rho_a_kgm3 * u_rel_ms * dp_m / MU_AIRE


def resolver_biseccion(func, a: float, b: float, tol_rel: float = 1e-13, max_iter: int = 120) -> float:
    """Resuelve numéricamente func(x) = 0 en [a, b] para funciones monótonas."""
    fa = func(a)
    fb = func(b)
    if fa * fb > 0.0:
        raise ValueError(f"El intervalo [{a}, {b}] no encierra cambio de signo (fa={fa}, fb={fb}).")
    if fa == 0.0:
        return a
    if fb == 0.0:
        return b

    lo, hi = a, b
    flo = fa
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        fmid = func(mid)
        if fmid == 0.0 or abs(hi - lo) <= tol_rel * max(abs(mid), 1e-30):
            return mid
        if flo * fmid < 0.0:
            hi = mid
        else:
            lo = mid
            flo = fmid
    return 0.5 * (lo + hi)


def fmt_es(valor: float, decimales: int) -> str:
    """Formatea un número real con coma decimal castellana."""
    return f"{valor:.{decimales}f}".replace(".", "{,}")


def ejecutar_verificaciones(lam_m: float, rho_a: float) -> dict[str, object]:
    """Ejecuta comprobaciones físicas, asintóticas y frente a Seinfeld y Pandis (2016)."""
    # 1. Recorrido libre medio de referencia (Seinfeld y Pandis, ec. 9.7, p. 365: 0,0651 um)
    lam_um = lam_m * 1e6
    assert 0.06505 < lam_um < 0.06520, f"lambda fuera del rango esperado: {lam_um} um"

    # 2. Monotonicidad estricta decreciente de Cc(D_p) y límite molecular libre 3,314 * lambda / D_p
    malla_dp = [10.0 ** (-3.0 + 0.05 * k) * 1e-6 for k in range(95)]
    valores_cc = [cunningham(d, lam_m) for d in malla_dp]
    for c_prev, c_next in zip(valores_cc, valores_cc[1:]):
        assert c_next < c_prev, "C_c(D_p) debe ser estrictamente decreciente con D_p."

    dp_asint = 1e-11  # Kn >> 1
    razon_asint = cunningham(dp_asint, lam_m) / (3.314 * lam_m / dp_asint)
    assert abs(razon_asint - 1.0) < 1e-4

    # 3. Contraste frente a Tabla 9.3 (p. 372, valores impresos con redondeo de 3-4 cifras)
    tabla_9_3 = [
        (0.001, 216.0, 0.005),
        (0.01, 22.2, 0.005),
        (0.1, 2.85, 0.006),
        (0.2, 1.865, 0.004),
        (1.0, 1.164, 0.002),
        (10.0, 1.016, 0.002),
        (20.0, 1.008, 0.002),
    ]
    contraste_cc = []
    for d_um, cc_libro, tol in tabla_9_3:
        cc_calc = cunningham(d_um * 1e-6, lam_m)
        err_rel = abs(cc_calc - cc_libro) / cc_libro
        assert err_rel < tol, f"Discrepancia excesiva en Cc({d_um} um): {cc_calc} vs {cc_libro}"
        contraste_cc.append((d_um, cc_calc, cc_libro))

    # 4. Contraste frente a Tabla 9.4 (p. 374, tau_rel para rho_p = 1 g cm^-3;
    # se verifica una diferencia de ~4 % en 0,05 y 0,1 um respecto del valor impreso)
    tabla_9_4 = [
        (0.05, 4.0e-8, 0.06),
        (0.1, 9.2e-8, 0.05),
        (0.5, 1.0e-6, 0.03),
        (1.0, 3.6e-6, 0.01),
        (5.0, 7.9e-5, 0.015),
        (10.0, 3.14e-4, 0.005),
    ]
    contraste_tau = []
    for d_um, tau_libro, tol in tabla_9_4:
        tau_calc = tiempo_relajacion_esfera(d_um * 1e-6, RHO_0, lam_m)
        assert abs(tau_calc - tau_libro) / tau_libro < tol, (
            f"Discrepancia en tau_rel({d_um} um): {tau_calc:.3e} vs {tau_libro:.3e}"
        )
        contraste_tau.append((d_um, tau_calc, tau_libro))

    # Extremos de tau_rel en [0,01; 20] um y ejemplos explícitos de v_t
    tau_min_050 = tiempo_relajacion_esfera(DP_MIN_UM * 1e-6, 500.0, lam_m)
    tau_min_100 = tiempo_relajacion_esfera(DP_MIN_UM * 1e-6, RHO_0, lam_m)
    tau_max_100 = tiempo_relajacion_esfera(DP_MAX_UM * 1e-6, RHO_0, lam_m)
    tau_max_265 = tiempo_relajacion_esfera(DP_MAX_UM * 1e-6, 2650.0, lam_m)

    ejemplos_vt_cmh: dict[tuple[float, float], float] = {}
    for d_um in (0.1, 1.0, 10.0, 20.0):
        for rho_g in (1.00, 2.65):
            vt_ms = velocidad_terminal_esfera(d_um * 1e-6, rho_g * 1000.0, lam_m, rho_a, incluir_empuje=True)
            ejemplos_vt_cmh[(d_um, rho_g)] = vt_ms * 3600.0 * 100.0  # cm h^-1

    # 5. Contraste con el ejemplo de p. 392 (rho_p = 1,5 g cm^-3, sin empuje en la fuente)
    ejemplo_p392 = [(0.01, 0.015), (0.1, 0.135), (1.0, 1.242)]
    contraste_p392 = []
    for dp_um, dca_libro in ejemplo_p392:
        dp_m = dp_um * 1e-6
        vt_sin = velocidad_terminal_esfera(dp_m, 1500.0, lam_m, rho_a, incluir_empuje=False)
        dca_sin = resolver_biseccion(
            lambda d: velocidad_terminal_esfera(d, RHO_0, lam_m, rho_a, incluir_empuje=False) - vt_sin,
            1e-10,
            1e-3,
        ) * 1e6
        vt_con = velocidad_terminal_esfera(dp_m, 1500.0, lam_m, rho_a, incluir_empuje=True)
        dca_con = resolver_biseccion(
            lambda d: velocidad_terminal_esfera(d, RHO_0, lam_m, rho_a, incluir_empuje=True) - vt_con,
            1e-10,
            1e-3,
        ) * 1e6
        assert abs(dca_sin - dca_libro) < 1.5e-3
        contraste_p392.append((dp_um, dca_libro, dca_sin, dca_con))

    # 6. Verificación de Re_p < 0,1 en todo [0,01; 20] um y umbral Re_p = 0,1
    dp_max_m = DP_MAX_UM * 1e-6
    rho_max = max(DENSIDADES_GCM3) * 1000.0
    vt_max = velocidad_terminal_esfera(dp_max_m, rho_max, lam_m, rho_a, incluir_empuje=True)
    re_max = reynolds_particula(dp_max_m, vt_max, rho_a)
    assert re_max < 0.1, f"Se viola Re_p < 0,1 en el extremo superior: Re_p = {re_max}"

    umbrales_re01: dict[float, float] = {}
    for rho_g in DENSIDADES_GCM3:
        rp = rho_g * 1000.0
        d_re01 = resolver_biseccion(
            lambda d, rp_local=rp: reynolds_particula(
                d,
                velocidad_terminal_esfera(d, rp_local, lam_m, rho_a, incluir_empuje=True),
                rho_a,
            )
            - 0.1,
            1e-7,
            1e-3,
        )
        umbrales_re01[rho_g] = d_re01 * 1e6

    # 7. Velocidad terminal de referencia para D_ca = 2,5 um e intersecciones D_p(rho_p)
    dca_ref_m = DCA_REF_UM * 1e-6
    vt_ref_con = velocidad_terminal_esfera(dca_ref_m, RHO_0, lam_m, rho_a, incluir_empuje=True)
    vt_ref_sin = velocidad_terminal_esfera(dca_ref_m, RHO_0, lam_m, rho_a, incluir_empuje=False)

    intersecciones_con: dict[float, float] = {}
    intersecciones_sin: dict[float, float] = {}
    for rho_g in DENSIDADES_GCM3:
        rp = rho_g * 1000.0
        dp_eq_con = resolver_biseccion(
            lambda d, rp_local=rp: velocidad_terminal_esfera(
                d, rp_local, lam_m, rho_a, incluir_empuje=True
            )
            - vt_ref_con,
            1e-9,
            1e-3,
        )
        dp_eq_sin = resolver_biseccion(
            lambda d, rp_local=rp: velocidad_terminal_esfera(
                d, rp_local, lam_m, rho_a, incluir_empuje=False
            )
            - vt_ref_sin,
            1e-9,
            1e-3,
        )
        intersecciones_con[rho_g] = dp_eq_con * 1e6
        intersecciones_sin[rho_g] = dp_eq_sin * 1e6

    return {
        "lam_um": lam_um,
        "kn_02um": knudsen(0.2e-6, lam_m),
        "re_max": re_max,
        "umbrales_re01": umbrales_re01,
        "vt_ref_con_ms": vt_ref_con,
        "vt_ref_con_mh": vt_ref_con * 3600.0,
        "vt_ref_sin_ms": vt_ref_sin,
        "vt_ref_sin_mh": vt_ref_sin * 3600.0,
        "intersecciones_con": intersecciones_con,
        "intersecciones_sin": intersecciones_sin,
        "contraste_cc": contraste_cc,
        "contraste_tau": contraste_tau,
        "contraste_p392": contraste_p392,
        "tau_extremos": (tau_min_050, tau_min_100, tau_max_100, tau_max_265),
        "ejemplos_vt_cmh": ejemplos_vt_cmh,
    }


def construir_tex(lam_m: float, rho_a: float, datos: dict[str, object]) -> str:
    """Construye el documento standalone XeLaTeX/TikZ para la Figura 2.5."""
    x_min = math.log10(DP_MIN_UM)   # -2.0
    x_max = math.log10(DP_MAX_UM)   # ~1.30103
    y_min = -8.0                    # 10^-8 m s^-1
    y_max = -1.0                    # 10^-1 m s^-1

    # Escalas geométricas de la caja: ancho ~11,88 cm, alto ~8,05 cm
    sx = 3.60
    sy = 1.15

    # Malla logarítmica suave para las curvas (220 puntos)
    n_pts = 220
    xs_log = [x_min + (x_max - x_min) * i / (n_pts - 1) for i in range(n_pts)]

    estilos = {
        2.65: (
            "cMineral",
            "dash pattern=on 6pt off 2.2pt on 1.3pt off 2.2pt",
            "1.00pt",
            r"$\varrho_{\text{p}} = 2{,}65\text{ g}\,\text{cm}^{-3}$ (mineral tipo sílice)",
        ),
        1.50: (
            "cMezcla",
            "dash pattern=on 4.8pt off 2.4pt",
            "1.00pt",
            r"$\varrho_{\text{p}} = 1{,}50\text{ g}\,\text{cm}^{-3}$ (mezcla multicomponente)",
        ),
        1.00: (
            "black",
            "solid",
            "1.20pt",
            r"$\varrho_{\text{p}} = \varrho_0 = 1{,}00\text{ g}\,\text{cm}^{-3}$ (referencia aerodinámica)",
        ),
        0.50: (
            "cPorosa",
            "dash pattern=on 1.6pt off 1.8pt",
            "1.05pt",
            r"$\varrho_{\text{p}} = 0{,}50\text{ g}\,\text{cm}^{-3}$ (esfera de baja densidad efectiva)",
        ),
    }

    lineas_curvas: list[str] = []
    for rho_g in (2.65, 1.50, 1.00, 0.50):
        color, patron, grosor, _ = estilos[rho_g]
        rp = rho_g * 1000.0
        coords = []
        for x_val in xs_log:
            dp_m = (10.0 ** x_val) * 1e-6
            vt = velocidad_terminal_esfera(dp_m, rp, lam_m, rho_a, incluir_empuje=True)
            y_val = math.log10(vt)
            coords.append(f"({x_val:.5f},{y_val:.5f})")
        ruta = " -- ".join(coords)
        lineas_curvas.append(
            f"    \\draw[{color}, {patron}, line width={grosor}, line join=round] {ruta};"
        )

    # Rejilla principal y marcas menores logarítmicas
    rejilla_vertical: list[str] = []
    marcas_x_menores: list[str] = []
    for dec in (-2, -1, 0, 1):
        for mult in range(2, 10):
            val_um = mult * (10.0 ** dec)
            if DP_MIN_UM < val_um < DP_MAX_UM:
                xv = math.log10(val_um)
                marcas_x_menores.append(
                    f"    \\draw[black, line width=0.35pt] ({xv:.5f},{y_min:.3f}) -- ++(0, 2.3pt);"
                )
    for val_um, etiq in [(0.01, "0{,}01"), (0.1, "0{,}1"), (1.0, "1"), (10.0, "10"), (20.0, "20")]:
        xv = math.log10(val_um)
        if DP_MIN_UM < val_um < DP_MAX_UM:
            rejilla_vertical.append(
                f"    \\draw[black!12, line width=0.30pt] ({xv:.5f},{y_min:.3f}) -- ({xv:.5f},{y_max:.3f});"
            )
            rejilla_vertical.append(
                f"    \\draw[black, line width=0.50pt] ({xv:.5f},{y_min:.3f}) -- ++(0, 4.0pt);"
            )
        rejilla_vertical.append(
            f"    \\node[below, font=\\footnotesize] at ({xv:.5f}, {y_min - 0.08:.4f}) {{${etiq}$}};"
        )

    rejilla_horizontal: list[str] = []
    marcas_y_menores: list[str] = []
    for exp_y in range(-8, 0):
        if exp_y > -8:
            rejilla_horizontal.append(
                f"    \\draw[black!12, line width=0.30pt] ({x_min:.5f},{exp_y:.1f}) -- ({x_max:.5f},{exp_y:.1f});"
            )
            rejilla_horizontal.append(
                f"    \\draw[black, line width=0.50pt] ({x_min:.5f},{exp_y:.1f}) -- ++(4.0pt, 0);"
            )
        for mult in (2, 5):
            yv = exp_y + math.log10(mult)
            if y_min < yv < y_max:
                marcas_y_menores.append(
                    f"    \\draw[black, line width=0.35pt] ({x_min:.5f},{yv:.5f}) -- ++(2.3pt, 0);"
                )
    for exp_y in range(-8, 0):
        rejilla_horizontal.append(
            f"    \\node[left, font=\\footnotesize] at ({x_min - 0.035:.4f},{exp_y:.1f}) {{$10^{{{exp_y}}}$}};"
        )

    # Eje derecho equivalente en m h^-1 (v_mh = 3600 * v_ms => y = log10(v_mh / 3600))
    marcas_derecha: list[str] = []
    for exp_mh in (-4, -3, -2, -1, 0, 1, 2):
        val_mh = 10.0 ** exp_mh
        yv = math.log10(val_mh / 3600.0)
        if y_min <= yv <= y_max:
            marcas_derecha.append(
                f"    \\draw[black, line width=0.50pt] ({x_max:.5f},{yv:.5f}) -- ++(-4.0pt, 0);"
            )
            etiq_mh = (
                "1" if exp_mh == 0 else ("10" if exp_mh == 1 else ("100" if exp_mh == 2 else f"10^{{{exp_mh}}}"))
            )
            marcas_derecha.append(
                f"    \\node[right, font=\\footnotesize] at ({x_max + 0.035:.4f},{yv:.5f}) {{${etiq_mh}$}};"
            )

    # Escala superior exacta de Kn = 2 * lambda / D_p (orientativa, sin fronteras abruptas)
    lam_um = float(datos["lam_um"])
    marcas_kn: list[str] = []
    for kn_val, etiq_kn in [(10.0, "10"), (1.0, "1"), (0.1, "0{,}1"), (0.01, "0{,}01")]:
        dp_kn_um = 2.0 * lam_um / kn_val
        if DP_MIN_UM <= dp_kn_um <= DP_MAX_UM:
            x_kn = math.log10(dp_kn_um)
            marcas_kn.append(
                f"    \\draw[black, line width=0.50pt] ({x_kn:.5f},{y_max:.3f}) -- ++(0, -4.0pt);"
            )
            marcas_kn.append(
                f"    \\node[above, font=\\footnotesize] at ({x_kn:.5f},{y_max + 0.06:.4f}) {{${etiq_kn}$}};"
            )

    # Línea horizontal D_ca = 2,5 um e intersecciones calculadas numéricamente
    vt_ref_ms = float(datos["vt_ref_con_ms"])
    vt_ref_mh = float(datos["vt_ref_con_mh"])
    y_ref = math.log10(vt_ref_ms)
    intersecciones = dict(datos["intersecciones_con"])

    nodos_interseccion: list[str] = []
    desplazamientos_etiq = {
        2.65: ("above left", -0.05, 0.16),
        1.50: ("above left", -0.02, 0.36),
        1.00: ("below right", 0.03, -0.18),
        0.50: ("below right", 0.04, -0.14),
    }
    for rho_g in (2.65, 1.50, 1.00, 0.50):
        color, _, _, _ = estilos[rho_g]
        dp_eq = intersecciones[rho_g]
        x_eq = math.log10(dp_eq)
        nodos_interseccion.append(
            f"    \\draw[black!55, dash pattern=on 1.7pt off 1.5pt, line width=0.55pt] ({x_eq:.5f},{y_min:.3f}) -- ({x_eq:.5f},{y_ref:.5f});"
        )
        nodos_interseccion.append(
            f"    \\filldraw[fill={color}, draw=white, line width=0.50pt] ({x_eq:.5f},{y_ref:.5f}) circle (2.0pt);"
        )

    x_265 = math.log10(intersecciones[2.65])
    x_150 = math.log10(intersecciones[1.50])
    x_100 = math.log10(intersecciones[1.00])
    x_050 = math.log10(intersecciones[0.50])

    s_265 = fmt_es(intersecciones[2.65], 3)
    s_150 = fmt_es(intersecciones[1.50], 3)
    s_100 = fmt_es(intersecciones[1.00], 3)
    s_050 = fmt_es(intersecciones[0.50], 3)
    s_vmh = fmt_es(vt_ref_mh, 3)

    # Leyenda integrada en esquina superior izquierda (zona libre del diagrama log-log)
    leyenda_items: list[str] = []
    y_leg_base = -1.48
    for idx, rho_g in enumerate((2.65, 1.50, 1.00, 0.50)):
        color, patron, grosor, texto_leg = estilos[rho_g]
        yl = y_leg_base - idx * 0.38
        leyenda_items.append(
            f"    \\draw[{color}, {patron}, line width={grosor}] (-1.86,{yl:.3f}) -- (-1.54,{yl:.3f});"
        )
        leyenda_items.append(
            f"    \\node[right, font=\\scriptsize] at (-1.50,{yl:.3f}) {{{texto_leg}}};"
        )

    x_mid = 0.5 * (x_min + x_max)
    y_mid = 0.5 * (y_min + y_max)

    return rf"""\documentclass[border=5pt]{{standalone}}
\usepackage{{fontspec}}
\usepackage{{amsmath}}
\usepackage{{tikz}}
\definecolor{{cMineral}}{{HTML}}{{8C3B2B}}
\definecolor{{cMezcla}}{{HTML}}{{1F5A8A}}
\definecolor{{cPorosa}}{{HTML}}{{4D6B53}}
\begin{{document}}
\begin{{tikzpicture}}[x={sx}cm, y={sy}cm]
  % Rejilla tenue
{chr(10).join(rejilla_vertical)}
{chr(10).join(rejilla_horizontal)}
{chr(10).join(marcas_x_menores)}
{chr(10).join(marcas_y_menores)}
{chr(10).join(marcas_derecha)}
{chr(10).join(marcas_kn)}

  % Línea horizontal de equivalencia aerodinámica D_ca = 2,5 um
  \draw[black!70, dash pattern=on 3.2pt off 2.0pt, line width=0.70pt] ({x_min:.5f},{y_ref:.5f}) -- ({x_max:.5f},{y_ref:.5f});
  \node[above right, font=\footnotesize, fill=white, fill opacity=0.92, text opacity=1, inner sep=1.5pt]
    at ({x_min + 0.05:.4f},{y_ref + 0.07:.4f})
    {{$v_{{\text{{t}}}}(D_{{\text{{ca}}}} = 2{{,}}5\,\mu\text{{m}}) \approx {s_vmh}\text{{ m}}\,\text{{h}}^{{-1}}$}};

  % Curvas de velocidad terminal para esferas (chi = 1)
{chr(10).join(lineas_curvas)}

  % Puntos de igual velocidad terminal (D_ca = 2,5 um) y diámetros geométricos equivalentes
{chr(10).join(nodos_interseccion)}

  % Rótulos no solapados de las intersecciones equivalentes a D_ca = 2,5 um
  \draw[cMineral, line width=0.45pt] ({x_265:.5f},{y_ref:.5f}) -- ++(-0.19, 0.40)
    node[left, font=\footnotesize, fill=white, fill opacity=0.92, text opacity=1, inner sep=1.2pt] {{${s_265}\,\mu\text{{m}}$}};
  \draw[cMezcla, line width=0.45pt] ({x_150:.5f},{y_ref:.5f}) -- ++(-0.03, 0.36)
    node[above, font=\footnotesize, fill=white, fill opacity=0.92, text opacity=1, inner sep=1.2pt] {{${s_150}\,\mu\text{{m}}$}};
  \draw[black, line width=0.45pt] ({x_100:.5f},{y_ref:.5f}) -- ++(0.08, -0.76)
    node[right, font=\footnotesize, fill=white, fill opacity=0.92, text opacity=1, inner sep=1.2pt] {{${s_100}\,\mu\text{{m}}$}};
  \draw[cPorosa, line width=0.45pt] ({x_050:.5f},{y_ref:.5f}) -- ++(0.15, -0.36)
    node[right, font=\footnotesize, fill=white, fill opacity=0.92, text opacity=1, inner sep=1.2pt] {{${s_050}\,\mu\text{{m}}$}};

  % Referencias orientativas de pendiente y régimen de Knudsen (sin fronteras rígidas)
  \node[font=\scriptsize, black!75, fill=white, fill opacity=0.88, text opacity=1, inner sep=1.2pt]
    at (-1.46, -7.68) {{$\mathrm{{Kn}} \gg 1$: $v_{{\text{{t}}}} \propto D_{{\text{{p}}}}$}};
  \node[font=\scriptsize, black!75, fill=white, fill opacity=0.88, text opacity=1, inner sep=1.2pt]
    at (-0.70, -7.68) {{$\mathrm{{Kn}} \sim 1$ (transición)}};
  \node[font=\scriptsize, black!75, fill=white, fill opacity=0.88, text opacity=1, inner sep=1.2pt]
    at (0.50, -7.68) {{$\mathrm{{Kn}} \ll 1$: $v_{{\text{{t}}}} \propto D_{{\text{{p}}}}^2$}};

  % Recuadro de leyenda
  \filldraw[fill=white, fill opacity=0.94, draw=black!35, line width=0.4pt]
    (-1.92, -2.84) rectangle (0.36, -1.20);
{chr(10).join(leyenda_items)}

  % Marco principal
  \draw[black, line width=0.60pt] ({x_min:.5f},{y_min:.3f}) rectangle ({x_max:.5f},{y_max:.3f});

  % Títulos de los ejes
  \node[below, font=\small] at ({x_mid:.4f}, {y_min - 0.56:.4f})
    {{Diámetro geométrico de partícula esférica, $D_{{\text{{p}}}}$ ($\mu\text{{m}}$)}};
  \node[above, font=\small] at ({x_mid:.4f}, {y_max + 0.46:.4f})
    {{Número de Knudsen de referencia, $\mathrm{{Kn}} = 2\lambda / D_{{\text{{p}}}}$ ($T = 298\text{{ K}}$, $p = 101\,325\text{{ Pa}}$)}};
  \node[rotate=90, anchor=south, font=\small] at ({x_min - 0.34:.4f}, {y_mid:.4f})
    {{Velocidad terminal de sedimentación, $v_{{\text{{t}}}}$ ($\text{{m}}\,\text{{s}}^{{-1}}$)}};
  \node[rotate=90, anchor=north, font=\small] at ({x_max + 0.34:.4f}, {y_mid:.4f})
    {{Velocidad equivalente ($\text{{m}}\,\text{{h}}^{{-1}}$)}};
\end{{tikzpicture}}
\end{{document}}
"""


def main() -> None:
    if shutil.which("xelatex") is None:
        raise RuntimeError("No se encontró 'xelatex' en el PATH.")

    raiz_repo = Path(__file__).resolve().parents[1]
    ruta_salida = raiz_repo / "figuras" / "fig_02_velocidad_sedimentacion.pdf"
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    rho_a = densidad_aire(T_REF, P_REF)
    lam_m = recorrido_libre_medio_aire(T_REF, P_REF, MU_AIRE)
    datos = ejecutar_verificaciones(lam_m, rho_a)
    tex_src = construir_tex(lam_m, rho_a, datos)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir)
        tex_file = tmp_path / "fig_02_velocidad_sedimentacion.tex"
        tex_file.write_text(tex_src, encoding="utf-8")

        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_file.name],
            cwd=tmp_path,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        shutil.copy2(tmp_path / "fig_02_velocidad_sedimentacion.pdf", ruta_salida)

    print(f"Figura generada en: {ruta_salida}")
    print(f"Condiciones de referencia: T = {T_REF:.1f} K, p = {P_REF:.0f} Pa, mu = {MU_AIRE:.2e} Pa s")
    print(f"rho_a = {rho_a:.6f} kg m^-3 | lambda = {datos['lam_um']:.7f} um | Kn(0,2 um) = {datos['kn_02um']:.4f}")
    print(f"Re_p máximo en [0,01; 20] um (20 um, 2,65 g cm^-3) = {datos['re_max']:.6f} (< 0,1)")
    print("Diámetros umbral Re_p = 0,1 (con empuje):")
    for rho_g, d_um in datos["umbrales_re01"].items():
        print(f"  rho_p = {rho_g:4.2f} g cm^-3 -> D_p(Re_p = 0,1) = {d_um:.4f} um")
    print(
        f"v_t(D_ca = 2,5 um, rho_0 = 1 g cm^-3): "
        f"con empuje = {datos['vt_ref_con_ms']:.6e} m s^-1 ({datos['vt_ref_con_mh']:.5f} m h^-1) | "
        f"sin empuje = {datos['vt_ref_sin_ms']:.6e} m s^-1 ({datos['vt_ref_sin_mh']:.5f} m h^-1)"
    )
    print("Diámetros geométricos equivalentes a D_ca = 2,5 um:")
    for rho_g in DENSIDADES_GCM3:
        d_con = datos["intersecciones_con"][rho_g]
        d_sin = datos["intersecciones_sin"][rho_g]
        print(f"  rho_p = {rho_g:4.2f} g cm^-3 -> con empuje: {d_con:.4f} um | sin empuje: {d_sin:.4f} um")
    print("Contraste con ejemplo de Seinfeld y Pandis (p. 392, rho_p = 1,5 g cm^-3):")
    for dp_um, dca_lib, dca_sin, dca_con in datos["contraste_p392"]:
        print(
            f"  D_p = {dp_um:5.2f} um -> libro: {dca_lib:.3f} um | "
            f"sin empuje: {dca_sin:.4f} um | con empuje: {dca_con:.4f} um"
        )
    t_min05, t_min10, t_max10, t_max265 = datos["tau_extremos"]
    print(
        f"Extremos de tau_rel en [0,01; 20] um: "
        f"0,01 um -> {t_min05:.3e} s (0,50 g cm^-3), {t_min10:.3e} s (1,00 g cm^-3) | "
        f"20 um -> {t_max10:.3e} s (1,00 g cm^-3), {t_max265:.3e} s (2,65 g cm^-3)"
    )
    print("Ejemplos explícitos de v_t (con empuje):")
    for (d_um, rho_g), v_cmh in datos["ejemplos_vt_cmh"].items():
        print(f"  D_p = {d_um:5.1f} um, rho_p = {rho_g:4.2f} g cm^-3 -> v_t = {v_cmh:.3f} cm h^-1 ({v_cmh/100.0:.4f} m h^-1)")


if __name__ == "__main__":
    main()
