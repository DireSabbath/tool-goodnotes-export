> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Exporta um arquivo `.goodnotes` do GoodNotes 5/6 de uma só vez para três coisas:

1. **PDF de anotações com manuscrito** (tinta, marca-texto, traços vetoriais)
2. **PDFs dos materiais originais importados** (os `%PDF` de `attachments/` dentro do arquivo)
3. **Áudio da aula** (`.m4a` e similares; a extensão é definida pelo cabeçalho do arquivo)

Nenhum material de curso concreto é versionado neste repositório. Isto é uma cadeia de conversão, não uma biblioteca de conteúdo de anotações.

## Tecnologias

| Camada | Escolha |
| --- | --- |
| Linguagem | Python 3.11+ |
| Análise | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| PDF de anotações | O analisador renderiza as páginas em SVG e o CairoSVG compõe o PDF de várias páginas |
| Material original | Os membros `%PDF-` são extraídos do zip e o PyMuPDF remove as páginas visualmente em branco do início e do fim (`--keep-blank-pages` as mantém) |
| Áudio | `GoodNotesDocument.export_audio`; o contêiner costuma ser MPEG-4 (`ftyp`) |

Um `.goodnotes` é ele próprio um zip: `notes/` guarda os dados de página em protobuf e `attachments/` guarda os PDFs e o áudio. O material original nos anexos às vezes tem páginas em branco tamanho Letter antes e depois dos slides reais; por padrão elas são cortadas, deixando só as páginas com conteúdo.

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No Windows, o CairoSVG precisa de Cairo na máquina. Se `gn-export-pdf` ou este script reportar DLL ausente ao compor o PDF, instale o runtime GTK3 (que inclui cairo) e reabra o terminal.

## Uso

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

A saída é gravada ao lado do arquivo de entrada por padrão:

- `{nome do arquivo}.pdf` — com manuscrito
- `{nome do arquivo}-original.pdf` — material original (com `-2`, `-3` quando há vários; as páginas em branco do início e do fim já foram removidas por padrão)
- `{nome do arquivo}-audio.m4a` — áudio (com `-2` quando há várias partes)

A CLI do projeto upstream também pode ser usada diretamente:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Exemplo verificado nesta máquina

`3公司财务整体逻辑.goodnotes`: PDF de 13 páginas com manuscrito + 13 páginas de material original (o anexo tinha 77 páginas; as páginas em branco Letter do início e do fim foram cortadas) + cerca de 4 min 55 s de áudio. O arquivo de origem não é versionado.
