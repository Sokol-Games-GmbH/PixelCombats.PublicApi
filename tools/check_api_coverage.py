#!/usr/bin/env python3
"""Сверяет API режимов (Api/**/*.cs) с документацией и tools/api-members.json.

Запуск из корня репозитория:
    python -I -X utf8 tools/check_api_coverage.py            # строгий режим: код 1 при любом пробеле
    python -I -X utf8 tools/check_api_coverage.py --report   # только отчёт, код 0
    python -I -X utf8 tools/check_api_coverage.py --verbose  # плюс полный список по каждому пункту

Что такое «член API» (видимый из JS):
  - все интерфейсы сборки Api и их члены;
  - public class/struct с [ScriptAllowed] или [ScriptType] и их public-члены
    (свойства, поля, методы, конструкторы);
  - перечисление (enum) — одна запись на тип (значения отдельно не считаются).
  Служебные члены .NET (Equals, GetHashCode, ToString) не считаются.

Проверки:
  1. У каждого члена есть заголовок `#### `Имя(...)`` на странице docs/api/*.md или
     docs/main-menu.md, которая ссылается на его файл ../../Api/...cs
     (если на файл не ссылается ни одна страница — на любой из этих страниц).
     У перечисления — любой заголовок с `ИмяПеречисления`.
  2. У каждого члена есть строка в tools/api-members.json: service = имя C#-типа
     (или его имя в JS из [ScriptObject]/[ScriptType]), member = точное имя члена C#.
     Строка типа-наследника засчитывает члены базового интерфейса.
     Для перечисления: service или member равен имени перечисления.
  3. Имена параметров в заголовке и в блоке ```ts под ним совпадают с C#.
  4. Лишнее: заголовки `####` и строки api-members.json, которым не нашлось члена.

Исключения: tools/api-coverage-ignore.txt (нет файла — исключений нет). Строка —
`Тип.Член` или `Тип.*` (Тип — имя C# или имя в JS; обобщённый тип — с параметрами,
`ApiFunc<T1,TRes>.Invoke`, пробелы внутри <> не важны), после `#` — комментарий-причина.
Исключение снимает член из проверок 1–3 и гасит «лишнюю» строку/заголовок с таким именем.

Ограничения: это не настоящий парсер C# (регулярки и скобки); перегрузки сливаются
в одно имя, параметры сверяются с любой перегрузкой; заголовки сверяются по имени
внутри страницы, без привязки к типу-владельцу.

Только стандартная библиотека. Модуль можно импортировать: parse_api(), collect().
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGNORE_FILE = os.path.join("tools", "api-coverage-ignore.txt")
DOTNET_NOISE = {"Equals", "GetHashCode", "ToString"}
# Члены, которые интерфейс получает от .NET (для заголовков на странице).
SYN = {"IEnumerable": ("GetEnumerator", []), "IComparer": ("Compare", ["x", "y"]),
       "IEquatable": ("Equals", ["other"])}

# ---------------------------------------------------------------- разбор C#


def strip_code(src):
    src = re.sub(r'@"(?:[^"]|"")*"', '""', src)
    src = re.sub(r'"(?:\\.|[^"\\\n])*"', lambda m: m.group(0) if len(m.group(0)) < 80 else '""', src)
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    src = re.sub(r"//[^\n]*", "", src)
    return src


def match_brace(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            d += 1
        elif s[j] == "}":
            d -= 1
            if d == 0:
                return j
    return len(s) - 1


TYPE_RE = re.compile(
    r"((?:\[[^\]]*\]\s*)*)((?:public|internal|private|protected|static|partial|sealed|abstract|readonly|\s)*)"
    r"\b(interface|class|struct|enum)\s+(\w+(?:\s*<[^>{]*>)?)\s*(?::\s*((?:(?!\bwhere\b)[^{])*))?(?:\bwhere\b[^{]*)?\{")


def split_params(p):
    out, d, cur = [], 0, ""
    for ch in p:
        if ch in "<([":
            d += 1
        if ch in ">)]":
            d -= 1
        if ch == "," and d == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    names = []
    for a in out:
        a = re.sub(r"\[[^\]]*\]", "", a).split("=")[0].strip()
        if a:
            names.append(a.split()[-1])
    return names


def parse_body(owner, kind, body, rel, members, types):
    pos, flat = 0, ""
    for m in TYPE_RE.finditer(body):
        if m.start() < pos:
            continue
        end = match_brace(body, m.end() - 1)
        parse_type(m, body, rel, members, types, parent=owner)
        flat += body[pos:m.start()] + ";"
        pos = end + 1
    flat += body[pos:]
    if kind == "enum":
        for v in flat.split(","):
            v = re.sub(r"\[[^\]]*\]", "", v).split("=")[0].strip()
            if re.match(r"^\w+$", v):
                members.append(dict(owner=owner, name=v, kind="enum-value", params=[], file=rel))
        return
    is_iface = kind == "interface"
    d, stmt, stmts = 0, "", []
    for ch in flat:
        if ch == "{":
            if d == 0:
                stmts.append(("brace", stmt))
                stmt = ""
            d += 1
            continue
        if ch == "}":
            d -= 1
            continue
        if d > 0:
            continue
        if ch == ";":
            stmts.append(("semi", stmt))
            stmt = ""
        else:
            stmt += ch
    for how, s in stmts:
        s = re.sub(r"^\s*(\[[^\]]*\]\s*)+", "", s.strip())
        s = re.sub(r"\s+", " ", s).strip()
        if not s or s.startswith(("using ", "namespace ")):
            continue
        if not is_iface and not re.match(r"(public\b|static public)", s):
            continue
        if re.search(r"\boperator\b", s):
            continue
        s2 = re.sub(r"\b(public|static|readonly|virtual|override|new|const|abstract|sealed|event)\b\s*", "", s)
        s2 = re.sub(r"\)\s*:\s*(base|this)\s*\(.*$", ")", s2)
        m = re.match(r"^(.*?)\b(\w+)\s*(<[^>]*>)?\s*\((.*)\)\s*(where .*)?(=>.*)?$", s2)
        if m and "=" not in m.group(1):
            name, ret = m.group(2), m.group(1).strip()
            k = "ctor" if (not ret and name == owner.split("<")[0]) else "method"
            if k == "method" and not ret:
                continue
            members.append(dict(owner=owner, name=name, kind=k, params=split_params(m.group(4)), file=rel))
            continue
        m = re.match(r"^(.+?)\s+(\w+)\s*(=.*)?$", s2)
        if m and how in ("brace", "semi"):
            typ, name = m.group(1).strip(), m.group(2)
            if typ in ("return", "get", "set") or typ.endswith(" this"):
                continue
            k = "property" if how == "brace" else "field"
            if re.match(r"(ApiEvent|ApiFunc)\b", typ):
                k = "event"
            members.append(dict(owner=owner, name=name, kind=k, params=[], file=rel))


def parse_type(m, src, rel, members, types, parent=None):
    attrs, mods, kind = m.group(1), m.group(2) or "", m.group(3)
    name, bases = re.sub(r"\s+", " ", m.group(4)), (m.group(5) or "").strip()
    end = match_brace(src, m.end() - 1)
    body = src[m.end():end]
    so = re.search(r'ScriptObject\(\s*"(\w+)"', attrs)
    st = re.search(r'ScriptType\(\s*"(\w+)"', attrs)
    allowed = "ScriptAllowed" in attrs or bool(st)
    public = "public" in mods or parent is not None
    visible = public and (kind in ("interface", "enum") or (kind in ("class", "struct") and allowed))
    types[name] = dict(kind=kind, file=rel, js=[x.group(1) for x in (so, st) if x], bases=bases, visible=visible)
    if visible:
        parse_body(name, kind, body, rel, members, types)


def parse_api(root=ROOT):
    """-> (members, types). members: dict(owner, name, kind, params, file)."""
    members, types = [], {}
    for dp, _, fs in os.walk(os.path.join(root, "Api")):
        for f in sorted(fs):
            if not f.endswith(".cs"):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, root).replace("\\", "/")
            with open(p, encoding="utf-8-sig") as fh:
                src = strip_code(fh.read())
            pos = 0
            for m in TYPE_RE.finditer(src):
                if m.start() < pos:
                    continue
                parse_type(m, src, rel, members, types)
                pos = match_brace(src, m.end() - 1) + 1
    return members, types


def api_entries(members, types):
    """Проверяемые записи: члены (без значений enum и шума .NET) + одна запись на enum."""
    out = [m for m in members if m["kind"] != "enum-value" and m["name"] not in DOTNET_NOISE]
    for t, v in sorted(types.items()):
        if v["visible"] and v["kind"] == "enum":
            out.append(dict(owner=t, name=t, kind="enum", params=[], file=v["file"]))
    return out


def entry_name(e):
    """Имя записи для отчёта: Тип.Член, у перечисления — просто Тип."""
    return e["name"] if e["kind"] == "enum" else "%s.%s" % (e["owner"], e["name"])


def base(t):
    return t.split("<")[0].strip()

# ---------------------------------------------------------------- документация


HEAD_RE = re.compile(r"^####\s+`(?:new\s+)?([\w.]+)(?:\s*\(([^)]*)\))?`(.*)$")
EXTRA_RE = re.compile(r"^,\s*`(\w+)`")
ANY_HEAD_RE = re.compile(r"^#{1,6}\s")


def norm_params(ps):
    out = []
    for x in ps:
        x = x.replace("...", "").replace("[", "").replace("]", "").strip()
        x = re.sub(r"^(out|ref|params)\s+", "", x)
        for y in x.split(","):
            y = y.strip()
            if y:
                out.append(y)
    return out


def doc_pages(root):
    files = sorted("docs/api/" + f for f in os.listdir(os.path.join(root, "docs", "api")) if f.endswith(".md"))
    if os.path.exists(os.path.join(root, "docs", "main-menu.md")):
        files.append("docs/main-menu.md")
    return files


def parse_pages(root):
    pages = {}
    for rel in doc_pages(root):
        with open(os.path.join(root, rel), encoding="utf-8-sig") as f:
            txt = f.read().replace("\r", "")
        links = sorted(set(m.group(1) for m in re.finditer(r"\]\((?:\.\./)+(Api/[^)#]+\.cs)\)", txt)))
        lines = txt.split("\n")
        heads, any_heads, fence, cur, buf, sigs = [], set(), None, None, [], {}
        for i, line in enumerate(lines):
            if line.startswith("```"):
                if fence is None:
                    fence, buf = line[3:].strip(), []
                else:
                    if fence == "ts" and cur is not None and cur not in sigs:
                        sigs[cur] = buf[:]
                    fence = None
                continue
            if fence is not None:
                buf.append(line)
                continue
            if ANY_HEAD_RE.match(line):
                any_heads.update(re.findall(r"`(?:new\s+)?([\w.]+)", line))
            if line.startswith("#### "):
                m = HEAD_RE.match(line)
                if m:
                    name = m.group(1).split(".")[-1]
                    params = [p.strip() for p in m.group(2).split(",")] if m.group(2) and m.group(2).strip() else []
                    cur = (name, i + 1)
                    heads.append(dict(name=name, params=params, line=i + 1, raw=line.strip(),
                                      has_parens=m.group(2) is not None))
                    rest = m.group(3).strip()
                    while True:
                        e = EXTRA_RE.match(rest)
                        if not e:
                            break
                        heads.append(dict(name=e.group(1), params=[], line=i + 1, raw=line.strip(),
                                          has_parens=False, extra=True))
                        rest = rest[e.end():].strip()
                else:
                    heads.append(dict(name=None, params=[], line=i + 1, raw=line.strip(), has_parens=False))
                    cur = None
            elif line.startswith("#"):
                cur = None
        for h in heads:
            h["ts_params"], h["has_ts"] = [], False
            if h.get("extra") or h["name"] is None:
                continue
            sig = sigs.get((h["name"], h["line"]))
            if sig:
                h["has_ts"] = True
                m = re.search(r"\b" + re.escape(h["name"]) + r"\s*(?:<[^>]*>)?\s*\(([^)]*)\)", "\n".join(sig))
                if m:
                    h["ts_params"] = [re.split(r"[?:]", p.strip())[0].replace("...", "").strip()
                                      for p in m.group(1).split(",") if p.strip()]
                else:
                    h["has_ts"] = False
        pages[rel] = dict(links=links, heads=heads, any_heads=any_heads)
    return pages

# ---------------------------------------------------------------- исключения


def load_ignore(root):
    path = os.path.join(root, IGNORE_FILE)
    items = set()
    if not os.path.exists(path):
        return items
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.split("#", 1)[0].strip()
            if line:
                # `ApiEvent<T1, T2>.*` и `ApiEvent<T1,T2>.*` — одно и то же
                items.add(re.sub(r"\s+", "", line))
    return items

# ---------------------------------------------------------------- сверка


def collect(root=ROOT):
    """Всё посчитать. -> dict с членами и списками пробелов."""
    members, types = parse_api(root)
    entries = api_entries(members, types)
    pages = parse_pages(root)
    ignore = load_ignore(root)

    js_names = defaultdict(set)  # базовое имя C#-типа -> {имя C#, имена JS}
    by_label = defaultdict(set)  # имя C# или JS -> {ключи types}
    for t, v in types.items():
        js_names[base(t)].add(base(t))
        by_label[base(t)].add(t)
        for j in v["js"]:
            js_names[base(t)].add(j)
            by_label[j].add(t)

    def ignored(owner, name):
        # Обобщённый тип можно исключить точно (`ApiFunc<T1,TRes>.Invoke`), не задевая
        # одноимённый необобщённый (`ApiEvent` и `ApiEvent<T>` — разные типы).
        exact = re.sub(r"\s+", "", owner)
        if "<" in exact and ("%s.%s" % (exact, name) in ignore or "%s.*" % exact in ignore):
            return True
        for label in js_names.get(base(owner), {base(owner)}):
            if "%s.%s" % (label, name) in ignore or "%s.*" % label in ignore:
                return True
        return False

    tmembers = defaultdict(list)
    for m in members:
        if m["kind"] != "enum-value":
            tmembers[m["owner"]].append(m)
    base_of = defaultdict(list)
    for t in types:
        base_of[base(t)].append(t)

    def all_members(t, seen=None):
        seen = seen if seen is not None else set()
        if t in seen:
            return []
        seen.add(t)
        res = list(tmembers.get(t, []))
        for b in re.split(r",(?![^<]*>)", types.get(t, {}).get("bases", "")):
            bn = base(b)
            if bn in SYN:
                res.append(dict(owner=bn, name=SYN[bn][0], kind="method", params=SYN[bn][1], file="(.NET)"))
            for bt in base_of.get(bn, []):
                res += all_members(bt, seen)
        return res

    checked = [e for e in entries if not ignored(e["owner"], e["name"])]
    n_ignored = len(entries) - len(checked)
    all_names = {m["name"] for m in members} | {base(t) for t in types} | {j for v in types.values() for j in v["js"]}

    # имена, которые «принадлежат» странице: члены (с наследованием) и типы её файлов
    page_names, page_types = {}, {}
    for page, p in pages.items():
        names = defaultdict(list)
        tn = set()
        for t, v in types.items():
            if v["file"] in p["links"]:
                tn.add(base(t))
                tn.update(v["js"])
                if v["visible"]:
                    for m in all_members(t):
                        names[m["name"]].append(m)
        page_names[page], page_types[page] = names, tn
    linked = set()
    for p in pages.values():
        linked |= set(p["links"])

    # 1. заголовки
    missing_head = []
    for e in checked:
        ps = [pg for pg, p in pages.items() if e["file"] in p["links"]] or list(pages)
        if e["kind"] == "enum":
            ok = any(e["name"] in pages[pg]["any_heads"] or e["name"] in {h["name"] for h in pages[pg]["heads"]}
                     for pg in pages)
        else:
            ok = any(e["name"] in {h["name"] for h in pages[pg]["heads"]} for pg in ps)
        if not ok:
            where = ", ".join(pg for pg in ps) if e["file"] in linked else "файл не связан ни с одной страницей"
            missing_head.append("%s (%s) — %s" % (entry_name(e), e["kind"], where))

    # 3. параметры и 4. лишние заголовки
    param_mismatch, orphan_head = [], []
    for page, p in pages.items():
        names = page_names[page]
        for h in p["heads"]:
            loc = "%s:%d %s" % (page, h["line"], h["raw"])
            if h["name"] is None:
                orphan_head.append(loc + " (заголовок не в формате #### `Имя(...)`)")
                continue
            if h["name"] not in names and h["name"] not in page_types[page]:
                if h["name"] not in all_names and not any(
                        "%s.%s" % (t, h["name"]) in ignore for t in page_types[page]):
                    orphan_head.append(loc)
                continue
            cands = [m for m in names.get(h["name"], []) if m["kind"] in ("method", "ctor")]
            if not cands or all(ignored(m["owner"], m["name"]) for m in cands):
                continue
            for label, got in (("заголовок", h["params"]), ("ts", h["ts_params"])):
                if label == "заголовок" and not h["has_parens"]:
                    continue
                if label == "ts" and not h["has_ts"]:
                    continue
                got = norm_params(got)
                if not any(got == m["params"] for m in cands):
                    param_mismatch.append("%s:%d %s %s(%s) ≠ C# %s" % (
                        page, h["line"], label, h["name"], ", ".join(got),
                        " | ".join("%s.%s(%s)" % (m["owner"], m["name"], ", ".join(m["params"])) for m in cands)))

    # 2. api-members.json и 4. лишние строки
    with open(os.path.join(root, "tools", "api-members.json"), encoding="utf-8-sig") as f:
        rows = json.load(f)
    covered = set()
    orphan_rows = []
    enum_names = {e["name"] for e in entries if e["kind"] == "enum"}
    for r in rows:
        svc, mem = r["service"], r["member"]
        ok = False
        for t in by_label.get(svc, ()):
            for m in all_members(t):
                if m["name"] == mem:
                    covered.add((m["owner"], m["name"]))
                    ok = True
        for en in (svc, mem):
            if en in enum_names:
                covered.add((next(e["owner"] for e in entries if e["kind"] == "enum" and e["name"] == en), en))
                ok = True
        if not ok and svc in by_label and (mem in by_label or mem in {m["name"] for m in members
                                                                       if m["kind"] == "enum-value"}):
            ok = True  # строка о типе или значении перечисления
        if not ok and "%s.%s" % (svc, mem) not in ignore and "%s.*" % svc not in ignore:
            reason = "служба не найдена в Api/" if svc not in by_label else "член не найден у типа"
            orphan_rows.append("%s.%s (%s) — %s" % (svc, mem, r.get("kind", ""), reason))
    missing_rows = sorted({"%s (%s) [%s]" % (entry_name(e), e["kind"], e["file"])
                           for e in checked if (e["owner"], e["name"]) not in covered})

    return dict(
        members=entries, checked=len(checked), ignored=n_ignored, ignore_rules=len(ignore),
        headings=sum(len(p["heads"]) for p in pages.values()), rows=len(rows),
        missing_headings=missing_head, missing_rows=missing_rows, param_mismatches=param_mismatch,
        orphan_headings=orphan_head, orphan_rows=orphan_rows,
    )


GAPS = (
    ("missing_headings", "членов без заголовка ####"),
    ("missing_rows", "членов без строки в tools/api-members.json"),
    ("param_mismatches", "расхождений имён параметров с C#"),
    ("orphan_headings", "заголовков без члена Api/"),
    ("orphan_rows", "строк api-members.json без члена Api/"),
)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Сверка Api/ с документацией и api-members.json")
    ap.add_argument("--root", default=ROOT, help="корень репозитория (по умолчанию — рядом со скриптом)")
    ap.add_argument("--report", action="store_true", help="только отчёт, код выхода 0")
    ap.add_argument("--verbose", "-v", action="store_true", help="печатать все пункты полностью")
    ap.add_argument("--limit", type=int, default=10, help="сколько пунктов показывать в каждом списке (без -v)")
    a = ap.parse_args()
    res = collect(a.root)
    kinds = defaultdict(int)
    for m in res["members"]:
        kinds[m["kind"]] += 1
    print("Членов API: %d (%s); проверяется %d, в исключениях %d (правил: %d)." % (
        len(res["members"]), ", ".join("%s %d" % kv for kv in sorted(kinds.items())),
        res["checked"], res["ignored"], res["ignore_rules"]))
    print("Заголовков ####: %d. Строк api-members.json: %d." % (res["headings"], res["rows"]))
    total = 0
    for key, label in GAPS:
        items = res[key]
        total += len(items)
        print("- %s: %d" % (label, len(items)))
        shown = items if a.verbose else items[:a.limit]
        for x in shown:
            print("    " + x)
        if len(shown) < len(items):
            print("    ... ещё %d (полный список: --verbose)" % (len(items) - len(shown)))
    print("Итого пробелов: %d." % total)
    if total and not a.report:
        print("Ошибка: исправьте документацию/api-members.json или добавьте осознанное исключение "
              "в %s." % IGNORE_FILE.replace("\\", "/"))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
