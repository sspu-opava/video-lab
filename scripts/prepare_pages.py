#!/usr/bin/env python3
"""Prepare a clean, self-contained GitHub Pages tree in dist/."""

from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"


def ignore_build_files(directory: str, names: list[str]) -> set[str]:
    return {
        name
        for name in names
        if name in {".git", "__pycache__"} or name.endswith((".pyc", ".pyo"))
    }


def assert_no_links(source: Path) -> None:
    for path in source.rglob("*"):
        if path.is_symlink():
            raise RuntimeError(f"GitHub Pages balíček nepřebírá symbolický odkaz: {path}")


def main() -> None:
    root = ROOT.resolve()
    output = OUTPUT
    if output.exists():
        if output.is_symlink() or output.resolve().parent != root:
            raise RuntimeError(f"Odmítám čistit cestu mimo výstupní složku: {output}")
        shutil.rmtree(output)
    output.mkdir(parents=True)

    required = [ROOT / "index.html", ROOT / "assets" / "site.css"]
    for path in required:
        if not path.is_file():
            raise FileNotFoundError(f"Chybí soubor webu: {path.relative_to(ROOT)}")

    labs = sorted(path for path in ROOT.glob("LAB-*") if path.is_dir())
    if len(labs) != 10:
        raise RuntimeError(f"Očekávalo se 10 lekcí LAB-01 až LAB-10, nalezeno {len(labs)}.")

    shutil.copy2(ROOT / "index.html", output / "index.html")
    shutil.copytree(ROOT / "assets", output / "assets", ignore=ignore_build_files)
    for lab in labs:
        assert_no_links(lab)
        shutil.copytree(lab, output / lab.name, ignore=ignore_build_files)

    print(f"Připraveno: {output.relative_to(ROOT)} ({len(labs)} lekcí).")


if __name__ == "__main__":
    main()
