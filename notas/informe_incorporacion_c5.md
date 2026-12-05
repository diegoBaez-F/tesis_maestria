# Informe de incorporación de C5

**5 de diciembre de 2026 · Aprendizaje profundo secuencial, mecanismos de atención y Transformers para series temporales**

El investigador autorizó la incorporación de C5 tras la confrontación favorable de ChatGPT sobre d516823572b003c973c231508abc801b4363dcf1. Los hallazgos H-01–H-05 se consideran resueltos. La validación externa integral queda diferida. La copia base del manuscrito es 6f2c5c047a678b625b981e951e0780e9bccc81bb. Los 15 archivos del manifiesto consolidado coincidieron con sus huellas. El bloque se añadió como §2.5.2, inmediatamente después de C4, desde el [archivo modular](../capitulos/02_aprendizaje_profundo_secuencial.tex). El texto LaTeX y la [Figura 2.25](../figuras/fig_c5_soporte_mascara.pdf) coinciden byte a byte con los insumos aprobados. Se anexaron las 15 entradas propuestas, conservando las 34 anteriores y la referencia de TFT ya incorporada en C2.

## Paginación y numeración

El PDF oficial tiene **150 páginas**. C5 ocupa las pp. impresas **135–141 / PDF 136–142**.

| Elemento | Impresa / PDF |
|---|---|
| (2.189), gradiente temporal | 135 / 136 |
| (2.190)–(2.191), gradiente compartido y LSTM | 136 / 137 |
| (2.192)–(2.193), campo receptivo y atención | 137 / 138 |
| (2.194), atención multicabeza | 138 / 139 |
| (2.195) y Figura 2.25, normalización residual y estructuras de acceso | 139 / 140 |
| (2.196), RevIN | 140 / 141 |
| TFT y cierre de C5 | 141 / 142 |
| Referencias [35]–[49] | 148–149 / 149–150 |

## Verificación

XeLaTeX y Biber mediante latexmk resolvieron las citas y referencias cruzadas, sin desbordamientos ni avisos nuevos. Persisten dos mensajes preexistentes en Biber/Config.pm y el destino @page.1 repetido del conversor xdvipdfmx. Se conservaron las 224 etiquetas previas. El cotejo con la base reproduce texto y rasters en PDF 3–135, donde están los fundamentos atmosféricos y C1–C4. En el índice se añade §2.5.2. Se inspeccionaron visualmente las siete páginas nuevas y las entradas bibliográficas. La extracción textual de todo el PDF y los rasters de C5 coinciden con la prueba consolidada aprobada. Referencias y fuente de figuras previas se conservaron.

El [PDF oficial](../main.pdf) de cluster tiene SHA-256 76195b63170d9346814619f78b665efa8dba17c9c0a46b89c5a60b4e75a36760. Permanece ignorado por Git como producto de compilación local. La incorporación versiona la fuente, la figura vectorial y la documentación. El generador de la Figura 2.25 se conserva en IA/C5/CODEX/scripts/generar_figura_c5.py del repositorio de investigación. La continuidad de C6 se archiva por separado. [Estado de la tesis](../ESTADO_TESIS.md)
