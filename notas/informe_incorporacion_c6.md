# Incorporación oficial de C6

Se incorporó C6 como §2.5.3 desde el expediente aprobado en `c5b6ced82c01d371160a78a051201404a37d0159`, sobre el manuscrito `edff96613f5bcc4e854e66324a6d36a25d889443`. La confrontación de ChatGPT concluyó favorablemente y quedaron resueltos H‑01–H‑05. Se verificaron las 25 entradas del manifiesto consolidado y las 20 del expediente original. Se adoptó íntegramente la composición aprobada y se comprobó por bytes la coincidencia del LaTeX, las nueve entradas bibliográficas anexadas, la figura y su generador. La figura se regeneró en un directorio temporal y el resultado coincidió byte a byte.

| Elemento | Verificación |
|---|---|
| PDF oficial | 159 páginas |
| §2.5.3 | Páginas impresas 141–149 / PDF 142–150 |
| Ecuaciones | (2.197)–(2.208) |
| Figura 2.26 | Página impresa 145 / PDF 146 |
| Referencias [50]–[58] | Página impresa 158 / PDF 159 |
| SHA-256 del PDF oficial | `a6e9402f71aaa106fa250340be96b40f9ec878ae8ea1c39dbfec2f74a08534bb` |
| SHA-256 de la prueba aprobada | `2a0ed2a6a7657b59d6eef9b80d9b1e7b4f29c96e779bd5c946658a55ed934861` |
| SHA-256 de la figura | `f0b0e347a893c9675ae28ed0a74929ccf857e9bdd2963423b106b59b6d061ba1` |
| SHA-256 del generador | `cd223a38f73bebf27ecc98732cad80dbf5edc151f2a01f01c1081815814a74ef` |

La compilación completa con XeLaTeX, Biber y latexmk resolvió todas las citas y referencias cruzadas. Persisten los avisos de inicio de Biber 2.17 en Config.pm (líneas 228 y 307) y el aviso de destino @page.1 de xdvipdfmx, todos preexistentes. No se detectaron avisos nuevos ni desbordamientos.

El cotejo con la base verifica las **234 etiquetas precedentes**, las fuentes LaTeX, tablas, figuras y las referencias previas. Los rasters de las páginas PDF 3–141 coinciden con la base. La página PDF 142 compartida conserva el cuerpo completo de C5 hasta su última fila impresa. Se revisaron visualmente las nueve páginas de C6 y la de bibliografía nueva.

El texto completo extraído con `pdftotext -layout` coincide con el de la prueba aprobada. Las **159 páginas** coinciden píxel a píxel a 55 ppp. La nueva compilación registra otra fecha de creación y una diferencia de ocho bytes de tamaño (1 357 348 frente a 1 357 340). No se detectaron diferencias de contenido, paginación ni composición visual.

La validación externa integral queda diferida. El traspaso hacia C7 consta en `IA/CONTINUIDAD_ORQUESTADOR_TRAS_C6.md` del repositorio de investigación. Allí se recuperan A9, A10, el resultado de valor de la información y las fuentes locales, con la investigación integral de C7 pendiente de inicio.
