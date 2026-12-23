#!/usr/bin/env python3
"""Обновляет папку Api/ этого репозитория из клиента Pixel Combats.

Берёт C#-файлы из Assets/PixelCombats/Api/ указанной ревизии клиента
через `git show` / `git ls-tree` (без checkout) и кладёт их в Api/.
Файлы, которых в клиенте больше нет, удаляются.

Пропускаются: *.meta, папки bin/ и obj/, *.asmdef, link.xml,
AssemblyReference.cs и всё, что не *.cs.

Строки сравниваются без учёта окончаний строк; записываются с LF
(как велит .gitattributes), BOM сохраняется как в клиенте.

После копирования пишет Api/CLIENT_REVISION: коммит клиента, его версию
(bundleVersion из ProjectSettings/ProjectSettings.asset этой ревизии) и sha256
каждого файла Api/ (sha256 считается от текста с LF, поэтому не зависит от
окончаний строк в рабочей копии). Руками этот файл не правят.

Примеры:
  python tools/sync_api.py --verify-stamp       # клиент не нужен: Api/ == Api/CLIENT_REVISION?
  python tools/sync_api.py --client <папка клиента>
  python tools/sync_api.py --client <папка клиента> --check
  python tools/sync_api.py --client <папка клиента> --check --fetch   # сначала git fetch в клиенте

Вместо --client можно задать переменную окружения PC_CLIENT_REPO.

Код выхода: 0 — всё совпадает или обновлено; 1 — --check или --verify-stamp
нашёл различия; 2 — ошибка git или не указан репозиторий клиента.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

SRC_PREFIX = "Assets/PixelCombats/Api/"
SKIP_DIRS = {"bin", "obj"}
SKIP_NAMES = {"AssemblyReference.cs", "link.xml", "ScriptCallGuard.cs"}

REPO_ROOT = Path(__file__).resolve().parent.parent
DEST = REPO_ROOT / "Api"
STAMP = DEST / "CLIENT_REVISION"
VERSION_FILE = "ProjectSettings/ProjectSettings.asset"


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


def sha256(data):
    return hashlib.sha256(normalize(data)).hexdigest()


def local_files():
    return sorted(p.relative_to(DEST).as_posix() for p in DEST.rglob("*.cs")) if DEST.exists() else []


def write_stamp(commit, version):
    lines = [
        "# Api/ скопирован из клиента Pixel Combats скриптом tools/sync_api.py. Руками не править.",
        "# Проверка: python -I -X utf8 tools/sync_api.py --verify-stamp",
        "client_commit: %s" % commit,
        "client_version: %s" % version,
        "files:",
    ]
    for rel in local_files():
        lines.append("%s  %s" % (sha256((DEST / rel).read_bytes()), rel))
    STAMP.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def read_stamp():
    meta, files = {}, {}
    in_files = False
    for line in STAMP.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if in_files:
            digest, _, rel = line.partition("  ")
            files[rel.strip()] = digest.strip()
        elif line.strip() == "files:":
            in_files = True
        else:
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return meta, files


def verify_stamp():
    if not STAMP.exists():
        print("Нет файла Api/CLIENT_REVISION. Запустите tools/sync_api.py (без --check).")
        return 1
    meta, files = read_stamp()
    local = local_files()
    problems = []
    for rel in local:
        if rel not in files:
            problems.append("лишний файл (нет в отметке): Api/" + rel)
        elif sha256((DEST / rel).read_bytes()) != files[rel]:
            problems.append("изменён после синхронизации: Api/" + rel)
    for rel in files:
        if rel not in local:
            problems.append("пропал файл: Api/" + rel)
    print("Отметка: клиент %s, версия %s, файлов %d." % (
        meta.get("client_commit", "?")[:12], meta.get("client_version", "?"), len(files)))
    for p in problems:
        print("  " + p)
    if problems:
        print("Api/ не совпадает с Api/CLIENT_REVISION (%d). Api/ правят только через tools/sync_api.py." % len(problems))
        return 1
    print("Api/ совпадает с Api/CLIENT_REVISION.")
    return 0


def main():
    # Консоль Windows (cp1252/cp866) не умеет кириллицу, а `python -I` не смотрит PYTHONIOENCODING.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Синхронизация Api/ из клиента Pixel Combats")
    ap.add_argument("--client", default=os.environ.get("PC_CLIENT_REPO"),
                    help="путь к git-репозиторию клиента (или переменная окружения PC_CLIENT_REPO); "
                         "не нужен для --verify-stamp")
    ap.add_argument("--rev", default="origin/main", help="ревизия клиента (по умолчанию origin/main)")
    ap.add_argument("--check", action="store_true",
                    help="только сравнить; код 1, если есть различия")
    ap.add_argument("--fetch", action="store_true",
                    help="перед работой сделать git fetch в репозитории клиента")
    ap.add_argument("--verify-stamp", action="store_true",
                    help="без клиента: сверить sha256 файлов Api/ с Api/CLIENT_REVISION; код 1 при расхождении")
    args = ap.parse_args()

    if args.verify_stamp:
        return verify_stamp()
    if not args.client:
        ap.error("укажите --client или переменную окружения PC_CLIENT_REPO")
    if args.fetch:
        git(args.client, "fetch", "-q", "origin")

    commit = git(args.client, "rev-parse", "--short", args.rev).decode().strip()
    listing = git(args.client, "ls-tree", "-r", "-z", "--name-only", args.rev, "--", SRC_PREFIX)
    source = sorted(
        p[len(SRC_PREFIX):]
        for p in listing.decode("utf-8").split("\0")
        if p.startswith(SRC_PREFIX) and wanted(p[len(SRC_PREFIX):])
    )

    local = local_files()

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
            target.write_bytes(normalize(data))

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

    if not args.check:
        full = git(args.client, "rev-parse", args.rev).decode().strip()
        settings = git(args.client, "show", f"{args.rev}:{VERSION_FILE}").decode("utf-8", "replace")
        m = re.search(r"^\s*bundleVersion:\s*(\S+)", settings, re.M)
        write_stamp(full, m.group(1) if m else "?")

    print(f"Клиент: {args.client} @ {args.rev} ({commit}); файлов в клиенте: {len(source)}")
    for label, items in (("добавлен", added), ("изменён", changed), ("удалён", removed)):
        for rel in items:
            print(f"  {label}: Api/{rel}")
    total = len(added) + len(changed) + len(removed)
    if total == 0:
        print("Api/ совпадает с клиентом." + ("" if args.check else " Отметка: Api/CLIENT_REVISION."))
        return 0
    if args.check:
        print(f"Различий: {total}. Запустите tools/sync_api.py без --check.")
        return 1
    print(f"Обновлено файлов: {total}. Отметка: Api/CLIENT_REVISION.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
