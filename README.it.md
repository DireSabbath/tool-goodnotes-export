> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Esporta un file `.goodnotes` di GoodNotes 5/6 in un solo passaggio in tre cose:

1. **PDF degli appunti con la scrittura a mano** (inchiostro, evidenziatore, tratti vettoriali)
2. **PDF dei materiali originali importati** (i `%PDF` in `attachments/` nell'archivio)
3. **Audio della lezione** (`.m4a` e simili; l'estensione si deduce dall'intestazione del file)

Nessun materiale didattico concreto viene versionato in questo repository. È una catena di conversione, non una libreria di contenuti di appunti.

## Stack

| Livello | Scelta |
| --- | --- |
| Linguaggio | Python 3.11+ |
| Analisi | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| PDF degli appunti | Il parser rende le pagine in SVG, poi CairoSVG compone il PDF multipagina |
| Materiali originali | Si estraggono i membri `%PDF-` dallo zip, poi PyMuPDF rimuove le pagine visivamente vuote all'inizio e alla fine (`--keep-blank-pages` le conserva) |
| Audio | `GoodNotesDocument.export_audio`; il contenitore è di solito MPEG-4 (`ftyp`) |

Un `.goodnotes` è esso stesso uno zip: `notes/` contiene i dati di pagina in protobuf, `attachments/` contiene PDF e audio. I materiali originali negli allegati a volte hanno pagine bianche formato Letter prima e dopo le vere diapositive; per impostazione predefinita vengono ritagliate, lasciando solo le pagine con contenuto.

## Installazione

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Su Windows CairoSVG richiede Cairo sulla macchina. Se `gn-export-pdf` o questo script segnalano una DLL mancante durante la composizione del PDF, installa il runtime GTK3 (che include cairo) e riapri il terminale.

## Uso

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

Per impostazione predefinita l'output viene scritto accanto al file di input:

- `{nome file}.pdf` — con la scrittura a mano
- `{nome file}-original.pdf` — materiali originali (con `-2`, `-3` se sono più di uno; le pagine bianche iniziali e finali sono già rimosse per impostazione predefinita)
- `{nome file}-audio.m4a` — audio (con `-2` se ci sono più parti)

Si può anche usare direttamente la CLI del progetto a monte:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Esempio verificato su questa macchina

`3公司财务整体逻辑.goodnotes`: PDF di 13 pagine con la scrittura a mano + 13 pagine di materiali originali (l'allegato era di 77 pagine; le pagine bianche Letter iniziali e finali sono state ritagliate) + circa 4 min 55 s di audio. Il file di origine non è versionato.
