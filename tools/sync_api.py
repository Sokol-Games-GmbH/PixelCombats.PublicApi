#!/usr/bin/env python3
"""Обновляет папку Api/ этого репозитория из клиента Pixel Combats.

Берёт C#-файлы из Assets/PixelCombats/Api/ указанной ревизии клиента
через `git show` / `git ls-tree` (без checkout) и кладёт их в Api/.
Файлы, которых в клиенте больше нет, удаляются.

Пропускаются: *.meta, папки bin/ и obj/, *.asmdef, link.xml,
AssemblyReference.cs и всё, что не *.cs.

Строки сравниваются без учёта окончаний строк; записываются с CRLF
(как остальные файлы рабочей копии), BOM сохраняется как в клиенте.

Примеры:
  python tools/sync_api.py
  python tools/sync_api.py --check
  python tools/sync_api.py --client C:/repos/PixelCombats/PixelCombatsClient --rev origin/main

Код выхода: 0 — всё совпадает или обновлено; 1 — --check нашёл различия;
2 — ошибка git.
"""
import argparse
import subprocess
import sys
from pathlib import Path

SRC_PREFIX = "Assets/PixelCombats/Api/"
SKIP_DIRS = {"bin", "obj"}
SKIP_NAMES = {"AssemblyReference.cs", "link.xml"}

REPO_ROOT = Path(__file__).resolve().parent.parent
DEST = REPO_ROOT / "Api"


def git(client, *args):
    result = subprocess.run(["git", "-C", client, *args], capture_output=True)
    if result.returncode != 0:
        sys.stderr.write(result.stderr.decode("utf-8", "replace"))
        sys.exit(2)
    return result.stdout


def wanted(rel):
    parts = rel.split("/")
    if any(p in SKIP_DIRS for p in parts[:-1]):
        return False
    name = parts[-1]
    return name.endswith(".cs") and name not in SKIP_NAMES


def normalize(data):
    """Убирает CR, чтобы сравнивать без учёта окончаний строк."""
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def to_crlf(data):
    return normalize(data).replace(b"\n", b"\r\n")


def main():
    # Консоль Windows (cp1252/cp866) не умеет кириллицу, а `python -I` не смотрит PYTHONIOENCODING.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Синхронизация Api/ из клиента Pixel Combats")
    ap.add_argument("--client", default="C:/repos/PixelCombats/PixelCombatsClient",
                    help="путь к git-репозиторию клиента")
    ap.add_argument("--rev", default="origin/main", help="ревизия клиента (по умолчанию origin/main)")
    ap.add_argument("--check", action="store_true",
                    help="только сравнить; код 1, если есть различия")
    args = ap.parse_args()

    commit = git(args.client, "rev-parse", "--short", args.rev).decode().strip()
    listing = git(args.client, "ls-tree", "-r", "-z", "--name-only", args.rev, "--", SRC_PREFIX)
    source = sorted(
        p[len(SRC_PREFIX):]
        for p in listing.decode("utf-8").split("\0")
        if p.startswith(SRC_PREFIX) and wanted(p[len(SRC_PREFIX):])
    )

    local = sorted(p.relative_to(DEST).as_posix() for p in DEST.rglob("*.cs")) if DEST.exists() else []

    added, changed, removed = [], [], []
    for rel in source:
        data = git(args.client, "show", f"{args.rev}:{SRC_PREFIX}{rel}")
        target = DEST / rel
        if not target.exists():
            added.append(rel)
        elif normalize(target.read_bytes()) != normalize(data):
            changed.append(rel)
        else:
            continue
        if not args.check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(to_crlf(data))

    for rel in local:
        if rel not in source:
            removed.append(rel)
            if not args.check:
                (DEST / rel).unlink()

    if not args.check:
        # убрать опустевшие папки
        for d in sorted((p for p in DEST.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()

    print(f"Клиент: {args.client} @ {args.rev} ({commit}); файлов в клиенте: {len(source)}")
    for label, items in (("добавлен", added), ("изменён", changed), ("удалён", removed)):
        for rel in items:
            print(f"  {label}: Api/{rel}")
    total = len(added) + len(changed) + len(removed)
    if total == 0:
        print("Api/ совпадает с клиентом.")
        return 0
    if args.check:
        print(f"Различий: {total}. Запустите tools/sync_api.py без --check.")
        return 1
    print(f"Обновлено файлов: {total}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
