#!/usr/bin/env python3
"""Genera la figura vectorial con Python 3, NumPy, SciPy y Matplotlib.

Las ecuaciones se evalúan en SI: Pa, K, m y J por kg. La humedad se
expresa en kg de vapor por kg de aire seco, salvo la humedad relativa.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

G = 9.81               # m s^-2
RD, RV = 287.05, 461.5  # J kg^-1 K^-1
CPD, CPV = 1004., 1870. # J kg^-1 K^-1
LV = 2.5e6             # J kg^-1 de agua
EPS = RD / RV
P0, T0 = 100000., 298.15
RH = .65
GAMMA_ENV = .0075      # K m^-1
ZMAX = 4000.


def es(t):
    """Presión de saturación sobre agua líquida plana, con L_v constante."""
    return 611.2 * np.exp((LV / RV) * (1 / 273.15 - 1 / t))


def mixing_ratio(e, p):
    return EPS * e / (p - e)


def virtual(t, r):
    return t * (1 + r / EPS) / (1 + r)


def ambient_temperature(z):
    return T0 - GAMMA_ENV * z


def ambient_virtual(z, p):
    t = ambient_temperature(z)
    return virtual(t, mixing_ratio(RH * es(t), p))


def pressure_gradient(z, p):
    return -G * p / (RD * ambient_virtual(z, p))


def compute_profiles(step):
    pressure_solution = solve_ivp(
        pressure_gradient, (0, ZMAX), [P0], dense_output=True,
        rtol=1e-10, atol=1e-6, max_step=step,
    )
    assert pressure_solution.success

    def pressure(z):
        return pressure_solution.sol(z)[0]

    r0 = mixing_ratio(RH * es(T0), P0)
    kappa = (RD + r0 * RV) / (CPD + r0 * CPV)

    def dry_branch(z):
        return T0 * (pressure(z) / P0) ** kappa

    def unsaturated_rh(z):
        return (pressure(z) * r0 / (EPS + r0)) / es(dry_branch(z))

    lcl = brentq(lambda z: unsaturated_rh(z) - 1, 0, ZMAX)

    def saturated_gradient(z, temperature):
        p = pressure(z)
        # Derivada respecto a ln(p) del balance sensible en vapor diluido
        # (K): (R_d T + L_v r_s)/(c_p,d + L_v^2 r_s/(R_v T^2)).
        rs_dilute = EPS * es(temperature) / p
        slope_logp = (RD * temperature + LV * rs_dilute) / (
            CPD + LV**2 * rs_dilute / (RV * temperature**2)
        )
        return slope_logp * pressure_gradient(z, p) / p

    saturated_solution = solve_ivp(
        saturated_gradient, (lcl, ZMAX), [dry_branch(lcl)], dense_output=True,
        rtol=1e-10, atol=1e-8, max_step=step,
    )
    assert saturated_solution.success

    def saturated_branch(z):
        return saturated_solution.sol(z)[0]

    def saturated_buoyancy(z):
        p = pressure(z)
        t = saturated_branch(z)
        rs = mixing_ratio(es(t), p)
        return G * (virtual(t, rs) / ambient_virtual(z, p) - 1)

    thermal_cross = brentq(
        lambda z: saturated_branch(z) - ambient_temperature(z), lcl, ZMAX
    )
    buoyancy_cross = brentq(saturated_buoyancy, lcl, thermal_cross)
    z1 = np.linspace(0, lcl, 180)
    z2 = np.linspace(lcl, ZMAX, 320)
    td, ts = dry_branch(z1), saturated_branch(z2)
    p2 = pressure(z2)
    assert pressure(0) == P0 and dry_branch(0) == T0
    assert np.isclose(unsaturated_rh(0), RH) and np.isclose(unsaturated_rh(lcl), 1)
    assert np.all(unsaturated_rh(z1[:-1]) < 1)
    assert np.isclose(mixing_ratio(es(ts[0]), p2[0]), r0, rtol=1e-10)
    assert abs(ts[0] - td[-1]) < 1e-9
    assert np.all(np.diff(pressure(np.r_[z1[:-1], z2])) < 0)
    assert np.all(np.diff(td) < 0) and np.all(np.diff(ts) < 0)
    assert abs(saturated_branch(thermal_cross) - ambient_temperature(thermal_cross)) < 1e-8
    assert saturated_buoyancy(lcl) < 0 < saturated_buoyancy(thermal_cross)
    assert abs(saturated_buoyancy(buoyancy_cross)) < 1e-9
    assert np.all(np.diff(saturated_buoyancy(z2)) > 0)
    for z in (300., 3500.):
        p = pressure(z)
        rho = p / (RD * ambient_virtual(z, p))
        assert np.isclose((pressure(z+1) - pressure(z-1))/2, -rho*G, rtol=1e-6)
    z = (lcl + ZMAX) / 2
    assert np.isclose(
        (saturated_branch(z+1) - saturated_branch(z-1))/2,
        saturated_gradient(z, saturated_branch(z)), rtol=1e-6,
    )
    # Comprobar el balance sensible con diferencias centradas (J kg^-1 m^-1).
    heights = np.array([z - 1, z + 1])
    temperatures = saturated_branch(heights)
    pressures = pressure(heights)
    dt_dz = np.diff(temperatures)[0] / 2
    dlogp_dz = np.diff(np.log(pressures))[0] / 2
    drs_dz = np.diff(EPS * es(temperatures) / pressures)[0] / 2
    assert abs(CPD * dt_dz - RD * saturated_branch(z) * dlogp_dz + LV * drs_dz) < 1e-5
    assert abs(saturated_gradient(lcl, ts[0])) < abs(
        td[-1] * kappa * pressure_gradient(lcl, pressure(lcl)) / pressure(lcl)
    )
    return z1, z2, td, ts, (lcl, buoyancy_cross, thermal_cross)


def main():
    z1, z2, td, ts, levels = compute_profiles(40)
    _, _, _, _, refined_levels = compute_profiles(20)
    np.testing.assert_allclose(levels, refined_levels, rtol=0, atol=.02)
    lcl, buoyancy_cross, thermal_cross = levels

    matplotlib.rcParams.update({
        "font.family": "serif", "mathtext.fontset": "stix", "font.size": 10,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .75, "axes.axisbelow": True,
    })
    fig, (dry, moist) = plt.subplots(1, 2, figsize=(6.25, 3.85), layout="constrained")
    blue, brown, charcoal = "#245881", "#9a4b23", "#282828"
    for ax in (dry, moist):
        ax.set_ylabel(r"Altura $z$ (km)")
        ax.grid(color="#dedede", lw=.55)
        ax.tick_params(width=.75, length=3)
        ax.yaxis.set_major_locator(MultipleLocator(.5))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}".replace(".", ",")))

    z_dry = np.array([0., 2.])
    theta0, z0, slope = 299., 1., 4.  # K, km, K/km
    dry.plot(theta0 + slope * (z_dry - z0), z_dry, color=charcoal, lw=1.6, label="Ambiente")
    displaced = np.array([.55, 1.45])
    dry.plot([theta0, theta0], displaced, color=blue, lw=1.6, ls="--", label="Parcela seca")
    theta_env = theta0 + slope * (displaced - z0)
    assert np.all((theta0 / theta_env - 1) * (displaced - z0) < 0)
    dry.scatter([theta0], [z0], c=charcoal, s=22, zorder=4)
    for h, dy, label, xtext in ((.55, .29, r"$B>0$", 299.5), (1.45, -.29, r"$B<0$", 299.5)):
        dry.scatter([theta0], [h], facecolors="white", edgecolors=blue, s=25, zorder=4)
        dry.annotate("", (theta0, h+dy), (theta0, h),
                     arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.15})
        dry.text(xtext, h, label, va="center", color=blue)
    dry.set(xlabel=r"Temperatura potencial $\theta$ (K)", xlim=(294.5, 304), ylim=(0, 2))
    dry.set_title("(a) Parcela seca", loc="left", fontsize=11)
    dry.legend(loc="upper left", fontsize=9, frameon=False)

    moist.plot(ambient_temperature(np.r_[z1, z2]), np.r_[z1, z2]/1000,
               color=charcoal, lw=1.6, label="Ambiente")
    moist.plot(td, z1/1000, color=blue, ls="--", lw=1.7, label="No saturada")
    moist.plot(ts, z2/1000, color=brown, lw=1.7, label="Saturada")
    moist.scatter([td[-1]], [lcl/1000], color=blue, s=23, zorder=5)
    moist.annotate("LCL", (td[-1], lcl/1000), xytext=(-19, -13),
                   textcoords="offset points", fontsize=9)
    moist.scatter([ambient_temperature(thermal_cross)], [thermal_cross/1000],
                  facecolor="white", edgecolor=charcoal, marker="s", s=28, zorder=5)
    moist.scatter([np.interp(buoyancy_cross, z2, ts)], [buoyancy_cross/1000],
                  facecolor="white", edgecolor=brown, marker="D", s=24, zorder=5)
    moist.annotate(r"$T_{\rm par}=T_{\rm amb}$",
                   (ambient_temperature(thermal_cross), thermal_cross/1000),
                   xytext=(14, 6), textcoords="offset points", fontsize=9)
    moist.annotate(r"$B=0$",
                   (np.interp(buoyancy_cross, z2, ts), buoyancy_cross/1000),
                   xytext=(14, -10), textcoords="offset points", fontsize=9)
    moist.set(xlabel=r"Temperatura $T$ (K)", xlim=(266, 300), ylim=(0, 4))
    moist.set_title("(b) Ascenso con saturación", loc="left", fontsize=11)
    moist.legend(loc="upper right", fontsize=9, frameon=False)

    output = Path(__file__).resolve().parents[1] / "figuras/fig_02_estabilidad_vertical.pdf"
    fig.savefig(output, metadata={"CreationDate": None, "ModDate": None})
    print(f"LCL: {lcl:.3f} m; B=0: {buoyancy_cross:.3f} m; cruce térmico: {thermal_cross:.3f} m")
    print(output)


if __name__ == "__main__":
    main()
