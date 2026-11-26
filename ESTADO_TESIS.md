# ESTADO_TESIS.md — Continuidad científica

## Identificación

- **Programa:** Maestría en Ciencias de la Inteligencia Artificial — FIUNA.
- **Tutor:** Dr. Ángel Rincón.
- **Título provisional (anteproyecto):** «Predicción horaria de la calidad del aire mediante aprendizaje automático».
- **Objetivo original:** estudiar la predicción de $\text{PM}_{2.5}$ incorporando variables exógenas relacionadas con actividad ígnea y transporte atmosférico.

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

- Portada provisional configurada en `main.tex` (título de trabajo del proyecto, autor, tutor, programa e indicación *Borrador de trabajo*) y soporte matemático `amsmath` incorporado. Compilación con XeLaTeX + Biber operativa y verificada sin errores ni advertencias en `cluster`.
- **Capítulo 2 (`capitulos/02_marco_teorico.tex`) — Hito consolidado: primera versión completa y aprobada de la Sección 2.1 («Calidad del aire y contaminación atmosférica»)**, integrada en prosa continua (seis bloques conceptuales, ecs. `2.1`–`2.8`, tres figuras, una tabla y cierre editorial afirmativo) y respaldada por `seinfeld2016` y `vallero2008` en `bibliografia/referencias.bib`. Esta versión queda establecida como base consolidada, susceptible de revisión y enriquecimiento conforme avance la investigación.
- **Estado de verificaciones bibliográficas y editoriales de la Sección 2.1:**
  1. *Bibliográficas (completadas en su totalidad):* verificadas directamente por el autor todas las referencias y localizaciones empleadas en la sección, incluidas las páginas restantes de Vallero (2008): Cap. 2, Secc. II, Tabla 2.1, p. 54 impresa / p. 79 PDF (composición mayoritaria del aire en base seca) y Cap. 20, Secc. I–II, pp. 539–540 impresas / pp. 564–565 PDF (variabilidad meteorológica de la altura de mezcla y estancamiento atmosférico). *Nota de precaución para secciones futuras:* los valores históricos de gases traza recogidos en la Tabla 2.1 de Vallero (p. 54) no deben adoptarse como concentraciones atmosféricas actuales.
  2. *Editoriales pendientes (para la versión definitiva):* comprobación de permisos de reproducción directa de la Figura 1.4 de Seinfeld y Pandis (2016, p. 15), incorporada como `Figura 2.2`.
- **Elementos gráficos y tabulares de la Sección 2.1 (todos incorporados y verificados visualmente):**
  1. `Figura 2.1` (`figuras/fig_02_conservacion_masa.pdf`, generada mediante `scripts/generar_fig_conservacion_masa.py`): esquema propio reproducible en TikZ del balance de conservación de masa sobre el dominio $\Omega(t)$ coherente con la ecuación `(2.3)`.
  2. `Figura 2.2` (`figuras/fig_02_escalas_seinfeld.pdf`): reproducción directa recortada de la Figura 1.4 de Seinfeld y Pandis (2016, p. 15) conservando su resolución maestra original.
  3. `Tabla 2.1`: reconstrucción en LaTeX traducida al castellano de la Tabla 1.1 de Seinfeld y Pandis (2016, p. 16).
  4. `Figura 2.3` (`figuras/fig_02_promediado_temporal.pdf`, generada mediante `scripts/generar_fig_promediado_temporal.py`): elaboración propia reproducible inspirada en Vallero (2008, Fig. 8.3) sobre una misma señal sintética de $\text{PM}_{2,5}$ de $6\text{ h}$ con escala vertical común.
- **Siguiente etapa del marco teórico:** preparación bibliográfica y propuesta conceptual de la **Sección 2.2** sobre material particulado ($\text{PM}_{2.5}$: distribución modal de tamaños, diámetros equivalentes/aerodinámico, transformaciones entre fases y envejecimiento —condensación, evaporación, coagulación— e influencia de los procedimientos de medición y acondicionamiento).
- **Sincronización entre equipos:** ambos repositorios (Debian y `cluster`) estuvieron sincronizados por última vez en `95acb40`; los commits posteriores registrados en `cluster` (incluida la consolidación completa de la Sección 2.1) quedan listos para incorporarse en Debian mediante `git fetch` por SSH y `git merge --ff-only` según `AGENTS.md`.

## Próximos trabajos

- Preparar y redactar las secciones siguientes del marco teórico (comenzando por la Sección 2.2 sobre $\text{PM}_{2.5}$ y la Sección 2.3 sobre meteorología, capa límite, actividad ígnea y transporte) y los fundamentos técnicos.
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

## Tareas pendientes (actualizar al cerrar cada sesión)

- [x] Revisar el estado de los repositorios en Debian y `cluster` y completar la sincronización inicial (sincronizados en `95acb40`).
- [x] Instalar y verificar el entorno XeLaTeX + Biber en `cluster` (comprobar disponibilidad equivalente en Debian al sincronizar).
- [x] Generar e integrar las tres figuras y la tabla de la Sección 2.1 con scripts reproducibles y verificación visual.
- [x] Verificar directamente por el autor las páginas pendientes de Vallero (2008) empleadas en la Sección 2.1 (`p. 54` y `pp. 539–540`).
- [ ] Comprobar los permisos editoriales de reproducción directa de figuras de terceros para la versión definitiva de la memoria (actualmente: Figura 1.4 de Seinfeld y Pandis, 2016, incorporada como Figura 2.2).
- [ ] Preparar el análisis bibliográfico y la propuesta conceptual de la Sección 2.2 ($\text{PM}_{2.5}$) y definir el resto del esquema del marco teórico, fundamentos técnicos y fuentes de datos.
- [ ] Inventariar y organizar los resultados experimentales existentes de ambas líneas (ML y WRF–CHIMERE).
- [ ] Acordar con el tutor la estructura definitiva de capítulos.
