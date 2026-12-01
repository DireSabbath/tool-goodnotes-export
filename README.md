> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Export a GoodNotes 5/6 `.goodnotes` file in one pass into three things:

1. **Notebook PDF with handwriting** (ink, highlighter, vector strokes)
2. **Original courseware PDFs that were imported** (the `%PDF` members of `attachments/` inside the archive)
3. **Lecture audio** (`.m4a` and similar; the suffix is chosen from the file header)

No actual courseware is committed to this repo. This is a conversion toolchain, not a notebook content library.

## Stack

| Layer | Choice |
| --- | --- |
| Language | Python 3.11+ |
| Parsing | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| Notebook PDF | The parser renders pages to SVG, then CairoSVG composes the multi-page PDF |
| Original courseware | Extract the `%PDF-` members from the zip, then use PyMuPDF to strip leading and trailing visually blank pages (`--keep-blank-pages` keeps them) |
| Audio | `GoodNotesDocument.export_audio`; the container is usually MPEG-4 (`ftyp`) |

A `.goodnotes` file is itself a zip: `notes/` holds protobuf page data, `attachments/` holds PDFs and audio. The original courseware in the attachments is sometimes padded with Letter-sized blank pages before and after the real slides; those are cropped by default so only pages with content remain.

## Install

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On Windows, CairoSVG needs Cairo on the machine. If `gn-export-pdf` or this script reports a missing DLL while composing the PDF, install the GTK3 runtime (which includes cairo), then reopen the terminal.

## Usage

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

Output is written next to the input file by default:

- `{file name}.pdf` — with handwriting
- `{file name}-original.pdf` — original courseware (with `-2`, `-3` when there are several; leading and trailing blank pages already removed by default)
- `{file name}-audio.m4a` — audio (with `-2` when there are several parts)

The upstream CLI can also be used directly:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Example verified on this machine

`3公司财务整体逻辑.goodnotes`: a 13-page PDF with handwriting + 13 pages of original courseware (the attachment originally had 77 pages; the leading and trailing Letter blank pages were cropped) + about 4 min 55 s of audio. The source file is not committed.
