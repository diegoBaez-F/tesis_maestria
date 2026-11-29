#!/usr/bin/env python3
"""Figura 2.7: corte ideal y penetración ilustrativa, sin datos de calibración.

Ejecutar desde cualquier directorio con Python 3 y XeLaTeX. Solo usa la
biblioteca estándar; escribe el PDF vectorial con ruta relativa al repositorio.
D50=2,5 um sitúa la comparación en PM2,5. k=8 se escoge únicamente para
hacer visible una transición gradual en el intervalo gráfico 0--5 um.
"""
from pathlib import Path
import math
import shutil
import subprocess
import tempfile

D50_UM = 2.5
K_GRAFICO = 8.0


def penetracion(d_um):
    return 1.0 / (1.0 + (d_um / D50_UM) ** K_GRAFICO)


def construir_tex():
    diametros = [5.0 * i / 500 for i in range(501)]
    valores = [penetracion(d) for d in diametros]
    assert math.isclose(penetracion(D50_UM), 0.5)
    assert all(0.0 <= x <= 1.0 for x in valores)
    assert all(a >= b for a, b in zip(valores, valores[1:]))
    curva = ' -- '.join(f'({d:.4f},{v:.7f})' for d, v in zip(diametros, valores))
    return r'''\documentclass[border=5pt]{standalone}
\usepackage{fontspec}
\usepackage{amsmath}
\usepackage{tikz}
\definecolor{curva}{RGB}{31,90,138}
\begin{document}
\begin{tikzpicture}[x=2.5cm,y=5.7cm]
  \foreach \y in {0.25,0.5,0.75} {\draw[black!12] (0,\y)--(5,\y);}
  \foreach \x in {1,2,3,4} {\draw[black!12] (\x,0)--(\x,1);}
  \draw[black!55,densely dotted] (2.5,0)--(2.5,1);
  \draw[black!65,densely dotted] (0,0.5)--(5,0.5);
  \draw[black!75] (0,0) rectangle (5,1);
  \draw[black,dash pattern=on 5pt off 3pt,line width=1pt] (0,1)--(2.5,1);
  \draw[black,dash pattern=on 5pt off 3pt,line width=1pt] (2.5,0)--(5,0);
  \fill[black] (2.5,1) circle[x radius=1.5pt,y radius=1.5pt];
  \draw[black,fill=white,line width=0.7pt] (2.5,0) circle[x radius=1.5pt,y radius=1.5pt];
  \draw[curva,line width=1.25pt,line join=round] ''' + curva + r''';
  \fill[curva] (2.5,0.5) circle[x radius=2.2pt,y radius=2.2pt];
  \node[right,text=curva,font=\small,fill=white,inner sep=3pt] at (2.65,0.57)
    {$\eta(D_{50})=0{,}5$};
  \foreach \x in {0,1,2,3,4,5} {
    \draw (\x,0)--++(0,3pt);
    \node[below,font=\small] at (\x,-0.015) {\x};
  }
  \foreach \y/\et in {0/0,0.25/{0{,}25},0.5/{0{,}50},0.75/{0{,}75},1/1} {
    \draw (0,\y)--++(3pt,0);
    \node[left,font=\small] at (-0.04,\y) {$\et$};
  }
  \node[below,font=\footnotesize] at (2.5,-0.065) {$D_{50}=2{,}5\,\mu\mathrm{m}$};
  \node[below,font=\small] at (2.5,-0.17)
    {Diámetro aerodinámico $D_{\mathrm{ca}}$ ($\mu\mathrm{m}$)};
  \node[rotate=90,font=\small] at (-0.48,0.5) {Fracción de penetración};
  \fill[white] (0.2,0.12) rectangle (2.13,0.34);
  \draw[black,dash pattern=on 5pt off 3pt,line width=1pt] (0.27,0.29)--(0.65,0.29);
  \node[right,font=\footnotesize] at (0.7,0.29) {Corte ideal};
  \draw[curva,line width=1.25pt] (0.27,0.19)--(0.65,0.19);
  \node[right,font=\footnotesize] at (0.7,0.19) {Curva ilustrativa ($k=8$)};
\end{tikzpicture}
\end{document}
'''


def main():
    salida = Path(__file__).resolve().parents[1] / 'figuras/fig_02_seleccion_granulometrica.pdf'
    with tempfile.TemporaryDirectory() as tmp:
        trabajo = Path(tmp)
        (trabajo / 'figura.tex').write_text(construir_tex(), encoding='utf-8')
        subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'figura.tex'], cwd=trabajo, check=True, stdout=subprocess.DEVNULL)
        shutil.copyfile(trabajo / 'figura.pdf', salida)
    print(salida)


if __name__ == '__main__':
    main()
