"""File and directory utility functions."""

import os
import shutil
import hashlib
from pathlib import Path
from typing import Iterator


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def safe_delete(path: str | Path) -> bool:
    p = Path(path)
    if not p.exists():
        return False
    if p.is_file():
        p.unlink()
    else:
        shutil.rmtree(p)
    return True


def file_hash(path: str | Path, algorithm: str = "sha256", chunk: int = 65536) -> str:
    h = hashlib.new(algorithm)
    with Path(path).open("rb") as f:
        while True:
            data = f.read(chunk)
            if not data:
                break
            h.update(data)
    return h.hexdigest()


def walk_files(directory: str | Path, pattern: str = "*") -> Iterator[Path]:
    yield from Path(directory).rglob(pattern)


def split_path(path: str | Path) -> list[str]:
    parts: list[str] = []
    p = Path(path).resolve()
    while p.parent != p:
        parts.insert(0, p.name)
        p = p.parent
    parts.insert(0, p.root if p.root else str(p))
    return parts


def get_size(path: str | Path) -> int:
    p = Path(path)
    if p.is_file():
        return p.stat().st_size
    total = 0
    for f in p.rglob("*"):
        if f.is_file():
            total += f.stat().st_size
    return total
