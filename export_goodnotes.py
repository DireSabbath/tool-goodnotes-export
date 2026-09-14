"""Export a GoodNotes 5/6 archive into annotated PDF, attached PDFs, and audio."""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

import pymupdf
from goodnotes_re import GoodNotesDocument, write_pdf


AUDIO_SUFFIX = {
    b"ftyp": ".m4a",
    b"ID3": ".mp3",
    b"RIFF": ".wav",
    b"OggS": ".ogg",
}


def _audio_suffix(data: bytes) -> str:
    if data[4:8] == b"ftyp":
        return ".m4a"
    for magic, suffix in AUDIO_SUFFIX.items():
        if data.startswith(magic):
            return suffix
    if data[:2] in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2"):
        return ".mp3"
    return ".bin"


def _unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem, suffix = path.stem, path.suffix
    for i in range(2, 1000):
        candidate = path.with_name(f"{stem}-{i}{suffix}")
        if not candidate.exists():
            return candidate
    raise FileExistsError(f"too many existing files for {path}")


def export_annotated_pdf(document: GoodNotesDocument, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    return write_pdf(document, dest, parse_all=True)


def _page_is_blank(page: pymupdf.Page, threshold: float = 0.005) -> bool:
    if page.get_images() or page.get_text().strip():
        return False
    pix = page.get_pixmap(matrix=pymupdf.Matrix(0.2, 0.2), colorspace=pymupdf.csGRAY)
    total = max(pix.width * pix.height, 1)
    nonwhite = sum(1 for b in pix.samples if b < 248)
    return (nonwhite / total) < threshold


def strip_leading_trailing_blank_pages(pdf_path: Path) -> Path:
    """Drop visually empty pages at the start and end of an attached original PDF."""
    doc = pymupdf.open(pdf_path)
    blanks = [_page_is_blank(page) for page in doc]
    n = len(blanks)
    start = 0
    while start < n and blanks[start]:
        start += 1
    end = n - 1
    while end >= start and blanks[end]:
        end -= 1

    if start == 0 and end == n - 1:
        doc.close()
        return pdf_path
    if end < start:
        doc.close()
        return pdf_path

    out = pymupdf.open()
    out.insert_pdf(doc, from_page=start, to_page=end)
    tmp = pdf_path.with_name(pdf_path.stem + ".stripped.tmp.pdf")
    out.save(tmp, deflate=True, garbage=4)
    out.close()
    doc.close()
    tmp.replace(pdf_path)
    return pdf_path


def export_attached_pdfs(
    archive: Path,
    dest_dir: Path,
    stem: str,
    strip_blanks: bool = True,
) -> list[Path]:
    written: list[Path] = []
    with zipfile.ZipFile(archive) as zf:
        pdfs = []
        for info in zf.infolist():
            if info.is_dir() or not info.filename.startswith("attachments/"):
                continue
            with zf.open(info) as fh:
                head = fh.read(5)
            if head == b"%PDF-":
                pdfs.append(info)
        pdfs.sort(key=lambda item: item.file_size, reverse=True)
        for index, info in enumerate(pdfs):
            suffix = "" if index == 0 else f"-{index + 1}"
            out = _unique_path(dest_dir / f"{stem}-original{suffix}.pdf")
            out.write_bytes(zf.read(info.filename))
            if strip_blanks:
                strip_leading_trailing_blank_pages(out)
            written.append(out)
    return written


def export_recordings(document: GoodNotesDocument, dest_dir: Path, stem: str) -> list[Path]:
    written: list[Path] = []
    recordings = [r for r in document.recordings() if not r.is_deleted]
    for index, rec in enumerate(recordings):
        data = document.read_audio(rec)
        suffix = _audio_suffix(data)
        tag = "" if index == 0 else f"-{index + 1}"
        out = _unique_path(dest_dir / f"{stem}-audio{tag}{suffix}")
        document.export_audio(rec, out)
        written.append(out)
    return written


def export_all(
    source: Path,
    dest_dir: Path,
    strip_blanks: bool = True,
) -> dict[str, list[Path] | Path]:
    dest_dir.mkdir(parents=True, exist_ok=True)
    stem = source.stem
    annotated = dest_dir / f"{stem}.pdf"
    with GoodNotesDocument.open(source) as document:
        notes_pdf = export_annotated_pdf(document, annotated)
        audio_paths = export_recordings(document, dest_dir, stem)
    originals = export_attached_pdfs(source, dest_dir, stem, strip_blanks=strip_blanks)
    return {"notes_pdf": notes_pdf, "original_pdfs": originals, "audio": audio_paths}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Export GoodNotes notes PDF, original attached PDFs, and classroom audio."
    )
    parser.add_argument("document", type=Path, help="Path to a .goodnotes file")
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=None,
        help="Output directory (default: same folder as the input file)",
    )
    parser.add_argument(
        "--keep-blank-pages",
        action="store_true",
        help="Keep leading/trailing blank pages in attached original PDFs",
    )
    args = parser.parse_args(argv)

    source = args.document.expanduser().resolve()
    if not source.is_file():
        print(f"not found: {source}", file=sys.stderr)
        return 1

    dest_dir = (args.output_dir or source.parent).expanduser().resolve()
    result = export_all(source, dest_dir, strip_blanks=not args.keep_blank_pages)
    print(f"notes pdf: {result['notes_pdf']}")
    for path in result["original_pdfs"]:
        print(f"original pdf: {path}")
    for path in result["audio"]:
        print(f"audio: {path}")
    if not result["original_pdfs"]:
        print("original pdf: (none)")
    if not result["audio"]:
        print("audio: (none)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
