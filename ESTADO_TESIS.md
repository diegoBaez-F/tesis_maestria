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

- La memoria está en **fase inicial** (estructura LaTeX modular creada, capítulos únicamente con títulos provisionales).
- Se pueden redactar los fundamentos teóricos, los fundamentos técnicos y la descripción de fuentes de datos mientras se consolidan los experimentos.
- Ambos repositorios (Debian y `cluster`) quedaron verificados y sincronizados en el commit `95acb40` antes de las actualizaciones normativas posteriores.

## Próximos trabajos

- Desarrollar el marco teórico y los fundamentos técnicos.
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

## Tareas pendientes (actualizar al cerrar cada sesión)

- [x] Revisar el estado de los repositorios en Debian y `cluster` y completar la sincronización inicial (sincronizados en `95acb40`).
- [ ] Verificar/instalar el entorno XeLaTeX + Biber (`texlive-xetex`, `biber`, `texlive-bibtex-extra`, `texlive-lang-spanish`) donde se compile la memoria.
- [ ] Definir el esquema inicial del marco teórico, fundamentos técnicos y fuentes de datos.
- [ ] Inventariar y organizar los resultados experimentales existentes de ambas líneas (ML y WRF–CHIMERE).
- [ ] Acordar con el tutor la estructura definitiva de capítulos.
