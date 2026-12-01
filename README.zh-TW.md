> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

把 GoodNotes 5/6 的 `.goodnotes` 一次匯出成三樣東西：

1. **帶手寫的筆記 PDF**（圈畫、螢光筆、向量筆跡）
2. **匯入過的原課件 PDF**（archive 裡 `attachments/` 中的 `%PDF`）
3. **課堂錄音**（`.m4a` 等，依檔案頭判斷副檔名）

不把具體課件放進倉庫。這是轉換技術棧，不是筆記內容庫。

## 技術棧

| 層 | 選擇 |
| --- | --- |
| 語言 | Python 3.11+ |
| 解析 | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes)（pip：`goodnotes-document-parser` / `goodnotes_re`） |
| 筆記 PDF | 解析器把頁面轉成 SVG，再經 CairoSVG 合成多頁 PDF |
| 原課件 | 從 zip 抽出 `%PDF-` 成員後，用 PyMuPDF 去掉首尾視覺空白頁（`--keep-blank-pages` 可保留） |
| 錄音 | `GoodNotesDocument.export_audio`，容器多為 MPEG-4 (`ftyp`) |

`.goodnotes` 本身是 zip：`notes/` 裡是 protobuf 頁資料，`attachments/` 裡是 PDF / 音訊。附件裡的原課件有時會在真正的投影片前後墊 Letter 空白頁，預設裁掉，只留下有內容的頁面。

## 安裝

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Windows 上 CairoSVG 需要本機有 Cairo。若 `gn-export-pdf` / 本腳本在合成 PDF 時回報缺少 DLL，先裝 GTK3 執行階段（含 cairo），再重開終端機。

## 用法

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

預設寫到輸入檔同目錄：

- `{檔名}.pdf` — 帶手寫
- `{檔名}-original.pdf` — 原課件（多份則 `-2`、`-3`；預設已去掉首尾空白頁）
- `{檔名}-audio.m4a` — 錄音（多段則 `-2`）

也可直接用上游 CLI：

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## 本機驗證過的例子

`3公司财务整体逻辑.goodnotes`：13 頁帶手寫 PDF + 13 頁原課件（附件裡原為 77 頁，首尾 Letter 空白頁已裁掉）+ 約 4 分 55 秒錄音。原始檔不進倉庫。
