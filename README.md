# goodnotes-export

> [English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

把 GoodNotes 5/6 的 `.goodnotes` 一次性导出成三样东西：

1. **带手写的笔记 PDF**（圈画、荧光笔、矢量笔迹）
2. **导入过的原课件 PDF**（archive 里 `attachments/` 中的 `%PDF`）
3. **课堂录音**（`.m4a` 等，按文件头判断后缀）

不把具体课件打进仓库。这是转换技术栈，不是笔记内容库。

## 技术栈

| 层 | 选择 |
| --- | --- |
| 语言 | Python 3.11+ |
| 解析 | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes)（pip：`goodnotes-document-parser` / `goodnotes_re`） |
| 笔记 PDF | 解析器把页面渲成 SVG，再经 CairoSVG 合成多页 PDF |
| 原课件 | 从 zip 抽出 `%PDF-` 成员后，用 PyMuPDF 去掉首尾视觉空白页（`--keep-blank-pages` 可保留） |
| 录音 | `GoodNotesDocument.export_audio`，容器多为 MPEG-4 (`ftyp`) |

`.goodnotes` 本身是 zip：`notes/` 里是 protobuf 页数据，`attachments/` 里是 PDF / 音频。附件里的原课件有时会在真正的幻灯片前后垫 Letter 空白页，默认裁掉，只留下有内容的页面。

## 安装

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Windows 上 CairoSVG 需要本机有 Cairo。若 `gn-export-pdf` / 本脚本在合成 PDF 时报缺 DLL，先装 GTK3 运行库（含 cairo），再重开终端。

## 用法

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

默认写到输入文件同目录：

- `{文件名}.pdf` — 带手写
- `{文件名}-original.pdf` — 原课件（多份则 `-2`、`-3`；默认已去掉首尾空白页）
- `{文件名}-audio.m4a` — 录音（多段则 `-2`）

也可直接用上游 CLI：

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## 本机验证过的例子

`3公司财务整体逻辑.goodnotes`：13 页带手写 PDF + 13 页原课件（附件里原为 77 页，首尾 Letter 空白页已裁掉）+ 约 4 分 55 秒录音。源文件不入库。
