> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

GoodNotes 5/6의 `.goodnotes` 파일을 한 번에 세 가지로 내보냅니다.

1. **필기가 포함된 노트 PDF** (펜, 형광펜, 벡터 필기)
2. **가져온 원본 강의자료 PDF** (아카이브 안 `attachments/`의 `%PDF`)
3. **수업 녹음** (`.m4a` 등, 파일 헤더로 확장자 판별)

구체적인 강의자료는 저장소에 넣지 않습니다. 이것은 변환 도구 체인이지 노트 내용 라이브러리가 아닙니다.

## 기술 스택

| 계층 | 선택 |
| --- | --- |
| 언어 | Python 3.11+ |
| 파싱 | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| 노트 PDF | 파서가 페이지를 SVG로 렌더링하고 CairoSVG가 여러 페이지 PDF로 합성 |
| 원본 강의자료 | zip에서 `%PDF-` 멤버를 추출한 뒤 PyMuPDF로 앞뒤의 시각적 빈 페이지를 제거 (`--keep-blank-pages`로 유지 가능) |
| 녹음 | `GoodNotesDocument.export_audio`, 컨테이너는 주로 MPEG-4 (`ftyp`) |

`.goodnotes` 자체가 zip입니다. `notes/`에는 protobuf 페이지 데이터가, `attachments/`에는 PDF와 오디오가 들어 있습니다. 첨부된 원본 자료는 실제 슬라이드 앞뒤에 Letter 크기 빈 페이지가 붙어 있는 경우가 있는데, 기본적으로 잘라내고 내용이 있는 페이지만 남깁니다.

## 설치

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Windows에서 CairoSVG는 로컬 Cairo가 필요합니다. `gn-export-pdf`나 이 스크립트가 PDF 합성 시 DLL 누락을 보고하면 GTK3 런타임(cairo 포함)을 설치한 뒤 터미널을 다시 여세요.

## 사용법

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

기본적으로 입력 파일과 같은 디렉터리에 씁니다.

- `{파일명}.pdf` — 필기 포함
- `{파일명}-original.pdf` — 원본 강의자료 (여러 개면 `-2`, `-3`; 앞뒤 빈 페이지는 기본적으로 제거됨)
- `{파일명}-audio.m4a` — 녹음 (여러 개면 `-2`)

업스트림 CLI를 직접 사용할 수도 있습니다.

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## 이 머신에서 확인한 예

`3公司财务整体逻辑.goodnotes`: 필기 포함 13페이지 PDF + 원본 강의자료 13페이지 (첨부는 원래 77페이지였고 앞뒤 Letter 빈 페이지를 잘라냄) + 약 4분 55초 녹음. 원본 파일은 저장소에 넣지 않습니다.
