#!/usr/bin/env python3
"""Reproduce la Figura 10.4 (Seinfeld y Pandis, 2016) sin remuestrear.

Uso desde la raíz: python3 scripts/extraer_fig_higroscopicidad_seinfeld.py
    /ruta/local/Seinfeld_Pandis_Atmospheric_Chemistry_and_Physics.pdf
Requiere pdfimages (Poppler) y XeLaTeX. El libro permanece fuera del repositorio.
La figura de p. 410 impresa / p. 438 PDF es una imagen de 2338 x 1568 píxeles
incrustada a 500 ppp. Se extrae íntegra y se envuelve en un PDF independiente.
"""
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fuente', type=Path)
    args = parser.parse_args()
    fuente = args.fuente.resolve(strict=True)
    salida = Path(__file__).resolve().parents[1] / 'figuras/fig_02_higroscopicidad_seinfeld.pdf'
    with tempfile.TemporaryDirectory() as tmp:
        trabajo = Path(tmp)
        subprocess.run(['pdfimages', '-f', '438', '-l', '438', '-png', str(fuente), str(trabajo / 'original')], check=True)
        imagenes = list(trabajo.glob('original-*.png'))
        if len(imagenes) != 1:
            raise RuntimeError('Se esperaba una única imagen en la página 438 del PDF de referencia.')
        shutil.copyfile(imagenes[0], trabajo / 'imagen.png')
        (trabajo / 'figura.tex').write_text(r'''\documentclass[border=0pt]{standalone}
\usepackage{graphicx}
\begin{document}
\includegraphics[width=336.672bp]{imagen.png}
\end{document}
''', encoding='utf-8')
        subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'figura.tex'], cwd=trabajo, check=True, stdout=subprocess.DEVNULL)
        shutil.copyfile(trabajo / 'figura.pdf', salida)
    print(salida)


if __name__ == '__main__':
    main()
