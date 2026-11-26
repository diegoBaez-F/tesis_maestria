# ESTADO_TESIS.md — Continuidad científica

## Identificación

- **Programa:** Maestría en Ciencias de la Inteligencia Artificial — FIUNA.
- **Tutor:** Dr. Ángel Rincón.
- **Título provisional (anteproyecto):** «Predicción horaria de la calidad del aire mediante aprendizaje automático».
- **Objetivo original:** estudiar la predicción de $\text{PM}_{2{,}5}$ incorporando variables exógenas relacionadas con actividad ígnea y transporte atmosférico.

## Evolución y estado de las líneas de investigación

La investigación evolucionó hacia dos líneas complementarias:

1. **Aprendizaje automático con series temporales y variables exógenas**
   - *Comprobado / ejecutado:* gran parte de los experimentos ya se ejecutaron.
   - *Observación crítica:* algunos resultados no confirmaron las hipótesis iniciales.
   - *Pendiente:* organizar sistemáticamente la evidencia disponible y repetir selectivamente experimentos clave.

2. **Modelización atmosférica con WRF–CHIMERE**
   - *Origen:* surgió durante la evolución de la investigación.
   - *Comprobado / ejecutado:* simulaciones de episodios de 2019–2020 y septiembre de 2024, evaluaciones frente a observaciones y un trabajo presentado en **ARGENCON 2026**.

### Aclaración importante sobre hipótesis en discusión

- **No presentar** la corrección estadística de CHIMERE mediante IA como un experimento ya realizado. Actualmente es una línea en discusión con colaboradores.

## Documentación histórica de referencia

- `antecedentes/anteproyecto_v5.odt`: incorporado como referencia histórica del planteamiento original de la investigación.
- **Aclaración:** este anteproyecto refleja una etapa anterior del trabajo y no describe necesariamente el estado experimental actual ni la evolución posterior hacia la línea WRF–CHIMERE.

## Biblioteca científica local

- Ubicada en `/home/dbaez/biblioteca_tesis/` (misma estructura en Debian y `cluster`, con libros de ciencias atmosféricas en `ciencias_atmosfericas/`), independiente del repositorio Git y sincronizada mediante `rsync` desde Debian hacia `cluster`.
- Toda redacción debe estar precedida por el análisis directo de fuentes locales y la aprobación de una propuesta conceptual verificable según lo establecido en `AGENTS.md`.

## Estado actual de la redacción

- Portada provisional configurada en `main.tex` (título de trabajo del proyecto, autor, tutor, programa e indicación *Borrador de trabajo*) y soporte matemático `amsmath` incorporado. Compilación con XeLaTeX + Biber operativa en `cluster`, sin errores ni advertencias de LaTeX/Biber; queda registrado más abajo el aviso preexistente de `xdvipdfmx` para una futura revisión técnica de la plantilla.
- **Capítulo 2 (`capitulos/02_marco_teorico.tex`) — Hito consolidado: primera versión completa y aprobada de la Sección 2.1 («Calidad del aire y contaminación atmosférica»)**, integrada en prosa continua (seis bloques conceptuales, ecs. `2.1`–`2.8`, tres figuras, una tabla y cierre editorial afirmativo) y respaldada por `seinfeld2016` y `vallero2008` en `bibliografia/referencias.bib`. Esta versión queda establecida como base consolidada, susceptible de revisión y enriquecimiento conforme avance la investigación.
- **Estado de verificaciones bibliográficas y editoriales de la Sección 2.1:**
  1. *Bibliográficas de la versión consolidada en `c13973e` y `8258d01` (completadas):* verificadas directamente por el autor las referencias y localizaciones de esa versión, incluidas las páginas restantes de Vallero (2008): Cap. 2, Secc. II, Tabla 2.1, p. 54 impresa / p. 79 PDF (composición mayoritaria del aire en base seca) y Cap. 20, Secc. I–II, pp. 539–540 impresas / pp. 564–565 PDF (variabilidad meteorológica de la altura de mezcla y estancamiento atmosférico). *Nota de precaución para secciones futuras:* los valores históricos de gases traza recogidos en la Tabla 2.1 de Vallero (p. 54) no deben adoptarse como concentraciones atmosféricas actuales.
  2. *Verificación bibliográfica pendiente por el autor tras la auditoría:* Seinfeld y Pandis (2016, 3.ª ed.), Secc. 10.2, pp. 409–410 impresas / pp. 437–438 PDF, incorporadas durante la revisión para respaldar el agua asociada a aerosoles y su respuesta higroscópica. Consultadas selectivamente por el agente; pendientes de comprobación directa por el autor.
  3. *Editoriales pendientes (para la versión definitiva):* comprobación de permisos de reproducción directa de la Figura 1.4 de Seinfeld y Pandis (2016, p. 15), incorporada como `Figura 2.2`.
- **Revisión puntual posterior a la auditoría independiente (2026-11-26):** aplicados, por autorización del autor, los ajustes sobre interpretación cualitativa de la Figura 2.2, condiciones de renovación estacionaria para la ecuación 2.4, distinción entre material particulado e hidrometeoros (conservando el agua asociada a partículas higroscópicas) e intervalo entre registros $\Delta t_{\text{r}}$. Se mantiene la estructura argumental, las ocho ecuaciones, las tres figuras y la tabla. Se adopta la notación castellana $\text{PM}_{2{,}5}$ y se consolidan citas repetidas sin retirar fuentes ni atribuciones de figuras y tabla.
  - *Criterio científico:* el balance $\mathrm{d}Q_i/\mathrm{d}t=0$ permite igualar entradas y pérdidas, pero por sí solo no establece una distribución estacionaria de tiempos de permanencia. La interpretación de masa/tasa como residencia media se delimita a un régimen de renovación estacionario; no se añade una exigencia de mezcla homogénea ni de remoción de primer orden. Esta precisión explicita el alcance de la formulación de Seinfeld y Pandis (2016, Secc. 2.1, pp. 19–20).
  - *Discrepancia interna de la fuente:* la Figura 1.4 de Seinfeld y Pandis (2016, p. 15; p. 43 PDF), reproducida como Figura 2.2, sitúa gráficamente OH en escalas del orden de segundos y metros; el texto de la Secc. 1.8 (p. 16; p. 44 PDF) indica una vida inferior a 0,01 s y una escala de transporte de aproximadamente 1 cm. Se conserva la reproducción original como esquema cualitativo, sin adoptar la posición gráfica de OH como estimación cuantitativa ni atribuir la discrepancia a la reproducción de la memoria.
  - *Fuentes complementarias reservadas para etapas posteriores:* valorar las directrices OMS de 2021 para actualizar el respaldo sanitario y distinguir referencias sanitarias de normas regulatorias; valorar la documentación oficial de EPA/AirNow sobre NowCast si se desarrolla la comunicación de índices con actualización horaria a partir de varias concentraciones horarias. La auditoría consultó información web de estas fuentes, sin lectura integral del documento OMS ni verificación completa del algoritmo NowCast. No se incorporan todavía al texto ni a la bibliografía. Localizadores: https://www.who.int/publications/i/item/9789240034228 y https://smoke.airnow.gov/aqi/aqi-basics/using-air-quality-index/.
  - *Trazabilidad de la delimitación del material particulado:* consulta selectiva de Seinfeld y Pandis (2016), Secc. 2.1, p. 19 (exclusión del agua pura en la definición), y Secc. 10.2, pp. 409–410 (agua asociada a aerosoles y respuesta higroscópica). No se desarrolla todavía la Sección 2.2.
  - *Verificación:* compilación completa con `latexmk -xelatex` (XeLaTeX + Biber), referencias resueltas y sin advertencias de LaTeX/Biber ni desbordamientos de cajas. El conversor `xdvipdfmx` emite `Object @page.1 already defined`; se reprodujo la misma advertencia al compilar una copia temporal del commit `8258d01`, por lo que es preexistente y ajena a estos ajustes. Queda pendiente su revisión técnica al trabajar sobre la plantilla. Se conservan idénticos los ocho entornos de ecuación, la tabla, las etiquetas y los archivos de figuras.
  - *Entrega aprobada y consolidación:* el autor aprobó las modificaciones derivadas de la auditoría y autorizó consolidarlas mediante un commit descriptivo en `main`. Se conserva el contenido científico aprobado. La incorporación de este hito en Debian queda pendiente; debe iniciarse desde Debian según el procedimiento documentado. No se inicia la Sección 2.2.
- **Elementos gráficos y tabulares de la Sección 2.1 (todos incorporados y verificados visualmente):**
  1. `Figura 2.1` (`figuras/fig_02_conservacion_masa.pdf`, generada mediante `scripts/generar_fig_conservacion_masa.py`): esquema propio reproducible en TikZ del balance de conservación de masa sobre el dominio $\Omega(t)$ coherente con la ecuación `(2.3)`.
  2. `Figura 2.2` (`figuras/fig_02_escalas_seinfeld.pdf`): reproducción directa recortada de la Figura 1.4 de Seinfeld y Pandis (2016, p. 15) conservando su resolución maestra original.
  3. `Tabla 2.1`: reconstrucción en LaTeX traducida al castellano de la Tabla 1.1 de Seinfeld y Pandis (2016, p. 16).
  4. `Figura 2.3` (`figuras/fig_02_promediado_temporal.pdf`, generada mediante `scripts/generar_fig_promediado_temporal.py`): elaboración propia reproducible inspirada en Vallero (2008, Fig. 8.3) sobre una misma señal sintética de $\text{PM}_{2{,}5}$ de $6\text{ h}$ con escala vertical común.
- **Siguiente etapa del marco teórico:** preparación bibliográfica y propuesta conceptual de la **Sección 2.2** sobre material particulado ($\text{PM}_{2{,}5}$: distribución modal de tamaños, diámetros equivalentes/aerodinámico, transformaciones entre fases y envejecimiento —condensación, evaporación, coagulación— e influencia de los procedimientos de medición y acondicionamiento).
- **Sincronización entre equipos:** según confirmación del autor, el último commit incorporado en Debian es `a543a3f`. Quedan pendientes de incorporación desde `cluster` los commits `c13973e`, `8258d01` y el commit de consolidación de la revisión aprobada de la Sección 2.1. La actualización debe iniciarse desde Debian mediante `git fetch` por SSH y `git merge --ff-only` según `AGENTS.md`.

## Próximos trabajos

- Preparar y redactar las secciones siguientes del marco teórico (comenzando por la Sección 2.2 sobre $\text{PM}_{2{,}5}$ y la Sección 2.3 sobre meteorología, capa límite, actividad ígnea y transporte) y los fundamentos técnicos.
- Recuperar y organizar los resultados experimentales.
- Documentar la metodología efectivamente utilizada.
- Revisar la organización definitiva de capítulos con el tutor.
- Incorporar posteriormente la plantilla institucional de FIUNA.

## Decisiones

- **2026-11-26:** Se inicializó la estructura modular en LaTeX (`main.tex`, `capitulos/`, `bibliografia/referencias.bib`) con rutas relativas, independiente de los repositorios experimentales y sin plantilla institucional por el momento.
- **2026-11-26:** Se establecieron `AGENTS.md` y `ESTADO_TESIS.md` como documentos persistentes de trabajo y continuidad científica entre sesiones, modelos y equipos (Debian y `cluster`).
- **2026-11-26:** Se incorporó `antecedentes/anteproyecto_v5.odt` como referencia histórica (commit `95acb40`) y se completó la verificación y sincronización inicial entre Debian y `cluster`. Se adoptó `git bundle` + `scp` para sincronizar de Debian hacia `cluster` y `git fetch` por SSH para la dirección inversa.
- **2026-11-26:** Se establecieron en `AGENTS.md` criterios permanentes de redacción científica, rigor bibliográfico y procedimiento de redacción y revisión crítica para todas las sesiones y agentes.
- **2026-11-26:** Se creó la biblioteca científica local en `/home/dbaez/biblioteca_tesis/` (fuera de Git, sincronizada por `rsync` de Debian a `cluster`) y se adoptó el procedimiento obligatorio de selección de fuentes y propuesta conceptual previa a la redacción.
- **2026-11-26:** Se incorporaron en `AGENTS.md` los criterios permanentes de revisión crítica bidireccional, enfoque argumental y expresión de la prudencia científica mediante precisión conceptual (sin acumular reservas defensivas ni trasladar discusiones internas al texto).
- **2026-11-26:** Se aprobó y consolidó la primera versión completa de la Sección 2.1 («Calidad del aire y contaminación atmosférica»), incluyendo sus tres figuras (`2.1` conservación de masa, `2.2` escalas espaciotemporales y `2.3` promediado temporal), la `Tabla 2.1` y su cierre editorial, respaldada por Seinfeld y Pandis (2016, 3.ª ed.) y Vallero (2008, 4.ª ed.), quedando abierta a revisión y enriquecimiento conforme avance la investigación.
- **2026-11-26:** Completada mediante lectura directa de las fuentes originales la verificación de Vallero (2008, p. 54 y pp. 539–540), cerrando sin observaciones pendientes el respaldo bibliográfico de la Sección 2.1; se deja constancia de no adoptar como actuales los valores históricos de gases traza de la Tabla 2.1 de Vallero.

- **2026-11-26:** El autor aceptó las cuatro correcciones científicas principales de la auditoría de la Sección 2.1 y autorizó su aplicación puntual, la unificación de la notación y la reducción selectiva de citas. Se registran la discrepancia de OH y las fuentes complementarias reservadas para etapas posteriores; el autor aprobó posteriormente las modificaciones y autorizó su consolidación en `main`, manteniendo la Sección 2.2 sin iniciar.

## Tareas pendientes (actualizar al cerrar cada sesión)

- [x] Revisar el estado de los repositorios en Debian y `cluster` y completar la sincronización inicial (sincronizados en `95acb40`).
- [x] Instalar y verificar el entorno XeLaTeX + Biber en `cluster` (comprobar disponibilidad equivalente en Debian al sincronizar).
- [x] Generar e integrar las tres figuras y la tabla de la Sección 2.1 con scripts reproducibles y verificación visual.
- [x] Verificar directamente por el autor las páginas pendientes de Vallero (2008) empleadas en la Sección 2.1 (`p. 54` y `pp. 539–540`).
- [ ] Verificar directamente por el autor Seinfeld y Pandis (2016), Secc. 10.2, pp. 409–410 impresas / pp. 437–438 PDF, incorporadas durante la revisión de la Sección 2.1.
- [ ] Revisar el aviso preexistente de `xdvipdfmx` (`Object @page.1 already defined`) durante la futura revisión técnica de la plantilla.
- [ ] Incorporar en Debian los commits posteriores a `a543a3f`, incluida la consolidación de la revisión aprobada de la Sección 2.1, mediante integración fast-forward.
- [ ] Comprobar los permisos editoriales de reproducción directa de figuras de terceros para la versión definitiva de la memoria (actualmente: Figura 1.4 de Seinfeld y Pandis, 2016, incorporada como Figura 2.2).
- [ ] Preparar el análisis bibliográfico y la propuesta conceptual de la Sección 2.2 ($\text{PM}_{2{,}5}$) y definir el resto del esquema del marco teórico, fundamentos técnicos y fuentes de datos.
- [ ] Inventariar y organizar los resultados experimentales existentes de ambas líneas (ML y WRF–CHIMERE).
- [ ] Acordar con el tutor la estructura definitiva de capítulos.
