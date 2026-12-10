# Журнал изменений API режимов Pixel Combats

Новые записи сверху. Раздел — версия клиента Pixel Combats 2 (PC2).
В `gamemode.json` версия клиента пишется числом после точки: 1.800 → `800`.

Для изменений 2024–2025 годов указана версия, которая стояла в проекте клиента в момент изменения.
Это ориентир, а не точная граница выпуска. Всё, что вышло до 1.733, есть у всех игроков:
в [таблице версий](docs/version-table.md) такие члены отмечены `≤1.733`.

Правило API: новое добавляем. Если функцию переделывают, старое имя ещё работает на переходный период
с пометкой «устарело», а в разделе версии есть подраздел «Как перейти»: старое → новое и пример кода.
Подробнее — в [совместимости](docs/concepts/compatibility.md) и [порядке изменения API](docs/maintainers/api-change-process.md).

Разделы: `Добавлено`, `Изменено поведение`, `Исправлено`, `Устарело`, `Удалено`, `Как перейти`.
`## Готовится` — ещё не влито в клиент. `## 1.N (ещё не вышла)` — уже в клиенте, но версия ещё не вышла в магазин.

## Готовится

Это обсуждается или утверждено, но ещё не влито в клиент. Сроков нет.
Имена и поведение могут измениться до выпуска. Не используйте это в своих режимах, пока раздел не переедет в версию.

- Infection v2: эффекты зон, свойства зомби, урон из скрипта, автовозрождение (версия клиента — следующая после 1.802; у старого
  хозяина этих членов нет — проверяйте `(GameMode.ClientApiLevel | 0) >= 2`, у игрока со старым клиентом эффекта нет — нужен запасной путь):
  - [`GameMode.ClientApiLevel`](docs/api/game-mode.md#clientapilevel) — уровень API клиента хозяина одним числом; `2` — всё из этого списка;
  - служба [`AreaEffectService`](docs/api/area-effects.md) — зона сама ранит (`DamagePerTick`, `TickSec`), убивает (`Kill`),
    замедляет (`SlowMul`) или не пускает (`Solid`) игроков из `Teams`; `Owner` — кому засчитать урон и фраги;
  - [`Inventory.Hurt(hp)`](docs/api/inventory.md#hurthp) и [`Hurt(hp, attacker)`](docs/api/inventory.md#hurthp-attacker) — урон из скрипта, до 1000 за вызов
    (больше 1000 урезается до 1000 с предупреждением в журнале клиента; `0`, отрицательное, `NaN` — урона нет, тоже с предупреждением), фраг — автору;
  - [`ContextedProperties.MoveSpeedMul`](docs/api/contexted-properties.md#movespeedmul) (0,1…3) и
    [`JumpHeightMul`](docs/api/contexted-properties.md#jumpheightmul) (0,25…4) — скорость и высота прыжка;
  - [`ZombieLook`](docs/api/contexted-properties.md#zombielook), [`PumpLevel`](docs/api/contexted-properties.md#pumplevel),
    [`ZombieSounds`](docs/api/contexted-properties.md#zombiesounds) — облик класса, накачка и звуки зомби;
  - [`InventoryType`](docs/api/contexted-properties.md#inventorytype) `2`–`5`: подрывник, плевун, прыгун, базовый зомби Infection v2;
  - [`SeeThroughWalls`](docs/api/contexted-properties.md#seethroughwalls) `= 3` (`Enemies`) — только чужих, без своих;
  - [`Spawns.AutoRespawn`](docs/api/spawns.md#autorespawn) — возрождение без кнопки, когда истёк `RespawnTime`;
  - [`BuildBlocksSet.Green`](docs/api/build.md#green) — зелёный набор блоков зомби (ID 5);
  - [`Room.IsMasterClient`](docs/api/room.md#ismasterclient) — то же значение, что `Room.IsHost`. Устарело: оставлено для
    совместимости, в новых режимах используйте `Room.IsHost`.
- Стиль подсказки для одного игрока и уровни сообщений (следующая версия клиента после 1.802). Подробно — в
  [свойствах, которые читает клиент](docs/client-properties.md#hint_style):
  - свойство игрока `hint_style`: главнее стиля комнаты;
  - токены `lvl=pass|std|imp|alarm`, `plain`, `big`; компактный вид вверху под счётом;
  - `sfx=<имя>` — звук режима по имени, нет звука с таким именем — тишина;
  - у стиля с уровнем нет автоматического звука `done`/`win`, только явный `sfx=`;
  - смена стиля больше не показывает погасшую подсказку и не перезапускает срок показанной;
  - `player.Ui.Hint.Value = ""` сразу гасит подсказку, даже бессрочную.
- `LeaderBoard.GetPlayers()[i].Weight` теперь виден из JS (версия клиента — следующая после 1.802). Раньше
  `Weight` у элементов [`GetPlayers()`](docs/api/leaderboard.md#getplayers) читался как `undefined`, `Player` читался.
  В старых клиентах проверяйте `item.Weight !== undefined`.
- Изменено поведение: ошибки в обработчиках режима (версия клиента — следующая после 1.802; уже в основной ветке клиента,
  члены API и их имена не менялись):
  - ошибка одного обработчика больше не глушит остальные обработчики того же события, она уходит в лог клиента —
    см. [известные ошибки](docs/known-issues.md#ошибка-в-одном-обработчике-отменяет-остальные);
  - импорт режима с ошибкой не обрывает загрузку сцены: ошибка с файлом и строкой уходит в лог клиента;
  - глубина рекурсии JS ограничена 64 вызовами: глубже — ошибка в обработчике, а не закрытие приложения.
- Версия клиента каждого игрока и хозяин комнаты (версия клиента — следующая после 1.802; в старых клиентах этих свойств нет, проверяйте `!== undefined`):
  - [`player.Properties.ClientVersion`](docs/api/properties.md#clientversion) — версия клиента игрока числом после точки (1.741 → `741`), только для чтения; `0`, если неизвестна;
  - [`Players.MinClientVersion`](docs/api/players.md#minclientversion) — самая старая версия клиента среди игроков; `0`, если неизвестна;
  - [`Room.IsHost`](docs/api/room.md#ishost) — `true` у хозяина комнаты.
- Служба [`Interact`](docs/api/interact.md) — кнопка «Использовать» в зоне (версия клиента — следующая после 1.802; у старого
  хозяина службы нет, у игрока со старым клиентом нет кнопки — нужен запасной путь):
  - `Interact.Get(name)` → интерактив: `Area` (где стоять), `Hint` (подсказка у прицела, до 48 символов), `Enable`, событие `OnUse(player)`;
  - общее событие `Interact.OnUse(item, player)`; оба — только у хозяина, после проверки «жив, в зоне, включён, прошло 0,5 с»;
  - на телефоне — кнопка **USE** под прицелом, на ПК — клавиша **E**; «следующее оружие» на ПК переезжает с E на F;
  - не больше 32 интерактивов в комнате.

## 1.802 (ещё не вышла)

Эта версия готовится и ещё не вышла в магазине. У игроков этого пока нет: на клиентах до 1.802 всё ниже не работает.

### Добавлено
- Свойство комнаты `hint_style`: стиль подсказки `Ui.Hint` — вид (строка задания или плашка), цвет, пульс, срок показа, звук.
  Клиент читает его по имени. Грамматика — в [свойствах, которые читает клиент](docs/client-properties.md#hint_style).
  Старые клиенты свойство не читают и показывают подсказку как раньше. С 1.802.
- Значок зоны через `AreaView.Color`: альфа больше 1 задаёт номер значка (`a = 1 + номер/16`).
  Значки: 1 — аптечка, 2 — патроны, 3 — граната, 4 — блоки, 5 — флаг, 6 — радар.
  См. [свойства, которые читает клиент](docs/client-properties.md#areaviewcolor). С 1.802.
- «Зона готова» через яркость `AreaView.Color`: самый яркий канал ≥ 0.5 — готова, меньше — перезарядка.
  На переходе к «готова» клиент играет звук и вспышку у зоны. С 1.802.
- Заливка зоны со значком по комнатному таймеру `<имя AreaView>Charge`.
  См. [свойства, которые читает клиент](docs/client-properties.md#имя-areaviewcharge). С 1.802.

## 1.800 (2026-12)

### Добавлено
- `Inventory.RestoreHealth(hp)` — вылечить на `hp` единиц, не выше `MaxHp`. Мёртвых не поднимает. Работает с 1.800.
- `ContextedProperties.SeeThroughWalls` и перечисление `SeeThroughWallsTypes` — видеть бойцов сквозь стены. Работает с 1.800.
- `ContextedProperties.SeeThroughWallsDistance`, `SeeThroughWallsOutline`, `SeeThroughWallsArrows` — дальность, контур и метки для режима «сквозь стены». Работает с 1.800.

### Изменено поведение
- `Damage.OnHit` и `Damage.OnDamage`: несколько попаданий по одному игроку за кадр (дробовик, взрыв) теперь тоже вызывают
  эти события — по разу на каждое попадание. Раньше такие попадания до режима не доходили. В подсчёт помощников
  (`OnKillReport`) они по-прежнему не идут. С 1.800.
- `TeamsBalancer.BalanceTeams()` и автобаланс соблюдают правила: не переносят игроков в последнюю минуту боя,
  живых переносят только вне боя, из живого и мёртвого выбирают мёртвого. Если условия не выполнены, вызов ничего не делает. С 1.800.

## 1.742 (2026-11)

### Добавлено
- `Inventory.SelectSlot(slot)` — взять в руки оружие из слота. Пустой или запрещённый слот — ничего не происходит.
  Работает с 1.742. Старые клиенты команду молча пропускают: проверяйте `typeof inventory.SelectSlot === "function"`.

## 1.700–1.717 (2025-09 — 2025-11)

### Добавлено
- `Damage.OnHit(attacker, victim, hit)` и тип `IHitData` — событие каждого попадания с данными выстрела. Около 1.700.
- `Damage.OnKillReport(victim, killer, report)`, типы `IKillReport` и `IKillContributionItem` — отчёт об убийстве с помощниками (ассистами). Около 1.700.
  Порядок аргументов обратный `OnKill(killer, victim)`.
- `MapEditor.OnMapEdited` и тип `IMapChangeDetails` — режим узнаёт о каждой правке карты и видит старые блоки. Около 1.700.
- `BreackGraph.BlockRoot` — базовый блок для блока. Около 1.700.
- `ScoreInfo.Show(...)` и тип `ScoreInformMessage` — показать игроку всплывающие очки (убийство, попадание в голову). Около 1.701.
- `Ui.ScoresTopViewEnable` — скрыть верхнюю панель очков. Задаётся только при запуске скрипта. Около 1.704.
- `Localization.T(...)` и `Localization.CurrentLanguage` — переводы строк режима на язык игрока. Около 1.705.
- `NewGameVote.Start(variants, timer)` и типы вариантов голосования `SameVariant`, `OnlyUniqueVariants`,
  `FromSameMapList`, `FromOfficialMapLists` (модуль `pixel_combats/types/new_game_vote`). Около 1.708.

### Изменено поведение
- `room.PopupsEnable` можно задать только во время запуска скрипта. Позже — ошибка. Около 1.704.

### Устарело
- `Damage.OnDamage` — используйте `Damage.OnHit`. Старое событие продолжает работать.

## 1.538–1.604 (2024-03 — 2024-12)

### Изменено поведение
API 2.0 вышло в клиенте в марте 2024 (около 1.538–1.542):
- Режим — это папка `client/` с несколькими файлами-модулями. Вход — `client/room/gamemode.js`.
  Файлы подключают друг друга через `import`.
- Встроенные модули игры: `pixel_combats/room`, `pixel_combats/basic`, `pixel_combats/mainmenu`, `pixel_combats/debug`.
- В `gamemode.json` поле `ApiVersion: 2`. Пустое поле сервер считает за 2.
- Старый формат — один файл `client.js`, глобальные `API.*`, `importNamespace(...)` — больше не принимается.
  Такие режимы нельзя обновить на сайте. Перепишите режим на модули.

### Добавлено
- `NewGameVote` (голосование за следующую карту), `NewGame.RestartGame(data)`, тип `NewGameData`. Около 1.538.
- `Map.MapListId` и `NewGameVote.Start(arg, extraVariantsCount)`. Около 1.538.
- `MapEditor.SetBlockArea` и `MapEditor.GetBlockAreas` — правка и чтение карты областями. Около 1.576.
- Служба `Bots`: `CreateHuman`, `Get`, `All`, `Alive`, `Count`, события `OnNewBot`, `OnBotDeath`, `OnBotRemove`; тип `IBot`. Около 1.577.
- `Bots.PoolSize`. Около 1.581.
- `Room.Close()` и `Permissions.Value`. Около 1.585.
- `Analytics.LogEvent(...)` и тип `AnalyticsParameter` — события аналитики режима. Около 1.595.
- `Inventory.RestoreMagazine`, `Inventory.TrySetFirstItem`, `GetInventoryItemParams` — пополнить магазин и выдать первое оружие. Около 1.604.

## До 1.538 (2023 — начало 2024)

Подготовка к API 2.0. Всё это давно есть у всех игроков.

### Добавлено
- `Player.Position`, `Player.PositionIndex`, `Player.Rotation`, `Player.SetPositionAndRotation` — координаты и телепорт игрока. Около 1.508.
- `Inventory.Restore` — пополнить патроны. Около 1.514.
- `room.PopupsEnable`, `room.PopUp`, `player.PopUp`, `team.PopUp` — всплывающие окна. Около 1.515.
- `ContextedProperties.BuildSpeed` и `StartBlocksCount`. Около 1.519.
- `Players.All`, `Teams.All`, `Team.Players`, `Id`/`Count`/`All` у групп точек появления. Около 1.532.
