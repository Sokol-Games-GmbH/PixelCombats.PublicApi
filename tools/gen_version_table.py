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

# Дата смены версии в основной ветке клиента -> версия. Член, добавленный до этой даты
# и не попавший в 1.740/1.741, впервые выходит в этой версии.
VERSION_BUMPS = (
    ("2026-11-29", "1.742"),
    ("2026-12-06", "1.800"),
    ("2026-12-08", "1.802"),
)
OLD_CUTOFF = "2026-11-01"  # выпуск 1.733
UNRELEASED = ("1.802",)  # версии, которые ещё не вышли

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


def render(rows):
    new_count = sum(1 for r in rows if not r["on_1740"])
    lines = [
        "# Таблица версий: член API → версия клиента",
        "",
        "<!-- Файл создан скриптом tools/gen_version_table.py из tools/api-members.json. Не правьте руками: правьте данные и запустите скрипт заново. -->",
        "",
        "Здесь видно, с какой версии клиента Pixel Combats работает каждый член API режимов",
        "и есть ли он у игроков на старых версиях 1.740/1.741.",
        "",
        "- `≤1.733` — член был в клиенте до выпуска 1.733. Его можно использовать без проверок.",
        "- Версия выше 1.741 — член новый. Проверяйте его наличие в коде режима и поднимайте",
        "  `StartClientVersion`. Как это делать, смотрите в [совместимости](concepts/compatibility.md).",
        "- `StartClientVersion` в `gamemode.json` — число после точки: для 1.800 это `800`.",
        "- Версия 1.802 на момент составления таблицы ещё не вышла в магазине.",
        "",
        "Всего строк: %d. Новых (нет в 1.740/1.741): %d." % (len(rows), new_count),
        "",
        "| Член | Служба | С версии клиента | Есть в 1.740/1.741 |",
        "|---|---|---|---|",
    ]
    for r in rows:
        version = r["since"]
        if version in UNRELEASED:
            version += " (ещё не вышла)"
        lines.append("| `%s` | %s | %s | %s |" % (
            cell(r["member"]), cell(r["service"]), version, "да" if r["on_1740"] else "нет"))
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
    args = ap.parse_args()

    if args.catalogs:
        rows = build_members(args.catalogs)
        write_members(rows, args.members)
        print("записано %d строк в %s" % (len(rows), os.path.normpath(args.members)))
    rows = load_members(args.members)

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(render(rows))
    print("записано %d строк в %s" % (len(rows), os.path.normpath(OUT)))


if __name__ == "__main__":
    main()
