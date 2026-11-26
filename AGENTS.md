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
