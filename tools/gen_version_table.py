"""Собирает docs/version-table.md из tools/api-members.json.

Запуск из корня репозитория:
    python -I tools/gen_version_table.py

tools/api-members.json — список членов API режимов. Поля строки:
    service  — служба или тип (как в таблице версий);
    member   — член;
    kind     — вид члена (method, property, event и т. п.);
    since    — версия клиента, с которой член есть: "≤1.733" или, например, "1.800";
    on_1740  — есть ли член у игроков на 1.740/1.741 (true/false).

Новый член API: добавьте строку в tools/api-members.json и запустите скрипт заново.

Версии и страницы служб — в tools/versions.json: вышедшие версии (released),
готовящиеся (unreleased, в таблице помечаются «ещё не вышла»), даты смены версии
(bumps) и служба -> страница справочника (service_pages). Когда версия вышла в
магазине, перенесите её из unreleased в released и запустите скрипт.

    python -I -X utf8 tools/gen_version_table.py --check
собирает таблицу в памяти и сравнивает с docs/version-table.md (код 1, если отличается).
Скрипт также предупреждает о членах Api/, которых нет в api-members.json
(разбор Api/ — из tools/check_api_coverage.py).

Для команды Pixel Combats: ключ --catalogs <папка> заново собирает tools/api-members.json
из внутренних каталогов аудита (JSON-файлы D1..D4), а потом таблицу.

Только стандартная библиотека. Вывод детерминирован: строки отсортированы.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MEMBERS = os.path.join(HERE, "api-members.json")
VERSIONS = os.path.join(HERE, "versions.json")
OUT = os.path.join(HERE, "..", "docs", "version-table.md")

CATALOG_FILES = (
    "D1-combat-player.json",
    "D2-world.json",
    "D3-lifecycle.json",
    "D4-ui-host.json",
)

# Служебные члены движка: в публичном описании их не показываем.
EXCLUDE = {
    ("ApiEvent", "Invoke"),
    ("IApiProp", "SetValueInternal"),
}
# Замена строк при сборке из каталогов: у ApiFunc показываем только Set/Remove.
RENAME = {
    ("ApiFunc", "Set/Remove/Invoke"): ("ApiFunc", "Set/Remove"),
}


def load_versions(path=VERSIONS):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    data["bumps"] = [(b["date"], b["version"]) for b in data["bumps"]]
    return data


# Дата смены версии -> версия; дата выпуска 1.733; невышедшие версии; служба -> страница.
_V = load_versions()
VERSION_BUMPS = tuple(_V["bumps"])
OLD_CUTOFF = _V["old_cutoff"]
UNRELEASED = tuple(_V["unreleased"])
SERVICE_PAGES = _V["service_pages"]

DATE_RE = re.compile(r"(\d{4})-(\d{2})(?:-(\d{2}))?")


def warn(text):
    print("предупреждение: " + text, file=sys.stderr)


def clean(text):
    return " ".join(str(text).split())


def cell(text):
    return clean(text).replace("|", "\\|")


def since_date(text):
    m = DATE_RE.search(text or "")
    if not m:
        return ""
    return "%s-%s-%s" % (m.group(1), m.group(2), m.group(3) or "01")


def since_version(row):
    date = since_date(str(row.get("since", "")))
    if row.get("on_1740") is True:
        if date and date >= OLD_CUTOFF:
            warn("%s.%s есть в 1.740, но добавлен после 1.733" % (row["service"], row["member"]))
            return "≤1.740"
        return "≤1.733"
    if not date:
        return "?"
    for bump_date, version in VERSION_BUMPS:
        if date < bump_date:
            return version
    return "?"


def sort_rows(rows):
    return sorted(rows, key=lambda r: (r["service"].lower(), r["member"].lower(), r["service"], r["member"]))


def build_members(folder):
    """Каталоги аудита -> строки api-members.json (только открытые поля)."""
    raw = []
    for name in CATALOG_FILES:
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            data = data["rows"]
        raw.extend(data)
    table = {}
    for row in raw:
        key = (clean(row["service"]), clean(row["member"]))
        if key in EXCLUDE:
            continue
        key = RENAME.get(key, key)
        value = {
            "service": key[0],
            "member": key[1],
            "kind": clean(row.get("kind", "")),
            "since": since_version(row),
            "on_1740": row.get("on_1740") is True,
        }
        old = table.get(key)
        if old is not None:
            if (old["since"], old["on_1740"]) != (value["since"], value["on_1740"]):
                warn("разные данные для %s.%s" % key)
                # Берём более осторожный вариант: «нет» в старых клиентах.
                if not value["on_1740"]:
                    table[key] = value
            continue
        table[key] = value
    return sort_rows(table.values())


def write_members(rows, path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("[\n")
        f.write(",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in rows))
        f.write("\n]\n")


def load_members(path):
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    seen = set()
    result = []
    for row in rows:
        key = (row["service"], row["member"])
        if key in EXCLUDE:
            continue
        if key in seen:
            warn("строка %s.%s повторяется, берём первую" % key)
            continue
        seen.add(key)
        result.append(row)
    return sort_rows(result)



# Вид члена из данных -> слово в таблице (данные не меняются).
KIND_NAMES = {
    "method": "метод",
    "property": "свойство",
    "prop": "свойство",
    "event": "событие",
    "type": "тип",
    "enum": "перечисление",
    "interface": "интерфейс",
    "field": "поле",
    "ctor": "конструктор",
}


def slug(text, used):
    """Якорь заголовка так, как его строит GitHub."""
    base = re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")
    anchor = base
    n = used.get(base, 0)
    if n:
        anchor = "%s-%d" % (base, n)
    used[base] = n + 1
    return anchor


def unreleased_note():
    if not UNRELEASED:
        return []
    if len(UNRELEASED) == 1:
        return ["- Версия %s на момент составления таблицы ещё не вышла в магазине." % UNRELEASED[0]]
    return ["- Версии %s на момент составления таблицы ещё не вышли в магазине." % ", ".join(UNRELEASED)]


def missing_api_rows(rows):
    """Члены Api/, которых нет в api-members.json (по разбору tools/check_api_coverage.py)."""
    sys.path.insert(0, HERE)
    sys.dont_write_bytecode = True  # не оставлять tools/__pycache__
    try:
        import check_api_coverage
    finally:
        sys.path.pop(0)
    return check_api_coverage.collect()["missing_rows"]


def version_text(r):
    version = r["since"]
    if version in UNRELEASED:
        version += " (ещё не вышла)"
    return version


def kind_text(r):
    kind = clean(r.get("kind", ""))
    return KIND_NAMES.get(kind, kind)


def page_link(service):
    page = SERVICE_PAGES.get(service)
    if not page:
        return ""
    # Путь в versions.json — от docs/api/; таблица лежит в docs/.
    target = page[3:] if page.startswith("../") else "api/" + page
    return "[%s](%s)" % (cell(service), target)


def render(rows):
    new_rows = [r for r in rows if not r["on_1740"]]
    services = sorted({r["service"] for r in rows}, key=lambda s: (s.lower(), s))
    used = {}
    for fixed in ("Таблица версий: член API → версия клиента", "Как читать",
                  "Новые члены (нет в 1.740/1.741)", "Содержание"):
        slug(fixed, used)
    anchors = {s: slug(s, used) for s in services}

    lines = [
        "# Таблица версий: член API → версия клиента",
        "",
        "<!-- Файл создан скриптом tools/gen_version_table.py из tools/api-members.json. Не правьте руками: правьте данные и запустите скрипт заново. -->",
        "",
        "Здесь видно, с какой версии клиента Pixel Combats работает каждый член API режимов",
        "и есть ли он у игроков на старых версиях 1.740/1.741.",
        "",
        "Всего строк: %d. Новых (нет в 1.740/1.741): %d." % (len(rows), len(new_rows)),
        "",
        "## Как читать",
        "",
        "- Сначала идут новые члены — их нет у игроков на 1.740/1.741. Дальше — раздел на каждую службу или тип, по алфавиту.",
        "- В разделе службы — ссылка на её страницу в справочнике и короткая таблица членов.",
        "- `≤1.733` — член был в клиенте до выпуска 1.733. Его можно использовать без проверок.",
        "- Версия выше 1.741 — член новый. Проверяйте его наличие в коде режима и поднимайте",
        "  `StartClientVersion`. Как это делать, смотрите в [совместимости](concepts/compatibility.md).",
        "- `StartClientVersion` в `gamemode.json` — число после точки: для 1.800 это `800`.",
    ] + unreleased_note() + [
        "- Имена членов пишите точно как здесь: регистр букв важен.",
        "",
        "## Новые члены (нет в 1.740/1.741)",
        "",
    ]
    if new_rows:
        lines += [
            "| Член | Служба | Вид | С версии |",
            "|---|---|---|---|",
        ]
        for r in new_rows:
            lines.append("| `%s` | [%s](#%s) | %s | %s |" % (
                cell(r["member"]), cell(r["service"]), anchors[r["service"]], kind_text(r), version_text(r)))
    else:
        lines.append("Новых членов нет.")
    lines += ["", "## Содержание", ""]
    for s in services:
        lines.append("- [%s](#%s)" % (cell(s), anchors[s]))
    for s in services:
        lines += ["", "## %s" % clean(s), ""]
        link = page_link(s)
        if link:
            lines += ["Страница в справочнике: %s." % link, ""]
        lines += [
            "| Член | Вид | С версии | Есть в 1.740/1.741 |",
            "|---|---|---|---|",
        ]
        for r in rows:
            if r["service"] != s:
                continue
            lines.append("| `%s` | %s | %s | %s |" % (
                cell(r["member"]), kind_text(r), version_text(r), "да" if r["on_1740"] else "нет"))
    lines.append("")
    return "\n".join(lines)


def main():
    # Консоль Windows может не уметь кириллицу: печатаем в UTF-8, сообщения не роняют скрипт.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Таблица версий API режимов Pixel Combats")
    ap.add_argument("--members", default=MEMBERS,
                    help="файл членов API (по умолчанию tools/api-members.json)")
    ap.add_argument("--catalogs",
                    help="папка внутренних каталогов D1..D4: пересобрать файл членов из них")
    ap.add_argument("--check", action="store_true",
                    help="не записывать: собрать в памяти и сравнить с docs/version-table.md (код 1, если отличается)")
    args = ap.parse_args()

    if args.catalogs:
        rows = build_members(args.catalogs)
        write_members(rows, args.members)
        print("записано %d строк в %s" % (len(rows), os.path.normpath(args.members)))
    rows = load_members(args.members)

    missing = missing_api_rows(rows)
    if missing:
        warn("членов Api/ нет в tools/api-members.json (в таблицу не попали): %d" % len(missing))
        for item in missing:
            print("    " + item, file=sys.stderr)

    # Без записи в service_pages строка службы потеряла бы ссылку на страницу: это ошибка данных.
    unmapped = sorted({r["service"] for r in rows if r["service"] not in SERVICE_PAGES})
    if unmapped:
        print("ошибка: в tools/versions.json (service_pages) нет страницы для служб или типов: %s. "
              "Добавьте запись «имя -> страница от docs/api/»." % ", ".join(unmapped), file=sys.stderr)
        return 1
    oldest = _V.get("oldest_supported")
    if oldest not in _V["released"]:
        print("ошибка: oldest_supported в tools/versions.json (%r) должна быть одной из released." % (oldest,),
              file=sys.stderr)
        return 1

    text = render(rows)
    if args.check:
        with open(OUT, encoding="utf-8", newline="") as f:
            current = f.read().replace("\r\n", "\n")
        if current != text:
            print("docs/version-table.md устарел: запустите python -I -X utf8 tools/gen_version_table.py")
            return 1
        print("docs/version-table.md совпадает с данными (%d строк)." % len(rows))
        return 0
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("записано %d строк в %s" % (len(rows), os.path.normpath(OUT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
