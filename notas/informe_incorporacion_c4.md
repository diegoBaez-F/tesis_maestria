# Informe de incorporación de C4

**5 de diciembre de 2026 · Aprendizaje supervisado sobre ventanas temporales y ensambles de árboles de decisión**

El investigador autorizó la incorporación de C4 tras la confrontación favorable de ChatGPT sobre el expediente consolidado. El bloque abre la Sección 2.5 como **§2.5.1**, en un archivo LaTeX independiente incluido después de C3. Se incorporaron la Figura 2.24 vectorial y las tres entradas nuevas del expediente. [Composición incorporada](../capitulos/02_aprendizaje_supervisado_ensambles.tex) · [Figura 2.24](../figuras/fig_c4_arbol_potenciacion.pdf) · [Bibliografía](../bibliografia/referencias.bib)

## Procedencia y precisión autorizada

| Repositorio y etapa | Commit |
| --- | --- |
| Manuscrito aprobado hasta C3 | aaa8cada0717d3e90c887af1429b3ed13ce03703 |
| Investigación y composición original de C4 | f5e33352a1bbcb8f4156ccb8b937468e9952dbc2 |
| Validación parcial de DeepSeek/OpenCode | c8a3d835096650251cbf2d0e17e99cb922e04382 |
| Consolidación confrontada y aprobada | b7af15ce101151019c1e90b74cdbf59d7a620268 |

Se verificaron las 13 entradas de SHA256SUMS_C4_FINAL.txt. La única edición científica respecto de COMPOSICION_C4_FINAL.tex, en el pasaje posterior a (2.188), precisa que la segunda derivada ordinaria de pinball respecto de la acción es cero a ambos lados del quiebre e indefinida en él. El desarrollo cuadrático local no recoge el cambio de pendiente cuando el paso cruza el quiebre. La precisión es trazable a (2.157) y H-06. El expediente histórico conserva sus huellas y recibe un registro separado de incorporación. La confrontación de ChatGPT fue favorable y no identificó errores matemáticos materiales. El trabajo de DeepSeek sigue registrado como parcial. La validación externa integral queda diferida.

## Numeración y paginación

| Elemento | Impresa | PDF |
| --- | ---: | ---: |
| Inicio de §2.5.1 y (2.181), representación | 128 | 129 |
| (2.182)–(2.183), hojas y ganancia de división | 130 | 131 |
| (2.184)–(2.186), varianzas y riesgo del bosque | 131 | 132 |
| (2.187), actualización de boosting | 132 | 133 |
| (2.188), objetivo cuadrático regularizado | 133 | 134 |
| Figura 2.24 y cierre de C4 | 134 | 135 |
| Referencias [32]–[34] | 141 | 142 |

El PDF completo tiene **142 páginas**. C4 ocupa las pp. impresas **128–134**, PDF **129–135**. El capítulo 2 termina en p. impresa 134 y conserva la secuencia de **188 ecuaciones y 24 figuras**. Se añadieron [32] Breiman, [33] Friedman y [34] Chen y Guestrin (arXiv v3 consultada). Las 31 entradas previas conservan su orden.

## Compilación e integridad

La compilación oficial mediante latexmk, XeLaTeX y Biber resuelve las 34 entradas bibliográficas y las referencias cruzadas. La última pasada carece de referencias indefinidas y desbordamientos. Persisten los tres tipos de avisos técnicos de la base, dos de Biber/Config.pm (líneas 228 y 307) y el destino @page.1 duplicado de xdvipdfmx.

Las 213 etiquetas previas conservan número y página. Las páginas PDF 3–128 coinciden en texto y raster a 96 ppp con el manuscrito anterior. El índice refleja la incorporación. Se cotejaron todas las páginas de C4 con la prueba consolidada y se revisaron visualmente las siete páginas nuevas, la figura y las entradas bibliográficas. La Figura 2.24 conserva el SHA-256 59696e7d4b490af90103b431c638541c6885a515b1199cb243f3ea07144fa143. El generador original permanece en IA/C4/CODEX/scripts/generar_figura_c4.py del repositorio de investigación, con SHA-256 76a0f25bb249bbdd38ad4148912155db951a8c45dd94680e94acabef243cb7ee.

El PDF oficial de `cluster` tiene SHA-256 `cb3c6b8757d789883cd436b7d9fff531660a35c2108c867bb70599fa5680f61d`. main.pdf es un producto de compilación local ignorado por Git, según el procedimiento seguido en C3. La incorporación versiona las fuentes, la figura y la documentación. El siguiente bloque para desarrollo científico es C5. Su eventual incorporación requiere autorización. [Estado de la tesis](../ESTADO_TESIS.md)
