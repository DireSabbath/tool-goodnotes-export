> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

GoodNotes 5/6 の `.goodnotes` を一度に次の 3 つへ書き出します。

1. **手書き入りのノート PDF**（ペン、蛍光ペン、ベクター筆跡）
2. **取り込んだ元の講義資料 PDF**（アーカイブ内 `attachments/` の `%PDF`）
3. **講義音声**（`.m4a` など。拡張子はファイルヘッダーから判定）

具体的な講義資料はリポジトリに入れません。これは変換ツールチェーンであり、ノート内容のライブラリではありません。

## 技術スタック

| 層 | 選択 |
| --- | --- |
| 言語 | Python 3.11+ |
| 解析 | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes)（pip：`goodnotes-document-parser` / `goodnotes_re`） |
| ノート PDF | パーサーがページを SVG に描画し、CairoSVG で複数ページの PDF に合成 |
| 元の講義資料 | zip から `%PDF-` メンバーを取り出し、PyMuPDF で前後の見た目上の空白ページを削除（`--keep-blank-pages` で保持） |
| 音声 | `GoodNotesDocument.export_audio`。コンテナは主に MPEG-4 (`ftyp`) |

`.goodnotes` 自体が zip です。`notes/` に protobuf のページデータ、`attachments/` に PDF と音声が入っています。添付の元資料は、実際のスライドの前後に Letter サイズの空白ページが入っていることがあり、既定では切り落として中身のあるページだけを残します。

## インストール

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Windows では CairoSVG にローカルの Cairo が必要です。`gn-export-pdf` やこのスクリプトが PDF 合成時に DLL 不足を報告する場合は、GTK3 ランタイム（cairo を含む）を入れてからターミナルを開き直してください。

## 使い方

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

既定では入力ファイルと同じディレクトリに書き出します。

- `{ファイル名}.pdf` — 手書き入り
- `{ファイル名}-original.pdf` — 元の講義資料（複数ある場合は `-2`、`-3`。前後の空白ページは既定で削除済み）
- `{ファイル名}-audio.m4a` — 音声（複数ある場合は `-2`）

上流の CLI を直接使うこともできます。

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## このマシンで確認済みの例

`3公司财务整体逻辑.goodnotes`：手書き入り 13 ページの PDF + 元の講義資料 13 ページ（添付は元々 77 ページで、前後の Letter 空白ページを削除済み）+ 約 4 分 55 秒の音声。元ファイルはリポジトリに入れていません。
