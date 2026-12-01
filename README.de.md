> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Exportiert eine `.goodnotes`-Datei von GoodNotes 5/6 in einem Durchgang in drei Dinge:

1. **Notiz-PDF mit Handschrift** (Tinte, Textmarker, Vektorstriche)
2. **PDF der importierten Original-Vorlesungsunterlagen** (die `%PDF`-Einträge in `attachments/` im Archiv)
3. **Vorlesungsaudio** (`.m4a` und ähnlich; die Endung wird aus dem Dateikopf bestimmt)

Es werden keine konkreten Unterlagen ins Repository eingecheckt. Dies ist eine Konvertierungs-Toolchain, keine Sammlung von Notizinhalten.

## Technik

| Ebene | Wahl |
| --- | --- |
| Sprache | Python 3.11+ |
| Parsing | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| Notiz-PDF | Der Parser rendert die Seiten als SVG, danach setzt CairoSVG daraus das mehrseitige PDF zusammen |
| Original-Unterlagen | Die `%PDF-`-Einträge werden aus dem Zip entpackt, danach entfernt PyMuPDF die optisch leeren Seiten am Anfang und Ende (`--keep-blank-pages` behält sie) |
| Audio | `GoodNotesDocument.export_audio`; der Container ist meist MPEG-4 (`ftyp`) |

Eine `.goodnotes`-Datei ist selbst ein Zip: `notes/` enthält die Seiten-Daten als protobuf, `attachments/` enthält PDFs und Audio. Die Original-Unterlagen in den Anhängen haben manchmal leere Letter-Seiten vor und nach den eigentlichen Folien; sie werden standardmäßig abgeschnitten, sodass nur Seiten mit Inhalt bleiben.

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Unter Windows braucht CairoSVG ein lokales Cairo. Meldet `gn-export-pdf` oder dieses Skript beim Zusammensetzen des PDFs eine fehlende DLL, installiere die GTK3-Laufzeit (enthält cairo) und öffne das Terminal neu.

## Verwendung

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

Die Ausgabe landet standardmäßig neben der Eingabedatei:

- `{Dateiname}.pdf` — mit Handschrift
- `{Dateiname}-original.pdf` — Original-Unterlagen (bei mehreren mit `-2`, `-3`; leere Seiten am Anfang und Ende sind standardmäßig schon entfernt)
- `{Dateiname}-audio.m4a` — Audio (bei mehreren Teilen mit `-2`)

Die CLI des Upstream-Projekts lässt sich auch direkt nutzen:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Auf dieser Maschine geprüftes Beispiel

`3公司财务整体逻辑.goodnotes`: 13-seitiges PDF mit Handschrift + 13 Seiten Original-Unterlagen (der Anhang hatte ursprünglich 77 Seiten; die leeren Letter-Seiten am Anfang und Ende wurden entfernt) + etwa 4 min 55 s Audio. Die Quelldatei wird nicht eingecheckt.
