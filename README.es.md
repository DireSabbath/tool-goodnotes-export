> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Exporta un archivo `.goodnotes` de GoodNotes 5/6 de una sola vez a tres cosas:

1. **PDF de apuntes con escritura a mano** (trazo, resaltador, trazos vectoriales)
2. **PDF de los materiales originales importados** (los `%PDF` de `attachments/` dentro del archivo)
3. **Audio de la clase** (`.m4a` y similares; la extensión se decide por la cabecera del archivo)

No se incluye material de curso concreto en el repositorio. Esto es una cadena de conversión, no una biblioteca de contenido de apuntes.

## Tecnologías

| Capa | Elección |
| --- | --- |
| Lenguaje | Python 3.11+ |
| Análisis | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| PDF de apuntes | El analizador convierte las páginas a SVG y CairoSVG compone el PDF de varias páginas |
| Material original | Se extraen los miembros `%PDF-` del zip y PyMuPDF recorta las páginas visualmente vacías del principio y del final (`--keep-blank-pages` las conserva) |
| Audio | `GoodNotesDocument.export_audio`; el contenedor suele ser MPEG-4 (`ftyp`) |

Un `.goodnotes` es en sí un zip: `notes/` contiene los datos de página en protobuf y `attachments/` contiene los PDF y el audio. El material original de los adjuntos a veces lleva páginas en blanco tamaño Letter antes y después de las diapositivas reales; por defecto se recortan y solo quedan las páginas con contenido.

## Instalación

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En Windows, CairoSVG necesita Cairo en la máquina. Si `gn-export-pdf` o este script informan de una DLL ausente al componer el PDF, instala el runtime de GTK3 (que incluye cairo) y vuelve a abrir la terminal.

## Uso

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

Por defecto se escribe junto al archivo de entrada:

- `{nombre de archivo}.pdf`: con escritura a mano
- `{nombre de archivo}-original.pdf`: material original (con `-2`, `-3` si hay varios; las páginas en blanco del principio y del final ya se han quitado por defecto)
- `{nombre de archivo}-audio.m4a`: audio (con `-2` si hay varias partes)

También se puede usar directamente la CLI de origen:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Ejemplo verificado en esta máquina

`3公司财务整体逻辑.goodnotes`: PDF de 13 páginas con escritura a mano + 13 páginas de material original (el adjunto tenía 77 páginas; se recortaron las páginas en blanco Letter del principio y del final) + unos 4 min 55 s de audio. El archivo de origen no se incluye en el repositorio.
