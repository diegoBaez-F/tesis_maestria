# Memoria de Tesis — Maestría en Ciencias de la Inteligencia Artificial (FIUNA)

Repositorio independiente para la redacción de la memoria de tesis en LaTeX, diseñado con rutas relativas para mantenerse sincronizable entre Debian y `cluster`.

> **Importante para agentes y colaboradores:** antes de realizar cambios, consultar siempre [`AGENTS.md`](AGENTS.md) (reglas de trabajo y sincronización) y [`ESTADO_TESIS.md`](ESTADO_TESIS.md) (continuidad científica y tareas pendientes).

## Estructura del proyecto

- `main.tex`: documento principal (estructura modular compilable con XeLaTeX y BibLaTeX/Biber).
- `capitulos/`: archivos `.tex` independientes por capítulo.
- `bibliografia/`: archivo `referencias.bib` gestionado con BibLaTeX y Biber.
- `figuras/`: figuras finales seleccionadas para la memoria.
- `tablas/`: archivos `.tex` de tablas reutilizables.
- `antecedentes/`: documentos y material de referencia para consulta.
- `notas/`: borradores, esquemas y notas de trabajo.
- `scripts/`: scripts auxiliares propios de la memoria (por ejemplo, limpieza o compilación).

## Requisitos

En Debian/Ubuntu, asegúrese de contar con XeLaTeX, Biber y soporte para español y BibLaTeX:

```bash
sudo apt install texlive-xetex texlive-bibtex-extra biber texlive-lang-spanish texlive-latex-extra latexmk
```

## Compilación

Desde la raíz del repositorio (`tesis_maestria/`):

### Opción 1: `latexmk` (recomendada)

```bash
latexmk -xelatex main.tex
```

Para limpiar archivos auxiliares:

```bash
latexmk -C
```

### Opción 2: secuencia manual con XeLaTeX y Biber

```bash
xelatex main.tex
biber main
xelatex main.tex
xelatex main.tex
```

## Mantenimiento y sincronización

- Utilizar siempre **rutas relativas** a la raíz del proyecto (por ejemplo, `capitulos/...`, `figuras/...`, `bibliografia/referencias.bib`).
- Mantener los archivos generados y auxiliares fuera del control de versiones (gestionados en `.gitignore`).
- No acoplar este repositorio directamente a rutas locales de repositorios experimentales; copiar o exportar explícitamente solo las figuras, tablas o datos finales que se incluyan en la memoria.
- Antes de sincronizar entre Debian y `cluster`, verificar el estado con `git status` y confirmar cambios en commits pequeños y descriptivos.
