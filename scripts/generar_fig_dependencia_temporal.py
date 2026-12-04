#!/usr/bin/env python3
"""Genera la Figura 2.16 con dos ejemplos de dependencia temporal."""
import argparse
from fractions import Fraction
from io import BytesIO
from pathlib import Path
import os
from tempfile import TemporaryDirectory

OUTPUT = Path(__file__).resolve().parents[1] / "figuras/fig_02_dependencia_temporal.pdf"


def normalized_overlap(length, stride, lag):
    """Correlación por coincidencia de índices entre ventanas de ruido blanco."""
    return Fraction(max(0, length - stride * abs(lag)), length)


def phase_covariance(first, second):
    """Covarianza residual con un mismo signo estandarizado por cada par."""
    return int(first // 2 == second // 2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF vectorial de salida")
    args = parser.parse_args()

    with TemporaryDirectory(prefix="tesis-mpl-") as cache:
        os.environ['MPLCONFIGDIR'] = cache
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from matplotlib.colors import ListedColormap
        from matplotlib.patches import Rectangle

        plt.rcParams.update({'font.size':11, 'axes.spines.top':False,
                             'axes.spines.right':False, 'pdf.fonttype':42})
        fig, (lag, phase) = plt.subplots(1,2,figsize=(9.4,4.2))
        fig.subplots_adjust(left=.09,right=.94,bottom=.16,top=.88,wspace=.38)
        h = list(range(6))
        colors = ('#28486a','#a74724','#255f49')
        for stride, marker, color, size in zip((1,2,5),('o','s','^'),colors,(5,8,10)):
            rho = [float(normalized_overlap(5,stride,j)) for j in h]
            lag.plot(h,rho,marker=marker,markersize=size,linestyle='none',
                     color=color,markerfacecolor='none',markeredgewidth=1.4,label=f'$d={stride}$')
        lag.axhline(0,color='0.5',linewidth=.7,zorder=0)
        lag.set(xlabel='Desfase $k$ entre registros',ylabel=r'Autocorrelación $\rho_W(k)$',
                title=r'(a) Ventanas de $M=5$ muestras',xticks=h,ylim=(-.08,1.10))
        lag.legend(title='Avance',frameon=False)
        indices = range(8)
        data = [[phase_covariance(s,t) for t in indices] for s in indices]
        edges = [i-.5 for i in range(9)]
        mesh = phase.pcolormesh(edges,edges,data,cmap=ListedColormap(['#f6f6f4','#345673']),
                                vmin=0,vmax=1,edgecolors='#d3d3d1',linewidth=.6)
        for s,t in ((1,0),(2,1)):
            phase.add_patch(Rectangle((t-.5,s-.5),1,1,fill=False,
                                      edgecolor='#c15b29',linewidth=1.9))
        phase.set(aspect='equal',xlabel='Segundo índice $t$',ylabel='Primer índice $s$',
                  title='(b) Covarianza tras estandarizar',xticks=list(indices),yticks=list(indices))
        phase.invert_yaxis()
        bar = fig.colorbar(mesh,ax=phase,ticks=[0,1],shrink=.8,pad=.04)
        bar.set_label(r'$K_Z(s,t)$')
        def pdf_bytes():
            output = BytesIO()
            fig.savefig(output,format='pdf',metadata={'CreationDate':None,'ModDate':None,
                        'Creator':'Investigación C1 · Unidad 02'})
            return output.getvalue()
        pdf = pdf_bytes()
        assert pdf == pdf_bytes()
        args.output.write_bytes(pdf)
        plt.close(fig)


if __name__ == '__main__':
    main()
