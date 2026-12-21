"""Build a PDF in the document's build/ directory."""

import argparse
from pathlib import Path
import re
import subprocess


CONFIG = Path(__file__).resolve().parents[1] / "config" / "latexmk"
ENGINES = ("platex", "uplatex", "lualatex", "pdflatex")
PROGRAM = re.compile(rb"^\s*%\s*!tex\s+program\s*=\s*([\w-]+)", re.IGNORECASE)


def document_engine(source):
    # Old manuscripts predate magic comments and use the DVI workflow.
    with source.open("rb") as stream:
        for line in stream:
            line = line.removeprefix(b"\xef\xbb\xbf").strip()
            if line and not line.startswith(b"%"):
                break
            match = PROGRAM.match(line)
            if match:
                return match[1].decode("ascii").lower()
    return "platex"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Root .tex file")
    parser.add_argument("--engine", choices=ENGINES, help="Override %% !TeX program")
    args = parser.parse_args()
    source = args.source.resolve()
    if not source.is_file() or source.suffix.lower() != ".tex":
        parser.error(f"Expected an existing .tex file: {source}")
    engine = args.engine or document_engine(source)
    if engine not in ENGINES:
        parser.error(f"Unsupported program {engine!r}. Use --engine to select a profile.")

    command = [
        "latexmk", "-norc", "-r", str(CONFIG / f"{engine}.rc"),
        "-outdir=build", "-synctex=1", "-interaction=nonstopmode",
        "-halt-on-error", "-file-line-error", "./" + source.name,
    ]
    print(f"Building {source} ({engine})", flush=True)
    result = subprocess.run(command, cwd=source.parent)
    if result.returncode:
        return result.returncode
    pdf = source.parent / "build" / source.with_suffix(".pdf").name
    if not pdf.is_file() or not pdf.stat().st_size:
        parser.error(f"Missing or empty output: {pdf}")
    print(f"Output: {pdf}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
