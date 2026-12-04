# Informe de incorporación de C2

**Formulación matemática del pronóstico y su evaluación**

**Versión rectificada para comprobación localizada · 4 de diciembre de 2026 · cluster**

La subsección provisional 2.4.1 empieza inmediatamente después de C1, en la p. impresa 103 / PDF 104, y termina en la p. impresa 121 / PDF 122. C1 comparte la primera página. El capítulo 2 ocupa las pp. impresas 4–121 / PDF 5–122. El [manuscrito compilado](../main.pdf) tiene 129 páginas PDF. Se mantuvo la agrupación conceptual C1–C3, C4–C6 y C7. La validación independiente de C2 sigue diferida, complementaria y no bloqueante.

La revisión siguió la propuesta rectora, la arquitectura, la matriz y la composición aprobadas en [/home/dbaez/investigacion_tesis/IA/C2/CODEX/composicion/](/home/dbaez/investigacion_tesis/IA/C2/CODEX/composicion/). En la composición de Codex se corrigió únicamente el localizador de D-EQ-14 a **U04, línea 213 (CE40)**. La formulación original del caso se conservó en [U04](/home/dbaez/investigacion_tesis/IA/C2/CODEX/U04/INVESTIGACION_C2_U04.md:213).

## Ecuaciones y continuidad científica

El texto se desarrolla en cuatro movimientos continuos. A construye la información operativa, B define el objetivo y la ley al corte, C especifica pérdidas y decisiones y D evalúa las leyes emitidas. Se recurrió a C1 para el registro y el promedio por caudal, el núcleo regular, la torre, la extracción y la descomposición cuadrática. Se numeraron las expresiones que fijan definiciones o sostienen referencias posteriores.

| Ecuación | Impresa / PDF | Función |
| --- | --- | --- |
| [2.144](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L12) | 103 / 104 | Objetivo, índice y antelación |
| [2.145](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L37) | 104 / 105 | Mensajes marcados e información al corte |
| [2.146](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L49) | 105 / 106 | Composición de la regla medible |
| [2.147](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L72) | 107 / 108 | Ley del promedio físico trasladada al corte |
| [2.148](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L86) | 107 / 108 | Condición general de reconstrucción |
| [2.149](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L96) | 108 / 109 | Duración etiquetada y recuento |
| [2.150](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L104) | 108 / 109 | Núcleo imagen |
| [2.151](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L127) | 110 / 111 | Retransformación logarítmica |
| [2.152](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L139) | 110 / 111 | Conjunto y selección cuantílica transformados |
| [2.153](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L150) | 111 / 112 | Torre para la media del estado |
| [2.154](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L158) | 111 / 112 | Propagación de la ley al corte |
| [2.155](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L171) | 112 / 113 | Riesgos condicionado y poblacional |
| [2.156](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L184) | 112 / 113 | Cuadrado completado y exceso esperado |
| [2.157](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L201) | 113 / 114 | Pérdida cuantílica y derivadas laterales |
| [2.158](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L209) | 113 / 114 | Selecciones inferior y superior |
| [2.159](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L219) | 114 / 115 | Umbral de alerta |
| [2.160](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L231) | 114 / 115 | Aleatorización en el empate |
| [2.161](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L241) | 115 / 116 | Riesgo separable por horizontes |
| [2.162](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L267) | 115 / 116 | Riesgo, entropía y exceso de una puntuación |
| [2.163](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L275) | 116 / 117 | Integración de partes positiva y negativa |
| [2.164](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L284) | 117 / 118 | Riesgo de Brier |
| [2.165](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L296) | 117 / 118 | Definición de KL por cociente |
| [2.166](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L308) | 118 / 119 | KL como exceso en clase regular |
| [2.167](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L321) | 118 / 119 | CRPS por umbrales |
| [2.168](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L334) | 119 / 120 | CRPS por distancias y cuantiles |
| [2.169](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L351) | 119 / 120 | Riesgo y auto-riesgo de CRPS |
| [2.170](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L364) | 120 / 121 | CRPS de la ley empírica y estimador insesgado |
| [2.171](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L374) | 121 / 122 | Exceso sobre horizontes activos |

## Figuras y reproducibilidad

| Figura y especificación | Impresa / PDF | Archivos | Control analítico |
| --- | --- | --- | --- |
| 2.18, FIG-A1 | 104 / 105 | [PDF](../figuras/fig_02_relojes_pronostico.pdf), [generador](../scripts/generar_fig_relojes_pronostico.py) | Antelaciones 60/120 y 55/115 min |
| 2.19, FIG-B1 | 109 / 110 | [PDF](../figuras/fig_02_marginales_acoplamientos.pdf), [generador](../scripts/generar_fig_marginales_acoplamientos.py) | Excedencias 1/2, 3/4 y 1 bajo las mismas marginales |
| 2.20, FIG-C1 | 116 / 117 | [PDF](../figuras/fig_02_perdidas_decisiones.pdf), [generador](../scripts/generar_fig_perdidas_decisiones.py) | Recorte de 3 a 2 con riesgo 5/4, frente a 1/4 sin restricción |
| 2.21, FIG-D1 | 120 / 121 | [PDF](../figuras/fig_02_representaciones_crps.pdf), [generador](../scripts/generar_fig_representaciones_crps.py) | Áreas 1/4 y 3/4, frente a distancia vertical integrada 3/2 en y=3 |

El investigador aprobó conservar las cuatro figuras. A permite leer dos cronologías, B compara acoplamientos, C distingue pérdidas y restricciones, y D muestra por separado los escalones y los dos integrandos. Los cuatro PDF y generadores conservan sus huellas.

Los generadores son autocontenidos. En el clúster se usó Python 3.10 con Matplotlib 3.5.1 y NumPy 1.21.5 del sistema. Se invocó con **python3 -s** para excluir un Matplotlib de usuario incompatible con el NumPy disponible. Desde la raíz del repositorio, el comando para cada figura es **python3 -s scripts/generar_fig_…​.py**. Cada script admite **--output**. Las regeneraciones en otro directorio coincidieron byte a byte. Los cuatro PDF son vectoriales y carecen de imágenes rasterizadas embebidas.

- [FIG-A1 PDF](../figuras/fig_02_relojes_pronostico.pdf) · SHA-256 d80293217f50b7ab9f4d60ea3190bf071c5f0e4d248cc437b7364067efa5c0fc. [Generador](../scripts/generar_fig_relojes_pronostico.py) · SHA-256 0a544b83f9cfcdaa26601a98b8c9144b1dcf5525f1cf647aa7133616fb8ed486.
- [FIG-B1 PDF](../figuras/fig_02_marginales_acoplamientos.pdf) · SHA-256 32d7584b0a6ce10dd5c82f2c63933db586e5c33aad5ea8b7774cc7b0793a9567. [Generador](../scripts/generar_fig_marginales_acoplamientos.py) · SHA-256 b280e906d92521216c780d6ccdc5fcb9c6a0f1a54cdb0cf9aae4602322baa3de.
- [FIG-C1 PDF](../figuras/fig_02_perdidas_decisiones.pdf) · SHA-256 2e0dd50206f4e480edef26ea2826f6422862990d3216d7950c4e0b8dd310c1c4. [Generador](../scripts/generar_fig_perdidas_decisiones.py) · SHA-256 2ab9dfb6668e4ec4201889276580aa9aae2ed6e5452ab74a2a416b900e8beeb1.
- [FIG-D1 PDF](../figuras/fig_02_representaciones_crps.pdf) · SHA-256 c14ccdfd51411b76a8a830f0132bf28ed2160fc6bb61dfd51f9f65f3720f782f. [Generador](../scripts/generar_fig_representaciones_crps.py) · SHA-256 c9aac29402c73f6ebe75ebd6bafcdefa05d51b8b861f856a6ddb52a0a8fffcd9.

## Bibliografía incorporada y reutilizada

| Referencia nueva | Pasajes y uso |
| --- | --- |
| [27] Lim et al., arXiv:1912.09363v3, 27-09-2020 | §3 pp. 5–6 / PDF 5–6 para entradas observadas y de validez futura. §2 p. 4 / PDF 4 para contraste de estrategias multihorizonte. |
| [28] Gneiting, arXiv:0912.0902v2, 07-03-2010 | §§2.1 y 3.3, pp. 10–11 y 21 / PDF 10–11 y 21, para acto de Bayes, conjuntos de cuantiles y pérdida cuantílica. Se cita la versión consultada del artículo publicado en 2011. |
| [29] Wilks, 2.ª ed., 2006 | p. 322 / PDF 341 para el problema costo–pérdida, p. 284 / PDF 303 para Brier y pp. 302–303 / PDF 321–322 para CRPS. |
| [30] Gneiting y Raftery, 2007, DOI 10.1198/016214506000001437 | pp. 360–361, 363, 365–367 y 370 / PDF 2–3, 5, 7–9 y 12 para propiedad, Brier, log-score, CRPS y evaluación de niveles cuantílicos. |

Se reutilizan Brockwell y Davis [19], Durrett [20] y Williams [21]. Los localizadores corresponden al inventario de ejemplares verificados de C2. Las pruebas sobre versiones y agregaciones, la integración mediante núcleos al corte, las cotas de la selección cuantílica, la aleatorización y los dominios de integración se presentan como reconstrucciones. La matriz de Wilks se identifica antes de transformarla a la convención de costos de C2.

## Material complementario y notas

- **CE33, U03-02.d.** El cuerpo da la consecuencia científica. La prueba íntegra está en la adenda U03, ll. 5–81, y en C-DEM-05. Condicionado a \(N=k\), \(Y\) vale \(0\) o \(2^{k+1}\) con masas iguales. La media, el segundo momento y el mínimo cuadrático condicionado son \(2^k\), \(2\cdot4^k\) y \(4^k\). Las sumas truncadas en \(N\le M\) son \(3(1-2^{-M})\), \(6M\) y \(3M\), respectivamente. La última integra el riesgo condicionado óptimo sobre el evento de truncación. El riesgo global óptimo es infinito.
- **Controles cuantílicos, U03-03.c.** El texto conserva el contraste entre salto y meseta. La figura muestra CE26 y CE27 con sus parámetros. Los tres controles completos quedan en U03, ll. 91–99, y C-DEM-03. Los mínimos son \(1/5\) en 2 para CE26, \(1/2\) en todo \([0,2]\) para CE27 y, en CE28 bajo pérdida absoluta, 1 en \([1,2]\).
- **CC2-04.** B-DEM-03 y la consolidación §4, l. 66, conservan el control completo de la no necesidad de normalidad. Se mezclan dos leyes centradas de varianza uno con momentos exponenciales por debajo y por encima de \(e^{1/2}\). La esperanza de la mezcla iguala exactamente ese valor. CE19 ilustra la retransformación mediante otro cálculo, con factor \(5/3\).
- **Integración con signo.** D-DEM-09 conserva el control complementario separado de los 40 contraejemplos. Con \(N\) de masas \(2^{-k}\) y un signo equiprobable independiente, \(2^N\varepsilon\) tiene ambas partes condicionales iguales a \(2^{N-1}\) dada \(\sigma(N)\). La integral puntual es cero y las dos integrales globales son infinitas. El manuscrito incluye el dominio de la identidad y la localización.
- **U01-04.b y U04-03.e.** Sus notas se incorporaron al pasaje sobre preparación de datos y al de la referencia del log-score, respectivamente. Los cálculos completos de CE37 permanecen en U04, ll. 99–110.

## Trazabilidad de las 74 afirmaciones

El destino editorial reproduce la matriz aprobada. El enlace señala el pasaje central de cada afirmación. Los casos complementarios se localizan adicionalmente en el apartado anterior.

| Identificador | Afirmación | Destino | Punto de incorporación |
| --- | --- | --- | --- |
| C2-U01-01.a | Distinción de relojes | cuerpo principal | [LaTeX, l. 6](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L6) |
| C2-U01-01.b | Origen e índice del objetivo | cuerpo principal | [LaTeX, l. 8](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L8) |
| C2-U01-02.a | Mensaje censurado y medibilidad | cuerpo principal | [LaTeX, l. 26](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L26) |
| C2-U01-02.b | Filtración de mensajes acumulados | cuerpo principal | [LaTeX, l. 41](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L41) |
| C2-U01-02.c | Instantáneas, ventanas y selección de revisión | cuerpo principal (síntesis) | [LaTeX, l. 43](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L43) |
| C2-U01-02.d | Pérdida de información en una instantánea binaria | cuerpo principal | [LaTeX, l. 41](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L41) |
| C2-U01-03.a | Composición de predictor y ajuste | cuerpo principal | [LaTeX, l. 46](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L46) |
| C2-U01-03.b | Adaptación al corte | cuerpo principal (síntesis) | [LaTeX, l. 53](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L53) |
| C2-U01-03.c | Aleatoriedad de algoritmo | cuerpo principal (síntesis) | [LaTeX, l. 53](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L53) |
| C2-U01-03.d | Conjunto admisible, procedencia y dependencia | cuerpo principal | [LaTeX, l. 55](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L55) |
| C2-U01-03.e | Entradas de validez futura | cuerpo principal (síntesis) | [LaTeX, l. 16](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L16) |
| C2-U01-04.a | Ventanas centradas y retrospectivas | cuerpo principal (síntesis) | [LaTeX, l. 58](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L58) |
| C2-U01-04.b | Interpolación bilateral | nota | [LaTeX, l. 58](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L58) |
| C2-U01-04.c | Normalización e imputación | cuerpo principal (síntesis) | [LaTeX, l. 58](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L58) |
| C2-U01-04.d | Agregación de covariables | cuerpo principal (síntesis) | [LaTeX, l. 60](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L60) |
| C2-U01-04.e | Etiquetas, selección de parámetros y verificación | cuerpo principal (síntesis) | [LaTeX, l. 60](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L60) |
| C2-U01-05.a | Operativo ex ante | cuerpo principal | [LaTeX, l. 63](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L63) |
| C2-U01-05.b | Reconstrucción retrospectiva de un régimen operativo | cuerpo principal (síntesis) | [LaTeX, l. 63](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L63) |
| C2-U01-05.c | Predictibilidad con insumos retrospectivos | cuerpo principal (síntesis) | [LaTeX, l. 63](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L63) |
| C2-U02-01.a | Objetivo escalar y correspondencia | cuerpo principal | [LaTeX, l. 67](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L67) |
| C2-U02-01.b | Soporte físico frente a disponibilidad | cuerpo principal (síntesis) | [LaTeX, l. 67](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L67) |
| C2-U02-02.a | Vector de objetivos y funcionales | cuerpo principal (síntesis) | [LaTeX, l. 92](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L92) y [esperanzas de recuento y duración](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L108) |
| C2-U02-02.b | Agregación por partición y pesos | cuerpo principal | [LaTeX, l. 76](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L76) |
| C2-U02-02.c | Extremos y duraciones físicas | cuerpo principal (síntesis) | [LaTeX, l. 90](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L90) |
| C2-U02-03.a | Ley conjunta y leyes imagen | cuerpo principal | [LaTeX, l. 101](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L101) |
| C2-U02-03.b | Esperanza lineal y pesos | cuerpo principal (síntesis) | [LaTeX, l. 106](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L106) y [esperanzas de recuento y duración](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L108) |
| C2-U02-03.c | Dependencia y excedencias | cuerpo principal | [LaTeX, l. 110](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L110) |
| C2-U02-03.d | Cuantiles marginales y acoplamiento | cuerpo principal | [LaTeX, l. 119](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L119) |
| C2-U02-04.a | Ley transformada y Jensen | cuerpo principal (síntesis) | [LaTeX, l. 122](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L122) |
| C2-U02-04.b | Retransformación logarítmica | cuerpo principal | [LaTeX, l. 129](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L129) |
| C2-U02-04.c | Transformación del cuantil inferior | cuerpo principal (síntesis) | [LaTeX, l. 132](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L132) |
| C2-U02-05.a | Representaciones multihorizonte | cuerpo principal (síntesis) | [LaTeX, l. 144](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L144) |
| C2-U02-05.b | Iteración de medias y propiedad de torre | cuerpo principal | [LaTeX, l. 146](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L146) |
| C2-U02-05.c | Propagación de leyes | cuerpo principal | [LaTeX, l. 154](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L154) |
| C2-U03-01.a | Acción, pérdida y admisibilidad | cuerpo principal | [LaTeX, l. 164](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L164) |
| C2-U03-01.b | Riesgo condicionado por núcleo | cuerpo principal | [LaTeX, l. 171](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L171) |
| C2-U03-01.c | Existencia y selección de un acto óptimo | cuerpo principal | [LaTeX, l. 175](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L175) |
| C2-U03-01.d | Riesgo poblacional y exceso | cuerpo principal (síntesis) | [LaTeX, l. 175](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L175) |
| C2-U03-02.a | Media condicional y riesgo cuadrático | cuerpo principal | [LaTeX, l. 178](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L178) |
| C2-U03-02.b | Finitud condicionada y global | cuerpo principal (síntesis) | [LaTeX, l. 188](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L188) |
| C2-U03-02.c | Acciones restringidas y raíz del MSE | cuerpo principal (síntesis) | [LaTeX, l. 186](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L186) |
| C2-U03-02.d | Óptimo condicionado único con riesgo poblacional infinito | material complementario | [LaTeX, l. 188](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L188) y respaldo en §Material complementario |
| C2-U03-03.a | Derivadas de pinball y caracterización | cuerpo principal | [LaTeX, l. 193](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L193) |
| C2-U03-03.b | Medibilidad y unicidad de cuantiles | cuerpo principal | [LaTeX, l. 205](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L205) |
| C2-U03-03.c | Controles de cuantiles y riesgo | material complementario | [LaTeX, l. 252](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L252) y respaldo en §Material complementario |
| C2-U03-03.d | Transformación de decisiones cuantílicas | cuerpo principal (síntesis) | [LaTeX, l. 211](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L211) |
| C2-U03-04.a | Umbral de alerta y costos al corte | cuerpo principal | [LaTeX, l. 214](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L214) |
| C2-U03-04.b | Costos aleatorios no conocidos al corte | cuerpo principal (síntesis) | [LaTeX, l. 223](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L223) |
| C2-U03-04.c | Misma media y alertas distintas | cuerpo principal (síntesis) | [LaTeX, l. 223](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L223) |
| C2-U03-04.d | Aleatorización en el empate finito | cuerpo principal (síntesis) | [LaTeX, l. 225](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L225) |
| C2-U03-05.a | Pérdida separable y producto de acciones | cuerpo principal | [LaTeX, l. 237](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L237) |
| C2-U03-05.b | Restricciones de acciones y pesos inciertos | cuerpo principal (síntesis) | [LaTeX, l. 245](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L245) |
| C2-U03-05.c | Funcional y decisión de trayectoria | cuerpo principal | [LaTeX, l. 256](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L256) |
| C2-U03-05.d | Selección medible con restricciones conjuntas | cuerpo principal (síntesis) | [LaTeX, l. 245](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L245) |
| C2-U04-01.a | Regla propia y orientación | cuerpo principal | [LaTeX, l. 260](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L260) |
| C2-U04-01.b | Entropía, exceso y riesgos extendidos | cuerpo principal | [LaTeX, l. 269](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L269) |
| C2-U04-01.c | Admisibilidad y riesgo condicionado de una ley emitida | cuerpo principal | [LaTeX, l. 271](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L271) |
| C2-U04-01.d | Calibración y propiedad estricta | cuerpo principal | [LaTeX, l. 288](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L288) |
| C2-U04-02.a | Riesgo y exceso de Brier | cuerpo principal | [LaTeX, l. 280](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L280) |
| C2-U04-02.b | Escala binaria y decisión de alerta | cuerpo principal (síntesis) | [LaTeX, l. 286](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L286) |
| C2-U04-03.a | Pérdida de densidad y soporte | cuerpo principal | [LaTeX, l. 291](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L291) |
| C2-U04-03.b | Definición y no negatividad de KL | cuerpo principal | [LaTeX, l. 298](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L298) |
| C2-U04-03.c | KL como exceso en una clase regular | cuerpo principal | [LaTeX, l. 304](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L304) |
| C2-U04-03.d | Autoentropía infinita o indefinida | cuerpo principal (síntesis) | [LaTeX, l. 312](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L312) |
| C2-U04-03.e | Cambio invertible de escala | nota | [LaTeX, l. 314](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L314) |
| C2-U04-04.a | CRPS como Brier integrado | cuerpo principal | [LaTeX, l. 317](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L317) |
| C2-U04-04.b | Identidad por diferencias absolutas | cuerpo principal | [LaTeX, l. 325](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L325) |
| C2-U04-04.c | Identidad integral de pinball | cuerpo principal | [LaTeX, l. 327](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L327) |
| C2-U04-04.d | Riesgo, exceso y propiedad estricta de CRPS | cuerpo principal | [LaTeX, l. 346](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L346) |
| C2-U04-04.e | CRPS puntual finito y colas no integrables | cuerpo principal (síntesis) | [LaTeX, l. 353](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L353) |
| C2-U04-04.f | Ley empírica y estimación desde realizaciones | cuerpo principal | [LaTeX, l. 356](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L356) |
| C2-U04-05.a | Sumas de reglas marginales | cuerpo principal | [LaTeX, l. 370](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L370) |
| C2-U04-05.b | Marginales, acoplamientos y funcionales | cuerpo principal | [LaTeX, l. 376](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L376) |
| C2-U04-05.c | Cuantiles finitos y CDF completa | cuerpo principal (síntesis) | [LaTeX, l. 378](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L378) |

## Rectificaciones posteriores a la revisión del investigador

| Bloque | Impresa / PDF | Precisión |
| --- | --- | --- |
| A | 104 / 105 | Se explicita la medibilidad de las marcas de acceso en la recta ampliada. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L26) |
| A | 105–106 / 106–107 | Los cortes se ordenan de manera no decreciente para definir adaptación y previsibilidad. El ejemplo de distinción usa un avance temporal estricto. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L53) |
| B | 108–109 / 109–110 | Se recuperan las esperanzas condicionadas del recuento y de la duración, y la probabilidad de unión en solapamientos. [U02, l. 82](/home/dbaez/investigacion_tesis/IA/C2/CODEX/U02/INVESTIGACION_C2_U02.md:82) [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L108) |
| C | 113 / 114 | El conjunto cuantílico conserva su significado distribucional cuando el riesgo pinball es infinito para toda acción real finita. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L211) |
| C | 116 / 117 | El pie de la Figura 2.20 explicita el soporte en 0 y 2 del panel cuantílico. Se añadió C2-U03-03.c al comentario LaTeX de la figura. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L252) |
| D | 117–118 / 118–119 | Se aclara que la continuidad absoluta no garantiza KL finita. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L298) |
| D | 118 / 119 | Se introduce el nombre completo de CRPS al primer uso. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L317) |
| D | 121 / 122 | La ecuación (2.171) queda precedida por las condiciones de existencia de los riesgos cruzados y de la suma. Se excluyen pesos nulos y se explicita la integrabilidad de las partes negativas efectivas. [Pasaje](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L370) |

En la p. impresa 115 / PDF 116, se mantiene unido el enunciado del riesgo separable con la ecuación (2.161). La línea aislada de la versión anterior queda integrada en su párrafo. Las Figuras 2.20 y 2.21 se mantienen en páginas con texto tras ajustar su colocación. El [párrafo final](../capitulos/02_fundamentos_probabilisticos_pronostico.tex#L378) queda completo en la p. impresa 121 / PDF 122 sin el entorno samepage.

## Verificación de cierre

- Se guardó cada bloque en el archivo independiente de C2. Se realizaron compilaciones incrementales, una compilación intermedia que termina en C y una compilación completa con XeLaTeX y Biber. Tras la revisión del investigador se recompiló con XeLaTeX y Biber y se actualizaron los localizadores de las 74 afirmaciones.
- Se comprobaron la continuidad de las 171 ecuaciones y 21 figuras del capítulo 2, las citas, las 30 entradas bibliográficas y las referencias cruzadas. Las 143 ecuaciones y 17 figuras anteriores conservan sus números y páginas.
- La verificación final no registró errores, citas o referencias indefinidas ni cajas desbordadas. Persisten los avisos preexistentes de Perl al iniciar Biber y el aviso de xdvipdfmx sobre el identificador @page.1.
- Se revisaron visualmente todas las páginas de C2, la transición con C1, las cuatro figuras a tamaño de inclusión y las nuevas entradas bibliográficas. El espacio al final de C2 se conserva para la revisión editorial ulterior.
- Se comprobó que el archivo contenedor del capítulo 2 difiere de HEAD solo por la inclusión de C2. Al rasterizar a 36 ppp, las páginas PDF 3–103 son idénticas a la compilación de referencia. En la página PDF 104 se conservó el cierre de C1 y se añadió el inicio de C2. El texto de C1 y las fuentes, figuras y generadores anteriores se conservaron. La rama main en cluster sigue en 291e1e18be76de251cf809379a53b717562d5e3e. El árbol contiene el borrador, la inclusión, cuatro entradas bibliográficas, los cuatro pares figura–generador y la documentación de esta incorporación.

**Archivos de texto.** [C2](../capitulos/02_fundamentos_probabilisticos_pronostico.tex), [inclusión en el capítulo 2](../capitulos/02_marco_teorico.tex), [bibliografía](../bibliografia/referencias.bib), [estado de la tesis](../ESTADO_TESIS.md) y este informe. El PDF principal es un artefacto local de compilación. La arquitectura, la subsección y la inclusión de las figuras están aprobadas. La versión rectificada queda pendiente de comprobación localizada y autorización del commit.
