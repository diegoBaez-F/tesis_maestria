# AGENTS.md — Reglas de trabajo

## Contexto del proyecto

- Memoria de la **Maestría en Ciencias de la Inteligencia Artificial (FIUNA)**, bajo tutoría del **Dr. Ángel Rincón**.
- Documento redactado en **LaTeX modular** (XeLaTeX + BibLaTeX/Biber). La plantilla institucional se incorporará posteriormente.
- Capítulos, figuras, bibliografía y tablas deben conservar siempre **rutas relativas** a la raíz del repositorio.

## Protocolo antes de editar

1. Leer `AGENTS.md` y `ESTADO_TESIS.md`.
2. Verificar el estado del repositorio con `git status` y revisar el historial reciente con `git log --oneline -n 5`.
3. Realizar cambios acotados y verificables. No reestructurar capítulos ni reescribir material aprobado sin instrucción explícita.

## Rigor científico y manejo de datos

- **No inventar** resultados experimentales, métricas, referencias bibliográficas ni conclusiones.
- Distinguir explícitamente entre:
  - resultados comprobados,
  - experimentos pendientes,
  - hipótesis o líneas en discusión.
- No copiar grandes conjuntos de datos desde proyectos experimentales. Incorporar únicamente los productos finales necesarios para la memoria (figuras, tablas o resúmenes verificados).

## Fundamentación de las decisiones metodológicas

- Justificar cada decisión metodológica relevante mediante el marco teórico, el estado del arte, una propiedad verificada de los datos o una inferencia explícitamente fundamentada. Registrar la población, el supuesto y el alcance de la justificación cuando afecten la interpretación.
- Cuando esos fundamentos sean insuficientes, formular una hipótesis experimental verificable. Distinguir la hipótesis, las condiciones para contrastarla y el resultado efectivamente observado.

## Criterios de redacción científica

- Redactar en español académico, con un estilo natural, sobrio, preciso y directo.
- Favorecer una voz académica natural que refleje el pensamiento y la comprensión del investigador.
- Evitar la recurrencia excesiva de patrones sintácticos formularios y prestar especial atención al uso reiterado de los dos puntos como mecanismo explicativo en la prosa. No prohibirlos: conservarlos cuando cumplan una función natural, especialmente al introducir ecuaciones o enumeraciones.
- Evitar sustituir mecánicamente un patrón repetitivo por otro. La simplificación sintáctica no debe eliminar contenido científico; retirar aclaraciones redundantes únicamente cuando no aporten al desarrollo.
- Mantener una correspondencia precisa entre cada afirmación científica y las referencias que la sustentan, separando de ellas los anuncios sobre la organización expositiva propia.
- Distinguir en los registros las revisiones personales del investigador de las auditorías efectuadas por agentes de IA.
- Priorizar el contenido científico y la claridad argumental sobre la ornamentación lingüística.
- Evitar expresiones grandilocuentes, afirmaciones genéricas, frases de relleno y fórmulas discursivas características de textos generados por IA.
- Evitar el uso reiterado de conectores como «En este contexto», «Cabe destacar», «Resulta fundamental» o expresiones similares cuando no cumplan una función argumental concreta.
- Cada párrafo debe desarrollar una idea identificable y contribuir a la progresión lógica del texto.
- Evitar repeticiones conceptuales, conclusiones redundantes y reformulaciones innecesarias.
- No sacrificar la precisión científica para obtener una redacción aparentemente más fluida.
- Mantener la consistencia terminológica, matemática y conceptual a lo largo de toda la memoria.
- Introducir conceptos y definiciones antes de utilizarlos en razonamientos posteriores.
- Evitar afirmaciones categóricas cuando la evidencia disponible no permita sostenerlas.
- Distinguir entre causalidad física, asociación estadística, hipótesis e interpretación de resultados.
- No anticipar conclusiones experimentales dentro de los fundamentos teóricos.
- Evitar redactar el marco teórico como un manual de las herramientas computacionales empleadas. Su contenido debe responder al problema científico de la investigación.
- Privilegiar la densidad conceptual, la claridad y la continuidad argumental. La economía del lenguaje no implica superficialidad: desarrollar los contenidos que lo requieran y evitar explicaciones, transiciones y reiteraciones que no aporten conocimiento, especialmente repeticiones del marco teórico en el estado del arte.
- Examinar las introducciones formularias («conviene distinguir», «exige separar»), las oraciones excesivamente extensas, las expresiones abstractas, la acumulación de salvedades y las referencias cruzadas innecesarias. Evaluar cada contexto, sin prohibiciones gramaticales ni sustituciones mecánicas.
- Corregir los residuos de Markdown en LaTeX y componer adecuadamente los términos especializados. No traducir automáticamente términos consolidados ni nombres de algoritmos, modelos o implementaciones (por ejemplo, hold-out, Seasonal Naive, stacking, Stacking Ridge K-Fold, zero-shot y TimeSeriesSplit).
- Revisar contextualmente «habilidad», «redes ralas», «reloj de calibración», «reloj de publicación operativa» y «blanco»; considerar formulaciones directas como capacidad o desempeño predictivo, redes de baja densidad espacial y variable objetivo, sin sustituir indiscriminadamente significados técnicos específicos.

### Separación entre trazabilidad interna y prosa del manuscrito (especialmente en Metodología y Resultados)

- **Prohibición de identificadores de código, archivos y columnas internas en el manuscrito:** no arrastrar a títulos, subtítulos, epígrafes, encabezados de tabla ni prosa identificadores propios de scripts, archivos o columnas (por ejemplo, `cubre_6`, `comun_5h`, `nucleo_urbano_9`, `_fem`, `_out`, `lag_opt`, `raw`, `rot. / raw`, nombres de `.tsv`/`.parquet` o etiquetas de commits). Expresarlos en español científico natural, manteniendo intacta la excepción vigente para términos técnicos o de aprendizaje automático consolidados en la literatura (como *hold-out*, *Seasonal Naive*, *averaging kernel* o *TimeSeriesSplit*).
- **Títulos y epígrafes limpios:** los títulos de secciones, subsecciones, tablas y figuras deben ser sustantivos, breves y directos. Evitar adjetivos de protocolo o auditoría («homogénea», «separada», «deduplicado», «sin cruce con FIUNA», «verificada») y evitar apilar paréntesis con códigos internos o referencias a ecuaciones dentro del título; las definiciones técnicas acotadas pertenecen al cuerpo del texto o a la nota al pie de tabla.
- **Ausencia de tono defensivo o de bitácora en Resultados:**
  - Declarar el alcance de campañas y particiones una sola vez con sobriedad; no repetir en cada subsección recordatorios de protocolo («en cumplimiento de la reserva», «manteniendo sellado», «regla verificada en las N fechas»).
  - No presentar la corrección de errores de análisis preliminares previos (por ejemplo, presión superficial sin reducir frente a presión al nivel del mar) como eje narrativo ni como fila o barra protagonista; relegar esa aclaración, cuando sea estrictamente necesaria por trazabilidad, a una nota breve al pie de tabla o a una oración sobria.
  - No enumerar en Resultados los datos o productos excluidos por criterio metodológico (corresponde a Metodología).
  - Evitar cierres formularios repetitivos con listas numeradas idénticas entre secciones («La interpretación conjunta debe atender N limitaciones transversales: (i)...»); integrar el alcance y las limitaciones en prosa natural.
  - No trasladar a la prosa fórmulas de autocensura procedentes de instrucciones internas («Desde una perspectiva física prudente...», «sin presuponer su eventual aporte en esquemas posteriores...»).
- **Tablas despejadas:** evitar columnas repetitivas que contengan el mismo texto en casi todas las filas y evitar columnas narrativas de auditoría; trasladar las condiciones constantes a la nota de tabla y asegurar correspondencia exacta entre los casos citados en el texto y los presentados en tabla.
- **Revisión obligatoria antes de entregar cualquier sección compilada:** antes de reportar una sección lista para revisión, auditar el texto generado comprobando explícitamente que no queden (a) identificadores de código o archivos, (b) etiquetas de protocolo en títulos o epígrafes ni (c) lenguaje defensivo de auditoría interna.

## Rigor bibliográfico

- Priorizar libros científicos consolidados y publicaciones académicas de referencia para desarrollar los fundamentos teóricos.
- Utilizar artículos especializados para abordar antecedentes, desarrollos metodológicos y el estado del arte.
- Utilizar documentación técnica oficial cuando corresponda describir modelos, instrumentos, conjuntos de datos o procedimientos computacionales.
- Sustentar las afirmaciones científicas mediante fuentes efectivamente consultadas.
- No inventar referencias, autores, títulos, DOI, páginas, capítulos ni resultados atribuidos a terceros.
- Verificar que cada referencia respalde realmente la afirmación para la cual se utiliza.
- No incorporar citas meramente decorativas ni acumular referencias sin una justificación científica.
- Distinguir explícitamente las fuentes consultadas íntegramente de aquellas para las que solo se dispone del resumen o de información parcial.
- Centralizar las referencias verificadas en `bibliografia/referencias.bib`, evitando duplicados y manteniendo claves bibliográficas consistentes.
- No trasladar automáticamente las referencias del anteproyecto a la memoria sin verificar su pertinencia.
- Distinguir la presentación al lector de la trazabilidad interna. Favorecer citas numéricas simples en la prosa ordinaria solo después de comprobar que los registros preservan claves estables, secciones, páginas impresas y PDF, figuras, tablas, ecuaciones, afirmaciones sustentadas, evidencia examinada y estado de validación, diferenciando resultados publicados e interpretaciones propias. Conservar localizadores visibles cuando los requieran reproducciones de figuras, citas textuales o formulaciones matemáticas concretas. Este criterio es transversal y su aplicación requiere una intervención autorizada; no habilita una simplificación global automática.
- Cotejar las afirmaciones relevantes con las publicaciones originales; la existencia de una referencia y un localizador correctos no garantiza fidelidad. Distinguir objetivos, metodología efectivamente empleada, resultados, interpretaciones y limitaciones de los autores de las interpretaciones y limitaciones inferidas en nuestra investigación.
- Extremar el cuidado de atribución en los antecedentes paraguayos, cuyos autores podrían integrar el tribunal, sin condicionar las conclusiones científicas ni eliminar críticas pertinentes por esa circunstancia.

## Biblioteca científica local

- La biblioteca científica se encuentra en `/home/dbaez/biblioteca_tesis/`, con la misma estructura en Debian y `cluster`.
- Los libros de ciencias atmosféricas se encuentran en `ciencias_atmosfericas/`.
- La biblioteca es independiente del repositorio Git de la memoria. Los libros completos no deben incorporarse al historial de Git.
- La sincronización de la biblioteca se realiza mediante `rsync` desde Debian hacia `cluster`.

## Selección y análisis de fuentes bibliográficas

- Priorizar la profundidad de lectura sobre la cantidad de referencias.
- Seleccionar una fuente rectora para cada fundamento científico cuando esta sea suficiente.
- Incorporar fuentes adicionales únicamente cuando aporten información complementaria, evidencia empírica, actualizaciones o perspectivas diferentes.
- Evitar la acumulación ornamental de referencias.
- Distinguir las necesidades bibliográficas del marco teórico de las correspondientes al estado del arte.

## Análisis previo a la redacción

Antes de redactar una sección, analizar directamente las fuentes locales y presentar una propuesta conceptual resumida que incluya:

- Conceptos científicos que se propone incorporar.
- Fundamento de cada concepto.
- Localización verificable en el libro: edición, capítulo, sección y página.
- Pertinencia para la investigación.
- Justificación de fuentes complementarias, cuando sean necesarias.
- Distinción entre contenido explícito de las fuentes e inferencias del agente.

El autor deberá revisar y aprobar esta propuesta antes de comenzar la redacción.

## Procedimiento de redacción y revisión

- Desarrollar la memoria progresivamente, mediante secciones o bloques de extensión controlada.
- Antes de redactar una sección, establecer su propósito científico, alcance, estructura conceptual y fuentes bibliográficas.
- No redactar capítulos completos de manera autónoma sin una orientación previamente acordada.
- Someter cada bloque de texto a revisión crítica del autor, atendiendo tanto a la precisión científica como a la calidad de la expresión escrita.
- Considerar los textos generados por los agentes como borradores hasta que hayan sido revisados y aprobados.
- No modificar material previamente aprobado sin autorización explícita.
- Mantener una voz académica consistente, independientemente del modelo o agente utilizado.
- Cuando se establezcan fragmentos de referencia estilística aprobados por el autor, utilizarlos como orientación para las redacciones posteriores.
- Registrar en `ESTADO_TESIS.md` las decisiones científicas y editoriales relevantes.

## Revisión crítica y enfoque argumental

- **Revisión crítica bidireccional:** cuestionar fundamentadamente las correcciones del autor o de otros agentes cuando corresponda, evitando tanto la complacencia como las controversias artificiales.
- Rigor científico no equivale a exhaustividad descriptiva.
- Cada afirmación debe cumplir una función argumental.
- Las correcciones científicas deben integrarse naturalmente en la exposición, sin trasladar al texto definitivo las discusiones de su elaboración.
- La prudencia científica debe manifestarse en la precisión de las afirmaciones y no en la acumulación de reservas lingüísticas ni en la traslación de las discusiones internas al documento.
- Distinguir conocimientos establecidos, inferencias propias e hipótesis experimentales.
- Mantener trazabilidad bibliográfica verificable.
- Priorizar una redacción académica natural, directa y precisa.
- Presentar prioritariamente las contribuciones de los antecedentes. Antes de señalar una limitación, comprobar su respaldo en la fuente, su pertinencia respecto de los objetivos originales y su aporte a la tesis; no exigir retrospectivamente a otros trabajos todos nuestros criterios metodológicos ni convertir el estado del arte en un inventario de deficiencias.
- Examinar las aclaraciones procedentes de respuestas a objeciones internas (disponibilidad al emitir, publicación y calibración, ausencia de métricas, imposibilidad de certificar procedimientos, comparadores comunes, aislamiento de efectos o descarte de escenarios alternativos y justificación de decisiones futuras). Preservar el conocimiento metodológico en los registros y decidir si corresponde al marco teórico, la metodología, la discusión o los documentos internos, evitando su repetición defensiva en el estado del arte.

## Figuras y tablas científicas

- Las figuras científicas originales podrán reproducirse directamente cuando su construcción posea valor conceptual propio. Su adaptación deberá estar científicamente justificada y preservar el sentido de la representación original. No se redibujarán exclusivamente por razones estéticas.
- Las tablas de contenido factual se reconstruirán preferentemente en LaTeX, con atribución de sus fuentes.
- Toda figura y tabla deberá cumplir una función explícita dentro del desarrollo del texto.

## Control de versiones (Git)

- Registrar cambios completos con commits descriptivos en la rama `main`.
- **Prohibido:** ejecutar `git init`, `git reset --hard`, `git push --force` u otras operaciones destructivas.
- No configurar remotos ni enviar información a servicios externos sin autorización explícita.

## Sincronización entre Debian y `cluster`

Existen dos copias independientes del repositorio en la rama `main`, sin remoto central:

- **Debian:** `/home/dbaez/tesis_maestria`
- **`cluster`:** `/home/dbaez/tesis_maestria`

**Conectividad actual:** Debian puede acceder a `cluster` mediante SSH/SCP, pero la conexión SSH inversa (`cluster` → Debian) no está disponible actualmente.

### Procedimiento obligatorio

1. Antes de empezar, comprobar que el árbol de trabajo esté limpio (`git status`).
2. Incorporar los commits del otro equipo verificando integridad y usando siempre `git merge --ff-only` para garantizar ausencia de divergencias.
3. Si aparecen modificaciones locales sin confirmar, fallos de integridad, divergencias o conflictos, **detenerse e informar**. No sobrescribir ni resolver automáticamente.
4. Al finalizar una tarea, revisar los cambios (`git status`, `git diff`), crear un commit descriptivo y sincronizarlo con el otro equipo siguiendo el procedimiento correspondiente a la dirección.
5. Evitar ediciones simultáneas en ambas copias.
6. **Nunca** sincronizar la carpeta `.git` mediante `rsync`.

### 1. De `cluster` hacia Debian (SSH directo)

Reemplazar `<cluster>` por el alias SSH configurado (o `usuario@host`). En **Debian**:

```bash
cd /home/dbaez/tesis_maestria
git status
git fetch ssh://<cluster>/home/dbaez/tesis_maestria main
git merge --ff-only FETCH_HEAD
```

### 2. De Debian hacia `cluster` (Git Bundle + SCP)

Dado que `cluster` no puede iniciar conexión SSH hacia Debian, se transfiere un *bundle* de Git desde Debian y se integra en `cluster` verificando integridad y fast-forward.

**Paso A — En Debian (crear el bundle y enviarlo por SCP):**

```bash
cd /home/dbaez/tesis_maestria
git status
git bundle create /tmp/tesis_maestria.bundle main
git bundle verify /tmp/tesis_maestria.bundle
scp /tmp/tesis_maestria.bundle <cluster>:/tmp/tesis_maestria.bundle
rm -f /tmp/tesis_maestria.bundle
```

**Paso B — En `cluster` (verificar integridad e integrar sin divergencias):**

```bash
cd /home/dbaez/tesis_maestria
git status
git bundle verify /tmp/tesis_maestria.bundle
git fetch /tmp/tesis_maestria.bundle main
git merge --ff-only FETCH_HEAD
rm -f /tmp/tesis_maestria.bundle
```
