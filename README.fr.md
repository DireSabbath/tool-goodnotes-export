> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Exporte un fichier `.goodnotes` de GoodNotes 5/6 en une seule passe vers trois choses :

1. **PDF de notes avec l'écriture manuscrite** (encre, surligneur, tracés vectoriels)
2. **PDF des supports de cours d'origine importés** (les `%PDF` de `attachments/` dans l'archive)
3. **Audio du cours** (`.m4a` et similaires ; l'extension est déduite de l'en-tête du fichier)

Aucun support de cours concret n'est versionné dans ce dépôt. C'est une chaîne de conversion, pas une bibliothèque de contenu de notes.

## Pile technique

| Couche | Choix |
| --- | --- |
| Langage | Python 3.11+ |
| Analyse | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip : `goodnotes-document-parser` / `goodnotes_re`) |
| PDF de notes | L'analyseur rend les pages en SVG, puis CairoSVG compose le PDF multipage |
| Supports d'origine | Les membres `%PDF-` sont extraits du zip, puis PyMuPDF supprime les pages visuellement vides au début et à la fin (`--keep-blank-pages` les conserve) |
| Audio | `GoodNotesDocument.export_audio` ; le conteneur est le plus souvent MPEG-4 (`ftyp`) |

Un fichier `.goodnotes` est lui-même un zip : `notes/` contient les données de page en protobuf, `attachments/` contient les PDF et l'audio. Les supports d'origine des pièces jointes comportent parfois des pages blanches au format Letter avant et après les vraies diapositives ; elles sont rognées par défaut pour ne garder que les pages avec du contenu.

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Sous Windows, CairoSVG nécessite Cairo sur la machine. Si `gn-export-pdf` ou ce script signale une DLL manquante lors de la composition du PDF, installez le runtime GTK3 (qui contient cairo), puis rouvrez le terminal.

## Utilisation

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

La sortie est écrite à côté du fichier d'entrée par défaut :

- `{nom du fichier}.pdf` — avec l'écriture manuscrite
- `{nom du fichier}-original.pdf` — supports d'origine (avec `-2`, `-3` s'il y en a plusieurs ; les pages blanches du début et de la fin sont déjà retirées par défaut)
- `{nom du fichier}-audio.m4a` — audio (avec `-2` s'il y a plusieurs parties)

La CLI du projet amont peut aussi être utilisée directement :

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Exemple vérifié sur cette machine

`3公司财务整体逻辑.goodnotes` : PDF de 13 pages avec l'écriture manuscrite + 13 pages de supports d'origine (la pièce jointe comptait 77 pages à l'origine ; les pages blanches Letter du début et de la fin ont été rognées) + environ 4 min 55 s d'audio. Le fichier source n'est pas versionné.
