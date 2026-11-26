#!/usr/bin/env python3
"""Genera el esquema vectorial reproducible del balance de conservación de masa.

Construye mediante XeLaTeX + TikZ la figura `figuras/fig_02_conservacion_masa.pdf`,
representando un dominio de control atmosférico Omega(t) sobre la superficie
terrestre con la notación exacta de la ecuación (2.3) de la memoria.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path


TEX_SOURCE = r"""\documentclass[border=5pt]{standalone}
\usepackage{fontspec}
\usepackage{amsmath}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,decorations.pathreplacing}

% Paleta académica sobria con contraste diferenciable también en escala de grises
\definecolor{airbg}{RGB}{246,249,252}
\definecolor{earthbg}{RGB}{231,227,220}
\definecolor{boundcol}{RGB}{75,85,95}
\definecolor{transcol}{RGB}{34,82,122}
\definecolor{emiscol}{RGB}{148,66,30}
\definecolor{chemcol}{RGB}{48,92,68}
\definecolor{drycol}{RGB}{70,70,75}
\definecolor{wetcol}{RGB}{34,104,120}
\definecolor{vegcol}{RGB}{88,118,82}

\begin{document}
\begin{tikzpicture}[
  >=Latex,
  transarrow/.style={->, draw=transcol, line width=1.25pt},
  emisarrow/.style={->, draw=emiscol, line width=1.15pt},
  chemarrow/.style={->, draw=chemcol, line width=0.95pt},
  dryarrow/.style={->, draw=drycol, line width=1.10pt, densely dashed},
  wetarrow/.style={->, draw=wetcol, line width=1.20pt, densely dotted}
]

  % 1. Volumen atmosférico de control Omega(t)
  \fill[airbg] (0,0) rectangle (13.2,5.9);

  % Frontera permeable de aire dOmega(t) (caras laterales y superior)
  \draw[boundcol, dashed, line width=0.9pt] (0,0) -- (0,5.9) -- (13.2,5.9) -- (13.2,0);
  \node[fill=white, draw=boundcol!45, rounded corners=2pt, inner xsep=6pt, inner ysep=2pt, font=\footnotesize]
    at (6.6, 5.9) {Frontera permeable $\partial\Omega(t)$};

  % Identificación del dominio y de la masa contenida
  \node[font=\small] at (6.6, 5.18)
    {\textbf{Dominio atmosférico $\Omega(t)$} \quad $\bigl($masa contenida $Q_i(t)\bigr)$};

  % 2. Superficie terrestre y elementos mínimos de referencia física
  \fill[earthbg] (-2.10,-0.72) rectangle (15.30,0);
  \draw[black!80, line width=0.95pt] (-2.10,0) -- (15.30,0);

  % Relieve suave y vegetación mínima (fuente natural, izquierda)
  \fill[vegcol!28, draw=vegcol!85, line width=0.5pt]
    (0.80,0) .. controls (1.15,0.22) and (1.60,0.22) .. (1.95,0) -- cycle;
  \draw[black!70, line width=0.55pt] (1.25,0.14) -- (1.25,0.34);
  \fill[vegcol!45, draw=vegcol!90, line width=0.5pt] (1.25,0.50) circle (0.20);
  \draw[black!70, line width=0.55pt] (1.61,0.11) -- (1.61,0.28);
  \fill[vegcol!45, draw=vegcol!90, line width=0.5pt] (1.61,0.41) circle (0.16);

  % Silueta urbana/industrial mínima (fuente antropogénica, centro-izquierda)
  \fill[black!18, draw=black!70, line width=0.55pt] (2.62,0) rectangle (3.14,0.38);
  \fill[black!24, draw=black!70, line width=0.55pt] (3.14,0) rectangle (3.36,0.64);

  % Superficie receptora mínima (suelo, vegetación baja y lámina de agua, derecha)
  \fill[vegcol!25, draw=vegcol!80, line width=0.45pt]
    (9.22,0) .. controls (9.55,0.14) and (9.95,0.14) .. (10.27,0) -- cycle;
  \fill[wetcol!18, draw=wetcol!65, line width=0.45pt]
    (11.15,0) .. controls (11.50,-0.10) and (12.00,-0.10) .. (12.35,0) -- cycle;

  \node[font=\footnotesize, text=black!85] at (6.6, -0.38) {Superficie terrestre};

  % 3. Flujos de transporte a través de las fronteras permeables (carácter tridimensional)
  % Entrada Fi,ent (intercambio lateral y vertical/oblicuo a través de dOmega)
  \draw[transarrow] (-1.98, 3.85) .. controls (-0.88, 3.92) and (0.10, 4.05) .. (0.95, 4.18);
  \draw[transarrow] (0.45, 6.50) .. controls (0.78, 6.02) and (1.08, 5.62) .. (1.42, 5.22);
  \node[align=center, font=\small, text=transcol] at (-1.18, 4.40) {$F_{i,\mathrm{ent}}$};
  \node[align=center, font=\scriptsize, text=transcol!95] at (-1.18, 3.30)
    {Flujo de entrada\\[-1pt]por las fronteras};

  % Salida Fi,sal (intercambio lateral y vertical/oblicuo a través de dOmega)
  \draw[transarrow] (12.25, 4.18) .. controls (13.10, 4.05) and (14.08, 3.92) .. (15.18, 3.85);
  \draw[transarrow] (11.78, 5.22) .. controls (12.12, 5.62) and (12.42, 6.02) .. (12.75, 6.50);
  \node[align=center, font=\small, text=transcol] at (14.38, 4.40) {$F_{i,\mathrm{sal}}$};
  \node[align=center, font=\scriptsize, text=transcol!95] at (14.38, 3.30)
    {Flujo de salida\\[-1pt]por las fronteras};

  % 4. Emisiones directas Ei (naturales y antropogénicas)
  \draw[emisarrow] (1.41, 0.76) -- (1.41, 2.02);
  \node[font=\scriptsize, text=emiscol, fill=airbg, inner sep=1.5pt] at (1.41, 2.24) {$E_{i,\mathrm{nat}}$};

  \draw[emisarrow] (3.25, 0.76) -- (3.25, 2.02);
  \node[font=\scriptsize, text=emiscol, fill=airbg, inner sep=1.5pt] at (3.25, 2.24) {$E_{i,\mathrm{ant}}$};

  \draw[decorate, decoration={brace, amplitude=4pt}, draw=emiscol!85, line width=0.65pt]
    (0.92, 2.48) -- (3.60, 2.48);
  \node[align=center, font=\footnotesize, text=emiscol] at (2.20, 3.02)
    {\textbf{Emisiones} $E_i$\\[-1pt]{\scriptsize naturales y antropogénicas}};

  % 5. Transformaciones químicas internas Pi,q y Ri,q (módulo central aislado de contornos)
  \fill[white, draw=chemcol!80, rounded corners=4pt, line width=0.75pt]
    (4.06, 2.15) rectangle (8.60, 4.35);
  \node[font=\scriptsize, text=chemcol!95] at (6.33, 4.00)
    {\textbf{Transformación química interna}};

  % Producción química Pi,q
  \node[font=\scriptsize, text=black!80, anchor=east] at (5.68, 3.32) {Precursores};
  \draw[chemarrow] (5.78, 3.32) -- (6.90, 3.32)
    node[midway, above, font=\footnotesize, text=chemcol] {$P_{i,\mathrm{q}}$};
  \node[font=\scriptsize, text=black!85, anchor=west] at (6.98, 3.32) {$+\,Q_i$};

  % Pérdida química Ri,q
  \node[font=\scriptsize, text=black!85, anchor=east] at (5.68, 2.54) {$-\,Q_i$};
  \draw[chemarrow] (5.78, 2.54) -- (6.90, 2.54)
    node[midway, above, font=\footnotesize, text=chemcol] {$R_{i,\mathrm{q}}$};
  \node[font=\scriptsize, text=black!80, anchor=west] at (6.98, 2.54) {Productos};

  % 6. Mecanismos de deposición hacia la superficie: seca Di,s y húmeda Di,h
  % Deposición seca Di,s
  \node[align=center, font=\footnotesize, text=drycol] at (9.75, 2.86)
    {$D_{i,\mathrm{s}}$\\[-1pt]{\scriptsize Deposición seca}};
  \draw[dryarrow] (9.75, 2.38) -- (9.75, 0.16);

  % Contorno mínimo de nube/hidrometeoros para deposición húmeda Di,h
  \path[fill=wetcol!10, draw=wetcol!80, line width=0.6pt]
    (11.32, 2.48)
    .. controls (11.22, 2.68) and (11.45, 2.86) .. (11.65, 2.78)
    .. controls (11.78, 2.94) and (12.08, 2.91) .. (12.15, 2.72)
    .. controls (12.32, 2.70) and (12.32, 2.44) .. (12.12, 2.42)
    -- (11.38, 2.42)
    .. controls (11.25, 2.42) and (11.25, 2.46) .. (11.32, 2.48) -- cycle;

  \node[align=center, font=\footnotesize, text=wetcol] at (11.75, 3.30)
    {$D_{i,\mathrm{h}}$\\[-1pt]{\scriptsize Deposición húmeda}};
  \draw[wetarrow] (11.75, 2.34) -- (11.75, 0.10);
  \draw[wetcol!65, line width=0.45pt] (11.50, 1.82) -- (11.50, 1.52);
  \draw[wetcol!65, line width=0.45pt] (12.00, 1.42) -- (12.00, 1.12);

\end{tikzpicture}
\end{document}
"""


def main() -> None:
    if shutil.which("xelatex") is None:
        raise RuntimeError("No se encontró 'xelatex' en el PATH.")

    raiz_repo = Path(__file__).resolve().parents[1]
    ruta_salida = raiz_repo / "figuras" / "fig_02_conservacion_masa.pdf"
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir)
        tex_file = tmp_path / "fig_02_conservacion_masa.tex"
        tex_file.write_text(TEX_SOURCE, encoding="utf-8")

        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_file.name],
            cwd=tmp_path,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        shutil.copy2(tmp_path / "fig_02_conservacion_masa.pdf", ruta_salida)

    print(f"Figura generada en: {ruta_salida}")


if __name__ == "__main__":
    main()
