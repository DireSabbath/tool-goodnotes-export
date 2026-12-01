> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

Экспортирует файл `.goodnotes` из GoodNotes 5/6 за один проход в три вещи:

1. **PDF заметок с рукописью** (чернила, маркер, векторные штрихи)
2. **PDF исходных материалов, которые были импортированы** (элементы `%PDF` в `attachments/` внутри архива)
3. **Аудиозапись лекции** (`.m4a` и подобные; расширение определяется по заголовку файла)

Конкретные учебные материалы в репозиторий не попадают. Это цепочка преобразования, а не библиотека содержимого заметок.

## Стек

| Слой | Выбор |
| --- | --- |
| Язык | Python 3.11+ |
| Разбор | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| PDF заметок | Парсер рендерит страницы в SVG, затем CairoSVG собирает многостраничный PDF |
| Исходные материалы | Из zip извлекаются элементы `%PDF-`, затем PyMuPDF убирает визуально пустые страницы в начале и в конце (`--keep-blank-pages` их сохраняет) |
| Аудио | `GoodNotesDocument.export_audio`; контейнер обычно MPEG-4 (`ftyp`) |

Файл `.goodnotes` сам по себе является zip: в `notes/` лежат данные страниц в protobuf, в `attachments/` — PDF и аудио. В исходных материалах из вложений иногда есть пустые страницы формата Letter до и после настоящих слайдов; по умолчанию они обрезаются, и остаются только страницы с содержимым.

## Установка

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

В Windows для CairoSVG нужен локальный Cairo. Если `gn-export-pdf` или этот скрипт сообщает об отсутствующей DLL при сборке PDF, установите среду выполнения GTK3 (в неё входит cairo) и откройте терминал заново.

## Использование

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

По умолчанию результат пишется рядом с входным файлом:

- `{имя файла}.pdf` — с рукописью
- `{имя файла}-original.pdf` — исходные материалы (при нескольких файлах `-2`, `-3`; пустые страницы в начале и конце уже удалены по умолчанию)
- `{имя файла}-audio.m4a` — аудио (при нескольких частях `-2`)

Можно также использовать CLI вышестоящего проекта напрямую:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## Пример, проверенный на этой машине

`3公司财务整体逻辑.goodnotes`: PDF на 13 страниц с рукописью + 13 страниц исходных материалов (во вложении было 77 страниц; пустые страницы Letter в начале и конце обрезаны) + около 4 мин 55 с аудио. Исходный файл в репозиторий не добавлен.
