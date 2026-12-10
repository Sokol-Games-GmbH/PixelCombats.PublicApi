#!/usr/bin/env python3
"""Проверяет оформление документации: ссылки, якоря, блоки кода, уровни заголовков.

Запуск из корня репозитория:
    python -I -X utf8 tools/check_docs.py              # все *.md из git ls-files и llms.txt
    python -I -X utf8 tools/check_docs.py docs/api/ui.md README.md

Что проверяется в каждом файле:
  - ссылка [текст](путь) ведёт на существующий файл или папку;
  - ссылка с #якорем ведёт на существующий заголовок .md-файла
    (якорь строится как на GitHub: строчные буквы, кириллица остаётся,
    знаки препинания убираются, пробел -> дефис, повторы получают -1, -2 ...);
  - каждый блок ``` закрыт и у открывающей строки указан язык (```js, ```text ...);
  - уровни заголовков не перескакивают (после ## сразу #### нельзя).
Внешние ссылки (http:, https:, mailto: ...) не проверяются.

Код выхода: 0 — проблем нет; 1 — есть проблемы; 2 — ошибка запуска.
Только стандартная библиотека.
"""
import os
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FENCE_RE = re.compile(r"^(`{3,}|~{3,})(.*)$")
HEAD_RE = re.compile(r"^(#{1,6}) (.*)")
LINK_RE = re.compile(r"\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def slug(text, seen):
    """Якорь заголовка по правилам GitHub (с учётом повторов)."""
    # Текст в `коде` (в том числе `<имя>`) GitHub оставляет как есть: убираем только кавычки.
    t = text.replace("`", "").strip().lower()
    t = re.sub(r"[^\w\- ]", "", t).replace(" ", "-")
    n = seen.get(t)
    seen[t] = 0 if n is None else n + 1
    return t if n is None else "%s-%d" % (t, n + 1)


def parse(path):
    """-> (якоря, ссылки [(строка, href)], проблемы [str])."""
    with open(path, encoding="utf-8-sig") as f:
        txt = f.read().replace("\r\n", "\n").replace("\r", "\n")
    heads, links, problems = [], [], []
    fence = None
    for i, line in enumerate(txt.split("\n"), 1):
        m = FENCE_RE.match(line)
        if fence:
            if m and line.strip() == fence:
                fence = None
            continue
        if m:
            fence = m.group(1)
            if not m.group(2).strip():
                problems.append("%d: блок кода без языка" % i)
            continue
        h = HEAD_RE.match(line)
        if h:
            heads.append((i, len(h.group(1)), h.group(2)))
        plain = re.sub(r"`[^`]*`", "", line)
        for lm in LINK_RE.finditer(plain):
            links.append((i, lm.group(1)))
    if fence:
        problems.append("блок кода %s не закрыт" % fence)
    seen = {}
    anchors = {slug(h[2], seen) for h in heads}
    prev = 0
    for i, level, _ in heads:
        if prev and level > prev + 1:
            problems.append("%d: заголовок перескакивает уровень %d -> %d" % (i, prev, level))
        prev = level
    return anchors, links, problems


def default_files():
    try:
        out = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "--", "*.md", "llms.txt"],
                             capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        sys.stderr.write("git ls-files не сработал: %s\n" % e)
        sys.exit(2)
    return sorted(p for p in out.decode("utf-8").split("\0") if p)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    args = [a for a in sys.argv[1:] if a not in ("-q", "--quiet")]
    quiet = len(args) != len(sys.argv) - 1
    files = args or default_files()
    cache = {}
    total = 0
    bad_files = 0
    for rel in files:
        path = os.path.normpath(os.path.join(ROOT, rel))
        if not os.path.isfile(path):
            print("%s: файла нет" % rel)
            total += 1
            bad_files += 1
            continue
        anchors, links, probs = parse(path)
        cache[path] = anchors
        for i, href in links:
            if SCHEME_RE.match(href):
                continue
            target, _, anchor = href.partition("#")
            target, anchor = unquote(target), unquote(anchor)
            tp = os.path.normpath(os.path.join(os.path.dirname(path), target)) if target else path
            if not os.path.exists(tp):
                probs.append("%d: нет файла %s" % (i, href))
                continue
            if anchor:
                if os.path.isdir(tp) or not tp.endswith(".md"):
                    probs.append("%d: якорь у не-.md цели %s" % (i, href))
                    continue
                if tp not in cache:
                    cache[tp] = parse(tp)[0]
                if anchor not in cache[tp]:
                    probs.append("%d: нет якоря %s" % (i, href))
        total += len(probs)
        if probs:
            bad_files += 1
            print("%s: проблем %d" % (rel, len(probs)))
            for p in probs:
                print("    " + p)
        elif not quiet:
            print("%s: ссылок %d, OK" % (rel, len(links)))
    print("Файлов: %d, с проблемами: %d, проблем всего: %d" % (len(files), bad_files, total))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
