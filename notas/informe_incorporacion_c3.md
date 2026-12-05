# Informe de incorporación de C3

**5 de diciembre de 2026 · Generalización y modelos estadísticos de referencia**

El investigador aprobó la composición científica y editorial de C3 y autorizó su incorporación. La subsección 2.4.2 se incluye inmediatamente después de C2 desde un archivo LaTeX independiente. El archivo incorporado coincide byte a byte con la composición aprobada. Los dos PDF vectoriales son los originales y la bibliografía recibe una sola entrada nueva, sin duplicación. [Composición incorporada](../capitulos/02_generalizacion_modelos_referencia.tex) · [Capítulo 2](../capitulos/02_marco_teorico.tex) · [Bibliografía](../bibliografia/referencias.bib)

## Procedencia

| Repositorio y etapa | Commit |
| --- | --- |
| Manuscrito aprobado de partida, cierre de C2 | 4dcdb49e62e07000a778075a681510b00cc96296 |
| Aportes de ChatGPT a U1 y U2 | 93fae3169aaf9c8a0366e272fa40a8e4f6df1c29 |
| Investigación y composición original de C3 por Codex | 1fc548e954c5b55ea2bbb264f254df4de1341d90 |
| Validación independiente parcial por Antigravity | 525ce2dcf849cecacd56bc22237f1f5610d68286 |
| Validación independiente complementaria por DeepSeek/OpenCode | ba07935300dba0bbc44c2406e29b94d1e0039c3a |
| Consolidación aprobada de C3 | 62a5868dac046b3cf36208e7405b2c06c258d9b2 |

En el repositorio de investigación, IA/C3/CODEX/consolidacion contiene COMPOSICION_C3_FINAL.tex, REFERENCIAS_C3_FINAL.bib, la prueba aprobada, la matriz de resoluciones y el manifiesto SHA256SUMS_C3_FINAL.txt. Se verificaron las diez huellas del manifiesto y se cotejaron los insumos de incorporación con el commit aprobado. Antigravity emitió un dictamen parcial y DeepSeek un dictamen complementario. La consolidación registra la resolución de los nueve hallazgos F-01–F-09 y las tres precisiones P-01–P-03. El cotejo de esta etapa corresponde a la incorporación, compilación y preservación del manuscrito. Los expedientes originales quedaron intactos.

## Numeración y paginación

El manuscrito completo tiene **135 páginas PDF**. C3 ocupa las **pp. impresas 121–127 / PDF 122–128**. La primera página se comparte con el cierre de C2. El marco teórico ocupa las pp. impresas 4–127 / PDF 5–128, con 180 ecuaciones y 23 figuras numeradas consecutivamente.

| Elemento | Impresa | PDF |
| --- | ---: | ---: |
| Inicio de §2.4.2 | 121 | 122 |
| (2.172) Riesgo de la regla ajustada | 122 | 123 |
| (2.173) Riesgos de la media ajustada | 122 | 123 |
| (2.174) Descomposición sesgo–varianza | 123 | 124 |
| (2.175) Tamaño efectivo de la media | 123 | 124 |
| (2.176) Factor finito en AR(1) | 124 | 125 |
| Figura 2.22. Riesgo de una media ajustada y dependencia temporal | 124 | 125 |
| (2.177) Registro estacional homólogo | 125 | 126 |
| (2.178) Referencia ARX | 125 | 126 |
| (2.179) Transición discreta de la caja | 126 | 127 |
| (2.180) Promedio del estado de caja | 127 | 128 |
| Figura 2.23. Estado de una caja y observación promediada | 127 | 128 |

Hastie, Tibshirani y Friedman (2009), *The Elements of Statistical Learning*, 2.ª ed., clave hastie2009c3, se imprime como **[31]**. Las referencias [1]–[30] conservan su orden y las 192 etiquetas previas de ecuaciones y figuras conservan número y página.

## Compilación e integridad

Se compiló desde la raíz con latexmk -g -xelatex -interaction=nonstopmode -halt-on-error main.tex. XeLaTeX y Biber resolvieron las 31 referencias bibliográficas y las remisiones cruzadas. El log final carece de referencias indefinidas, errores y desbordamientos. La compilación reproduce los tres tipos de aviso preexistentes, dos de Perl en Biber/Config.pm (líneas 228 y 307) y el de xdvipdfmx por el destino @page.1 repetido.

El bloque incorporado coincide con la prueba aprobada en extracción de texto y en la comparación de píxeles a 110 ppp de sus siete páginas, tras aplicar el mismo procedimiento de extracción PDF. Se conserva la colocación aprobada de la Figura 2.23 en cabeza de la p. 127. También coinciden el texto y la rasterización de las pp. PDF 5–121 y del área que ocupa el cierre de C2 en la p. PDF 122 con el manuscrito de partida. Las fuentes LaTeX previas se preservaron. En el archivo principal del capítulo 2 solo se añadió la inclusión de C3.

| Archivo | SHA-256 |
| --- | --- |
| main.pdf | 546ffac4e1b9effa056da80f77803144855c50d168691fe9d55dbe6cd276c010 |
| fig_c3_riesgo_dependencia.pdf | 4ab38ad046d04f00f056b627af18d7077c7ed27e8ba64f2eb2600e59a7d96f56 |
| fig_c3_caja_observacion.pdf | 61c9c73eea095ed59ef276f4cdc735874a40650b7610e08ba0388e72601cf770 |

Los dos PDF carecen de imágenes rasterizadas embebidas. El generador reproducible permanece en IA/C3/CODEX/scripts/generar_figuras_c3.py del repositorio de investigación, identificado por el manifiesto de la consolidación. [Figura 2.22](../figuras/fig_c3_riesgo_dependencia.pdf) · [Figura 2.23](../figuras/fig_c3_caja_observacion.pdf)

## Estado de la entrega

Archivos nuevos del manuscrito y su seguimiento:

- capitulos/02_generalizacion_modelos_referencia.tex
- figuras/fig_c3_riesgo_dependencia.pdf
- figuras/fig_c3_caja_observacion.pdf
- notas/informe_incorporacion_c3.md

Archivos existentes actualizados:

- capitulos/02_marco_teorico.tex
- bibliografia/referencias.bib
- ESTADO_TESIS.md

main.pdf se regeneró localmente y permanece ignorado por Git. La rama main conserva el HEAD aprobado de partida, con la incorporación preparada en el árbol de trabajo y pendiente de autorización para commit. El repositorio de investigación permanece limpio en 62a5868dac046b3cf36208e7405b2c06c258d9b2.

C3 queda cerrado en lo científico y editorial. El punto de continuación es C4, aprendizaje supervisado y ensambles de árboles, cuando el investigador autorice su inicio. [Estado de la tesis](../ESTADO_TESIS.md)
