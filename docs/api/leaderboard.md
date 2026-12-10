# LeaderBoard

Таблица игроков и команд: какие столбцы показывать и в каком порядке сортировать.

| | |
|---|---|
| **Импорт** | `import { LeaderBoard } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | столбцы — только у хозяина комнаты, у остальных молча ничего не делает; функции веса задаются у каждого игрока |
| **C#-интерфейс** | [`ILeaderBoardService.cs`](../../Api/RoomServer/Services/LeaderBoard/ILeaderBoardService.cs), [`DisplayValueHeader.cs`](../../Api/RoomServer/Services/LeaderBoard/DisplayValueHeader.cs), [`LeaderBoardPlayerItem.cs`](../../Api/RoomServer/Services/LeaderBoard/LeaderBoardPlayerItem.cs), [`LeaderBoardTeamItem.cs`](../../Api/RoomServer/Services/LeaderBoard/LeaderBoardTeamItem.cs), [`ApiFunc.cs`](../../Api/RoomServer/Basic/ApiFunc.cs) |

## Коротко

- Столбцы таблицы — это свойства игрока. Вы задаёте список `DisplayValueHeader`, где `Value` — имя свойства игрока.
- Порядок строк задают функции веса: больше вес — выше строка. Сортировка идёт у каждого игрока на его устройстве.
- Столбцы задаёт хозяин комнаты. У остальных запись молча ничего не делает.
- Функции веса задавайте при запуске скрипта. Скрипт выполняется у всех, поэтому функция появится у каждого игрока.

## Содержание

- [Служба `LeaderBoard`](#служба-leaderboard): [`PlayerLeaderBoardValues`](#playerleaderboardvalues) · [`TeamLeaderBoardValue`](#teamleaderboardvalue) · [`PlayersWeightGetter`](#playersweightgetter) · [`TeamWeightGetter`](#teamweightgetter) · [`GetPlayers()`](#getplayers) · [`GetPlayers(team)`](#getplayersteam) · [`GetTeams()`](#getteams) · [`Compare(x, y)`](#comparex-y)
- [Функция веса `ApiFunc`](#функция-веса-apifunc): [`Set(action)`](#setaction) · [`Remove()`](#remove)
- [Столбец `DisplayValueHeader`](#столбец-displayvalueheader): [`Value`](#value) · [`DisplayName`](#displayname) · [`ShortDisplayName`](#shortdisplayname)
- [Строки результата `LeaderBoardPlayerItem` и `LeaderBoardTeamItem`](#строки-результата-leaderboardplayeritem-и-leaderboardteamitem): [`Player`](#player) · [`Weight`](#weight) · [`Team`](#team) · [`Weight`](#weight-1)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `LeaderBoard`

### Свойства

#### `PlayerLeaderBoardValues`

```ts
PlayerLeaderBoardValues: DisplayValueHeader[]
```

Столбцы таблицы игроков по порядку. Каждый столбец показывает свойство игрока с именем `Value`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Каждое присваивание отправляет весь массив по сети, даже если он не изменился. Присваивайте один раз при запуске.

#### `TeamLeaderBoardValue`

```ts
TeamLeaderBoardValue: DisplayValueHeader
```

Значение команды для таблицы.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> В текущем клиенте мы не нашли места, где это значение выводится. Поведение не проверено.

#### `PlayersWeightGetter`

```ts
PlayersWeightGetter: ApiFunc<IPlayerApi, number>  // .Set((player: IPlayerApi) => number) / .Remove()
```

Функция веса игрока для сортировки: больше вес — выше строка. Задаётся через `.Set(fn)`, снимается `.Remove()`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Функция вызывается очень часто и должна вернуть целое число. Подробности — в [подводных камнях](#подводные-камни).

#### `TeamWeightGetter`

```ts
TeamWeightGetter: ApiFunc<ITeamApi, number>  // .Set((team: ITeamApi) => number)
```

Функция веса команды для сортировки. Задаётся через `.Set(fn)`.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `GetPlayers()`

```ts
GetPlayers(): LeaderBoardPlayerItem[]
```

Все игроки комнаты по убыванию веса.

**Возвращает:** список элементов `{ Player, Weight }` ([`LeaderBoardPlayerItem`](#строки-результата-leaderboardplayeritem-и-leaderboardteamitem)).

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> До версии клиента после 1.802 поле `Weight` у элементов этого списка из JS не читается: `undefined`. `Player` читается.
> Исправление готовится (см. [журнал изменений](../../CHANGELOG.md#готовится)). Проверяйте `item.Weight !== undefined`;
> в старых клиентах вес игрока берите из своего свойства, а порядок игроков — из `GetPlayers(team)`.

#### `GetPlayers(team)`

```ts
GetPlayers(team: ITeamApi): IPlayerApi[]
```

Игроки команды по убыванию веса.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** список игроков команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetTeams()`

```ts
GetTeams(): LeaderBoardTeamItem[]
```

Все команды по убыванию веса.

**Возвращает:** список элементов `{ Team, Weight }` ([`LeaderBoardTeamItem`](#строки-результата-leaderboardplayeritem-и-leaderboardteamitem)).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Compare(x, y)`

```ts
Compare(x: IPlayerApi, y: IPlayerApi): number
```

Сравнивает двух игроков по весу. Служебный член: через него клиент сортирует таблицу.

| Параметр | Тип | Что это |
|---|---|---|
| `x` | `IPlayerApi` | первый игрок |
| `y` | `IPlayerApi` | второй игрок |

**Возвращает:** `number` — результат сравнения.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Не используйте в режиме: для порядка игроков есть `GetPlayers(team)`.

## Функция веса `ApiFunc`

Тип свойств [`PlayersWeightGetter`](#playersweightgetter) и [`TeamWeightGetter`](#teamweightgetter): функция, которую задаёт режим, а вызывает клиент. C#: [`ApiFunc.cs`](../../Api/RoomServer/Basic/ApiFunc.cs).

### Методы

#### `Set(action)`

```ts
Set(action: (arg) => any): void
```

Задаёт функцию. Новый вызов `Set` заменяет прежнюю функцию: функция одна.

| Параметр | Тип | Что это |
|---|---|---|
| `action` | `(arg) => any` | функция от одного аргумента (игрок или команда), возвращает значение |

**С версии:** ≤1.733 · **Где работает:** у всех (на устройстве, где выполняется код)

- Число из JS клиент приводит к типу результата: для целого — к ближайшему целому. Значение другого типа превращается в значение по умолчанию (`0`).

#### `Remove()`

```ts
Remove(): void
```

Снимает функцию, заданную через `Set`. Дальше клиент берёт свою функцию C#, если она задана, иначе значение по умолчанию (`0`).

**С версии:** ≤1.733 · **Где работает:** у всех (на устройстве, где выполняется код)

## Столбец `DisplayValueHeader`

Импорт: `import { DisplayValueHeader } from 'pixel_combats/basic';`. Создаётся конструктором `new DisplayValueHeader(value, displayName, shortDisplayName)` или обычным объектом с теми же полями ([пример](#примеры)). Подробно — в [базовых типах](basic-types.md).

### Свойства

#### `Value`

```ts
Value: string
```

Имя свойства игрока, которое показывает столбец.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `DisplayName`

```ts
DisplayName: string | null
```

Заголовок столбца (можно ключ перевода). Если `null` — показывается `Value`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ShortDisplayName`

```ts
ShortDisplayName: string | null
```

Короткий заголовок. Таблица показывает его, если он задан; если `null` — `DisplayName`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Строки результата `LeaderBoardPlayerItem` и `LeaderBoardTeamItem`

Элементы списков `GetPlayers()` и `GetTeams()`. Создавать их самому не нужно.

| Тип | Поле | Тип поля | Что это |
|---|---|---|---|
| `LeaderBoardPlayerItem` | [`Player`](#player) | `IPlayerApi` | игрок |
| `LeaderBoardPlayerItem` | [`Weight`](#weight) | `number` | вес игрока |
| `LeaderBoardTeamItem` | [`Team`](#team) | `ITeamApi` | команда |
| `LeaderBoardTeamItem` | [`Weight`](#weight-1) | `number` | вес команды |

### Свойства `LeaderBoardPlayerItem`

#### `Player`

```ts
Player: IPlayerApi
```

Игрок.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Weight`

```ts
Weight: number
```

Вес игрока в лидерборде: значение [`PlayersWeightGetter`](#playersweightgetter) на момент вызова `GetPlayers()`. По нему `GetPlayers()` сортирует игроков по убыванию.

**С версии:** после 1.802 · **Где работает:** у всех

> [!WARNING]
> В клиентах до 1.802 включительно `Weight` из JS не читается: `undefined`. Проверяйте `item.Weight !== undefined`;
> в старых клиентах вес игрока берите из своего свойства.

### Свойства `LeaderBoardTeamItem`

#### `Team`

```ts
Team: ITeamApi
```

Команда.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Weight`

```ts
Weight: number
```

Вес команды в лидерборде: значение [`TeamWeightGetter`](#teamweightgetter) на момент вызова `GetTeams()`. По нему `GetTeams()` сортирует команды по убыванию.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// столбцы таблицы и сортировка по очкам
import { DisplayValueHeader } from 'pixel_combats/basic';
import { LeaderBoard } from 'pixel_combats/room';

LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort'),
	new DisplayValueHeader('Scores', 'Statistics/Scores', 'Statistics/ScoresShort')
];
LeaderBoard.TeamLeaderBoardValue = new DisplayValueHeader('Scores', 'Statistics/Scores', 'Statistics/Scores');

LeaderBoard.PlayersWeightGetter.Set(function (player) {
	const v = player.Properties.Get('Scores').Value;
	return typeof v === 'number' ? v : 0;
});
LeaderBoard.TeamWeightGetter.Set(function (team) {
	const v = team.Properties.Get('Scores').Value;
	return typeof v === 'number' ? v : 0;
});
```

```js
// объект вместо конструктора тоже работает
LeaderBoard.PlayerLeaderBoardValues = [
	{ Value: 'Kills', DisplayName: 'Statistics/Kills', ShortDisplayName: 'Statistics/KillsShort' }
];
```

```js
// лучший игрок команды
const list = LeaderBoard.GetPlayers(team);
const best = list.length > 0 ? list[0] : null;
```

## Подводные камни

- Функция веса должна быть быстрой. При сортировке её вызывают по два раза на каждое сравнение, у каждого игрока. Не делайте в ней циклов и запросов к другим службам.
- Функция веса должна вернуть число. Не число превращается в `0` без сообщения. `NaN`, `Infinity` и числа за пределами ±2 миллиардов дают ошибку. Держите веса в разумных пределах: сравнение вычитает один вес из другого.
- Дробный вес округляется до целого.
- Присваивайте `PlayerLeaderBoardValues` один раз при запуске. Каждое присваивание — новое сетевое сообщение, даже если массив тот же.
- Столбец показывает свойство игрока из `player.Properties`. Если свойство никто не записал, ячейка пустая.

## См. также

- [Базовые типы](basic-types.md) — `DisplayValueHeader`
- [Game](game.md) — `GameOver(...)`
- [Ui](ui.md)
- [Properties](properties.md)
- [Свойства и контексты](../concepts/properties-and-contexts.md)
