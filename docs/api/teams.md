# Teams

Команды в комнате: создать, найти, перевести игрока.

| | |
|---|---|
| **Импорт** | `import { Teams } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; каждая команда — объект `ITeamApi` |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`ITeamsService`](../../Api/RoomServer/Services/Teams/ITeamsService.cs), [`ITeamApi`](../../Api/RoomServer/Services/Teams/ITeamApi.cs), [`IPopups`](../../Api/RoomServer/Services/Popups/IPopups.cs) |

## Коротко

- `Teams.Add(id, name, color)` создаёт команду. Делайте это один раз при старте режима, у хозяина комнаты.
- Игрок сам в команду не попадает. Когда он выбирает команду в меню, приходит `OnRequestJoinTeam`, а режим решает, добавить ли его (`team.Add(player)`).
- Все изменения состава доходят по сети не сразу. `player.Team` и `team.Count` обновятся через мгновение после `team.Add`. Реагируйте на событие `OnPlayerChangeTeam`, а не на строку после `Add`.
- `Teams.Get(id)` для несуществующего `id` не возвращает `null`: он выдаёт пустую неактивную команду. Проверяйте `team.IsActive`.
- Удалить команду из режима нельзя.

## Содержание

- [Служба `Teams`](#служба-teams): [`All`](#all) · [`TeamsCount`](#teamscount) · [`Add(id, name, color)`](#addid-name-color) · [`Get(teamId)`](#getteamid) · [`Contains(teamId)`](#containsteamid) · [`TryGetTeam(teamId, out team)`](#trygetteamteamid-out-team) · [`GetEnumerator()` — перебор `for...of`](#getenumerator--перебор-forof) · [`OnRequestJoinTeam`](#onrequestjointeam) · [`OnPlayerChangeTeam`](#onplayerchangeteam) · [`OnAddTeam`](#onaddteam) · [`OnRemoveTeam`](#onremoveteam--не-работает)
- [Команда `ITeamApi`](#команда-iteamapi): [`Id`](#id) · [`Name`](#name) · [`Color`](#color) · [`IsActive`](#isactive) · [`Count`](#count) · [`Players`](#players) · [`Properties`](#properties) · [`Spawns`](#spawns) · [`Inventory`](#inventory) · [`Damage`](#damage) · [`ContextedProperties`](#contextedproperties) · [`Timers`](#timers) · [`Build`](#build) · [`Ui`](#ui) · [`GetAlivePlayersCount()`](#getaliveplayerscount) · [`Contains(player)`](#containsplayer) · [`Add(player)`](#addplayer) · [`Remove(player)`](#removeplayer) · [`Clear()`](#clear) · [`PopUp(text)`](#popuptext) · [`GetEnumerator()` — перебор `for...of`](#getenumerator--перебор-forof-1) · [`OnAddPlayer`](#onaddplayer) · [`OnRemove`](#onremove)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Teams`

### Свойства

#### `All`

```ts
readonly All: ITeamApi[]
```

Все команды.

**С версии:** ≤1.733 · **Где работает:** у всех

- Включает неактивные команды.
- Каждый вызов создаёт новый массив.

#### `TeamsCount`

```ts
readonly TeamsCount: number
```

Сколько команд.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Считает и неактивные команды.

### Методы

#### `Add(id, name, color)`

```ts
Add(id: string, name: string, color: Color): void
```

Создаёт команду.

| Параметр | Тип | Что это |
|---|---|---|
| `id` | `string` | ID команды; без точки |
| `name` | `string` | имя для игроков; проходит через локализацию |
| `color` | `Color` | цвет из `pixel_combats/basic` |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Команда с таким `id` уже есть — ничего не происходит, переименовать или перекрасить так нельзя. Пустое `name` — команда не создаётся, ошибка пишется только в журнал клиента.

#### `Get(teamId)`

```ts
Get(teamId: string): ITeamApi | null
```

Команда по `id`.

| Параметр | Тип | Что это |
|---|---|---|
| `teamId` | `string` | ID команды |

**Возвращает:** `ITeamApi`. Нет команды — неактивную пустую команду (`IsActive === false`), без события. Пустой `id` — `null`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Опечатка в `id` тихо вернёт пустую команду. Проверяйте `team.IsActive`.

#### `Contains(teamId)`

```ts
Contains(teamId: string): boolean
```

Есть ли команда с таким `id`.

| Параметр | Тип | Что это |
|---|---|---|
| `teamId` | `string` | ID команды |

**Возвращает:** `true`, если команда есть.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Вернёт `true` и для пустой команды, которую создал `Get`. Надёжнее `Teams.Get(id).IsActive`.

#### `TryGetTeam(teamId, out team)`

```ts
TryGetTeam(teamId: string, out team: ITeamApi): boolean
```

Попытка получить команду.

| Параметр | Тип | Что это |
|---|---|---|
| `teamId` | `string` | ID команды |
| `team` | `ITeamApi` | выходной параметр C# (`out`) |

**Возвращает:** `true`, если команда найдена.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Из JS неудобен из-за `out`. Используйте `Get` + `IsActive`.

#### `GetEnumerator()` — перебор `for...of`

```ts
for (const team of Teams) { /* team: ITeamApi */ }
```

Перебор команд.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnRequestJoinTeam`

```ts
OnRequestJoinTeam.Add((player: IPlayerApi, team: ITeamApi, teams: Teams) => void)
```

Игрок попросил перейти в команду (выбрал её в меню).

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Режим сам вызывает `team.Add(player)`.
- Проверяйте `team.IsActive`.

#### `OnPlayerChangeTeam`

```ts
OnPlayerChangeTeam.Add((player: IPlayerApi, teams: Teams) => void)
```

Игрок сменил команду.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Срабатывает и когда игрок остался без команды.

#### `OnAddTeam`

```ts
OnAddTeam.Add((team: ITeamApi, teams: Teams) => void)
```

Появилась команда.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Приходит и при каждом изменении имени или цвета.

#### `OnRemoveTeam` — не работает

```ts
OnRemoveTeam.Add((team: ITeamApi, teams: Teams) => void)
```

Команда удалена.

**С версии:** ≤1.733 · **Где работает:** нигде (никогда не срабатывает)

> [!CAUTION]
> Не работает на практике: удалить команду из режима нельзя, поэтому событие не приходит.

## Команда `ITeamApi`

### Свойства

#### `Id`

```ts
readonly Id: string
```

ID команды.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Не используйте точку в `id`.

#### `Name`

```ts
readonly Name: string
```

Имя, которое видят игроки.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Color`

```ts
readonly Color: Color
```

Цвет команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IsActive`

```ts
readonly IsActive: boolean
```

Команда создана через `Teams.Add`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Count`

```ts
readonly Count: number
```

Сколько игроков в команде.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Players`

```ts
readonly Players: IPlayerApi[]
```

Игроки команды.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Копия: каждый вызов создаёт новый массив.

Свойства-контексты ниже — настройки на уровне команды. Каждое — то же, что `<Служба>.GetContext(team)`.

#### `Properties`

```ts
readonly Properties: ITeamPropertiesContext
```

Свойства команды. См. [Properties](properties.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Spawns`

```ts
readonly Spawns: ITeamSpawnContext
```

Спавн команды. См. [Spawns](spawns.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Inventory`

```ts
readonly Inventory: ITeamInventoryContext
```

Инвентарь команды. См. [Inventory](inventory.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Damage`

```ts
readonly Damage: ITeamDamageContext
```

Правила урона для команды. См. [Damage](damage.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ContextedProperties`

```ts
readonly ContextedProperties: ITeamContextedPropertiesContext
```

`MaxHp`, скин и другие свойства команды. См. [contextedProperties](contexted-properties.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Timers`

```ts
readonly Timers: ITeamTimersContext
```

Таймеры команды. См. [Timers](timers.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Build`

```ts
readonly Build: ITeamBuildContext
```

Строительство команды. См. [Build](build.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Ui`

```ts
readonly Ui: ITeamUIContext
```

Интерфейс команды. См. [Ui](ui.md).

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `GetAlivePlayersCount()`

```ts
GetAlivePlayersCount(): number
```

Сколько живых игроков в команде. Использует `player.IsAlive`.

**Возвращает:** число живых игроков.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Contains(player)`

```ts
Contains(player: IPlayerApi): boolean
```

Есть ли игрок в команде.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок; не `null` |

**Возвращает:** `true`, если игрок в команде.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Не передавайте `null`.

#### `Add(player)`

```ts
Add(player: IPlayerApi): void
```

Переводит игрока в эту команду.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Ограничения размера команды нет — следите сами.
- Можно добавить и в неактивную команду, не делайте так.
- Сразу после вызова `player.Team` ещё старое, см. [Подводные камни](#подводные-камни).

#### `Remove(player)`

```ts
Remove(player: IPlayerApi): void
```

Убирает игрока из команды. Игрока нет в команде — ничего не происходит.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Clear()`

```ts
Clear(): void
```

Убирает из команды всех игроков.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `PopUp(text)`

```ts
PopUp(text: string): void
```

Окно с текстом.

| Параметр | Тип | Что это |
|---|---|---|
| `text` | `string` | текст или ключ локализации |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Работает не так, как ожидается: окно видят все игроки комнаты, а не только команда. Обход: `for (const p of team) p.PopUp(text)`. Нужен `room.PopupsEnable = true` при запуске скрипта.

#### `GetEnumerator()` — перебор `for...of`

```ts
for (const player of team) { /* player: IPlayerApi */ }
```

Перебор игроков команды.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Перебор идёт по копии списка.

### События

#### `OnAddPlayer`

```ts
OnAddPlayer.Add((team: ITeamApi, player: IPlayerApi) => void)
```

В команду пришёл игрок.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Приходит после `player.OnTeam`.

#### `OnRemove`

```ts
OnRemove.Add((team: ITeamApi, player: IPlayerApi) => void)
```

Игрок ушёл из команды.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// две команды, точки спавна, вход по выбору в меню и спавн после перехода
import { Teams } from 'pixel_combats/room';
import { Color } from 'pixel_combats/basic';

Teams.Add('Blue', 'Teams/Blue', new Color(0, 0, 1));
Teams.Add('Red', 'Teams/Red', new Color(1, 0, 0));
const blue = Teams.Get('Blue');
const red = Teams.Get('Red');

// точки спавна с карты: группа 1 — синие, группа 2 — красные
blue.Spawns.SpawnPointsGroups.Add(1);
red.Spawns.SpawnPointsGroups.Add(2);

// игрок выбрал команду в меню — пускаем, только если команда существует
Teams.OnRequestJoinTeam.Add(function (player, team) {
    if (team.IsActive) team.Add(player);
});

// игрок попал в команду — спавним
Teams.OnPlayerChangeTeam.Add(function (player) {
    if (player.Team) player.Spawns.Spawn();
});
```

## Подводные камни

- `Teams.Get` с опечаткой в `id` тихо вернёт пустую команду, и игроки «пропадут». Храните `id` в константах.
- Повторный `Teams.Add` с тем же `id` не меняет имя и цвет.
- Сразу после `team.Add(player)` поле `player.Team` ещё старое. Логику «после перехода» пишите в `OnPlayerChangeTeam`.
- `Team.PopUp` показывает окно всем — см. [`PopUp(text)`](#popuptext).

## См. также

- [TeamsBalancer](teams-balancer.md), [Players](players.md), [Spawns](spawns.md)
- [Базовые типы](basic-types.md) (`Color`), [Всплывающие окна](popups.md)
- [Известные ошибки](../known-issues.md)
