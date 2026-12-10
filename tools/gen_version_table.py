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


# Служба или тип из api-members.json -> страница справочника (docs/api/<файл>.md).
# Нет в словаре — раздел без ссылки. Новую страницу добавьте и сюда.
SERVICE_PAGES = {
    "Analytics": "analytics.md",
    "ApiEvent": "basic-types.md",
    "AreaPlayerTriggerService": "area-triggers.md",
    "IPlayerTrigger": "area-triggers.md",
    "AreaService": "areas.md",
    "IArea": "areas.md",
    "IRangesSet": "areas.md",
    "ITagsSet": "areas.md",
    "AreaViewService": "area-view.md",
    "IAreaView": "area-view.md",
    "IAreaViewContext": "area-view.md",
    "basic": "basic-types.md",
    "DisplayValueHeader": "basic-types.md",
    "ScoreInformMessage": "basic-types.md",
    "TeamPropertyBinding": "basic-types.md",
    "Bots": "bots.md",
    "IBot": "bots.md",
    "IBotDeathData": "bots.md",
    "HumanBotSpawnData": "bots.md",
    "BreackGraph": "breack-graph.md",
    "Build": "build.md",
    "BuildBlocksSet": "build.md",
    "IBlocksSet": "build.md",
    "IBuildContext": "build.md",
    "Chat": "chat.md",
    "contextedProperties": "contexted-properties.md",
    "Damage": "damage.md",
    "Game": "game.md",
    "GameMode": "game-mode.md",
    "Inventory": "inventory.md",
    "LeaderBoard": "leaderboard.md",
    "Localization": "localization.md",
    "Map": "map.md",
    "MapEditor": "map-editor.md",
    "IBlockEditData": "map-editor.md",
    "IMapChangeDetails": "map-editor.md",
    "NewGame": "new-game.md",
    "NewGameVote": "new-game-vote.md",
    "Permissions": "permissions.md",
    "Players": "players.md",
    "Player": "players.md",
    "Popups": "popups.md",
    "Properties": "properties.md",
    "Properties.Context": "properties.md",
    "Properties.Player": "properties.md",
    "Properties.Property": "properties.md",
    "Properties.Room": "properties.md",
    "Properties.Room/Team/Player": "properties.md",
    "IApiProp": "properties.md",
    "IReadOnlyApiProp": "properties.md",
    "Room": "room.md",
    "Spawns": "spawns.md",
    "Spawns.SpawnPointsData": "spawns.md",
    "Spawns.SpawnPointsGroup": "spawns.md",
    "Spawns.SpawnPointsGroupIndexSet": "spawns.md",
    "SpawnContext": "spawns.md",
    "Teams": "teams.md",
    "Team": "teams.md",
    "TeamsBalancer": "teams-balancer.md",
    "Timers": "timers.md",
    "Timer": "timers.md",
    "TimersContext": "timers.md",
    "Ui": "ui.md",
    "IUIContext": "ui.md",
    "ScoreInfo": "ui.md",
    "Validate": "validate.md",
}

# Вид члена из данных -> слово в таблице (данные не меняются).
KIND_NAMES = {
    "method": "метод",
    "property": "свойство",
    "prop": "свойство",
    "event": "событие",
    "type": "тип",
    "enum": "перечисление",
    "interface": "интерфейс",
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
    return "[%s](api/%s)" % (cell(service), page)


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
        "- Версия 1.802 на момент составления таблицы ещё не вышла в магазине.",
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
