# Players

Список игроков в комнате и объект отдельного игрока. Через игрока вы попадаете в его контексты: свойства, спавн, инвентарь, урон и другие.

| | |
|---|---|
| **Импорт** | `import { Players } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; каждый игрок — объект `IPlayerApi` |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IPlayersService`](../../Api/RoomServer/Services/Players/IPlayersService.cs), [`IPlayerApi`](../../Api/RoomServer/Services/Players/IPlayerApi.cs), [`IPopups`](../../Api/RoomServer/Services/Popups/IPopups.cs) |

## Коротко

- `Players` — служба. Каждый игрок — объект `IPlayerApi` (ниже он называется просто «игрок»).
- Скрипт режима выполняется у каждого игрока, но записи действуют только у хозяина комнаты. На остальных устройствах запись молча ничего не делает, ошибки нет.
- У игрока есть короткие ссылки на его контексты: `player.Properties`, `player.Spawns`, `player.Inventory`, `player.Damage`, `player.ContextedProperties`, `player.Timers`, `player.Build`, `player.Ui`.
- `Id` постоянный для игрока. `IdInRoom` — номер в комнате, он меняется при каждом новом заходе.
- Перебирать игроков можно через `for (const p of Players)` или `Players.All`. Оба способа идут по копии списка, поэтому состав можно менять прямо в цикле.

## Содержание

- [Служба `Players`](#служба-players): [`Count`](#count) · [`All`](#all) · [`MaxCount`](#maxcount) · [`MinClientVersion`](#minclientversion) · [`Get(playerId)`](#getplayerid) · [`GetByRoomId(roomId)`](#getbyroomidroomid) · [`GetEnumerator()` — перебор `for...of`](#getenumerator--перебор-forof) · [`OnPlayerConnected`](#onplayerconnected) · [`OnPlayerDisconnected`](#onplayerdisconnected)
- [Игрок `IPlayerApi`](#игрок-iplayerapi): [`Id`](#id) · [`IdInRoom`](#idinroom) · [`NickName`](#nickname) · [`IsOnline`](#isonline) · [`Team`](#team) · [`IsAlive`](#isalive) · [`Position`](#position) · [`PositionIndex`](#positionindex) · [`Rotation`](#rotation) · [`Properties`](#properties) · [`Spawns`](#spawns) · [`Inventory`](#inventory) · [`Damage`](#damage) · [`ContextedProperties`](#contextedproperties) · [`Timers`](#timers) · [`Build`](#build) · [`Ui`](#ui) · [`SetPositionAndRotation(position, rotation)`](#setpositionandrotationposition-rotation) · [`PopUp(text)`](#popuptext) · [`OnTeam`](#onteam) · [`OnIsAlive`](#onisalive) · [`OnIsOnline`](#onisonline) · [`OnNickName`](#onnickname--не-работает)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Players`

### Свойства

#### `Count`

```ts
readonly Count: number
```

Сколько игроков в комнате.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `All`

```ts
readonly All: IPlayerApi[]
```

Все игроки комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Каждый вызов создаёт новый массив. Сохраните его в переменную перед циклом.

#### `MaxCount`

```ts
readonly MaxCount: number
```

Максимум игроков в комнате.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Работает только в комнате.

#### `MinClientVersion`

```ts
readonly MinClientVersion: number
```

Самая старая версия клиента среди игроков в комнате, числом после точки: 1.741 → `741`. Версия каждого игрока — [`player.Properties.ClientVersion`](properties.md#clientversion).

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех

- `0`, если в комнате нет игроков или версия хотя бы одного игрока неизвестна. Тогда считайте, что новой функции может не быть у кого-то из игроков.
- Считается заново при каждом чтении: после входа или выхода игрока значение может измениться. Читайте его там, где решаете, а не один раз при запуске.

> [!WARNING]
> В клиентах до выхода этого свойства его нет: `Players.MinClientVersion` даёт `undefined`. Проверяйте `Players.MinClientVersion !== undefined`.

```js
import { Players } from 'pixel_combats/room';

// новая функция нужна у всех игроков (803 — условный номер версии с этой функцией)
const everyoneHasIt = Players.MinClientVersion !== undefined && Players.MinClientVersion >= 803;
```

### Методы

#### `Get(playerId)`

```ts
Get(playerId: string): IPlayerApi | null
```

Игрок по постоянному `Id`.

| Параметр | Тип | Что это |
|---|---|---|
| `playerId` | `string` | постоянный `Id` игрока |

**Возвращает:** `IPlayerApi` или `null`, если такого игрока нет.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Не передавайте `null` и пустую строку.

#### `GetByRoomId(roomId)`

```ts
GetByRoomId(roomId: number): IPlayerApi | null
```

Игрок по номеру в комнате `IdInRoom`.

| Параметр | Тип | Что это |
|---|---|---|
| `roomId` | `number` | `IdInRoom` игрока |

**Возвращает:** `IPlayerApi` или `null`, если игрока нет.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Быстрее, чем `Get`.

#### `GetEnumerator()` — перебор `for...of`

```ts
for (const player of Players) { /* player: IPlayerApi */ }
```

Перебор всех игроков комнаты (в C# — `GetEnumerator`).

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Перебор идёт по копии списка, поэтому состав можно менять прямо в цикле.

### События

#### `OnPlayerConnected`

```ts
OnPlayerConnected.Add((player: IPlayerApi, players: Players) => void)
```

Игрок вошёл в комнату.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Команды у игрока ещё нет: `player.Team === null`.

#### `OnPlayerDisconnected`

```ts
OnPlayerDisconnected.Add((player: IPlayerApi, players: Players) => void)
```

Игрок вышел из комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> `player.Team` уже `null`, игрок уже удалён из списка. Объект игрока уже закрыт: читайте только `Id` и `IdInRoom`, ничего не записывайте.

## Игрок `IPlayerApi`

`Vector3` и `Index` берутся из `pixel_combats/basic`: `new Vector3(x, y, z)`, `new Index(x, y, z)`.

### Свойства

#### `Id`

```ts
readonly Id: string
```

Постоянный ID игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Подходит как ключ для своих таблиц.

#### `IdInRoom`

```ts
readonly IdInRoom: number
```

Номер игрока в комнате.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Новый при каждом заходе в комнату.

#### `NickName`

```ts
readonly NickName: string
```

Ник игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

- Изменить из режима нельзя.

#### `IsOnline`

```ts
readonly IsOnline: boolean
```

В комнате ли игрок.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Почти всегда `true`: вышедший игрок сразу удаляется из `Players`.

#### `Team`

```ts
readonly Team: ITeamApi | null
```

Команда игрока или `null`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Меняется не сразу после `team.Add`, а когда изменение дойдёт по сети.

#### `IsAlive`

```ts
readonly IsAlive: boolean
```

Жив ли игрок.

**С версии:** ≤1.733 · **Где работает:** у всех

- `false` до первого спавна.
- Каждое устройство считает его само по сетевым сообщениям, см. [Подводные камни](#подводные-камни).

#### `Position`

```ts
Position: Vector3
```

Позиция в мире. Запись телепортирует игрока.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Мёртвого игрока запись не двигает.
- Чтение до первого движения игрока может вернуть `0, 0, 0`.

#### `PositionIndex`

```ts
PositionIndex: Index
```

Блок, в котором стоит игрок. Запись ставит игрока в центр блока.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

#### `Rotation`

```ts
Rotation: Vector3
```

Поворот в градусах. Используются только `x` и `y`.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

> [!NOTE]
> Точность около 1,4°.

#### `Properties`

```ts
readonly Properties: IPlayerPropertiesContext
```

Свойства игрока. То же, что `Properties.GetContext(player)`. См. [Properties](properties.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Spawns`

```ts
readonly Spawns: IPlayerSpawnContext
```

Спавн игрока. См. [Spawns](spawns.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Inventory`

```ts
readonly Inventory: IPlayerInventoryContext
```

Инвентарь игрока. См. [Inventory](inventory.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Damage`

```ts
readonly Damage: IPlayerDamageContext
```

Правила урона для игрока. См. [Damage](damage.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ContextedProperties`

```ts
readonly ContextedProperties: IPlayerContextedPropertiesContext
```

`MaxHp`, скин и другие свойства игрока. См. [contextedProperties](contexted-properties.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Timers`

```ts
readonly Timers: IPlayerTimersContext
```

Таймеры игрока. См. [Timers](timers.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Build`

```ts
readonly Build: IPlayerBuildContext
```

Строительство игрока. См. [Build](build.md).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Ui`

```ts
readonly Ui: IPlayerUIContext
```

Интерфейс игрока. См. [Ui](ui.md).

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `SetPositionAndRotation(position, rotation)`

```ts
SetPositionAndRotation(position: Vector3, rotation: Vector3): void
```

Задаёт позицию и поворот одним сетевым сообщением.

| Параметр | Тип | Что это |
|---|---|---|
| `position` | `Vector3` | новая позиция в мире |
| `rotation` | `Vector3` | новый поворот в градусах |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!TIP]
> Лучше, чем две записи подряд (`Position`, потом `Rotation`).

#### `PopUp(text)`

```ts
PopUp(text: string): void
```

Показывает окно с текстом только этому игроку. Текст может быть ключом локализации.

| Параметр | Тип | Что это |
|---|---|---|
| `text` | `string` | текст или ключ локализации |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Нужен `room.PopupsEnable = true` при запуске скрипта, иначе вызов бросает исключение. См. [Всплывающие окна](popups.md).

### События

#### `OnTeam`

```ts
OnTeam.Add((player: IPlayerApi) => void)
```

Сменилась команда игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> При переходе срабатывает дважды: сначала команда `null`, потом новая.

#### `OnIsAlive`

```ts
OnIsAlive.Add((player: IPlayerApi) => void)
```

Игрок ожил или умер.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnIsOnline`

```ts
OnIsOnline.Add((player: IPlayerApi) => void)
```

Игрок вышел.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Приходит, когда игрока уже нет в `Players`.

#### `OnNickName` — не работает

```ts
OnNickName.Add((player: IPlayerApi) => void)
```

Должно сообщать о смене ника.

**С версии:** ≤1.733 · **Где работает:** нигде (никогда не срабатывает)

> [!CAUTION]
> Не работает: никогда не срабатывает. Ник в комнате не меняется, событие не нужно.

## Примеры

```js
// отметка о входе игрока и телепорт синей команды на точку
import { Players, Teams } from 'pixel_combats/room';
import { Vector3 } from 'pixel_combats/basic';

// отметка о входе игрока
Players.OnPlayerConnected.Add(function (player) {
    player.Properties.Get('Joined').Value = true;
});

// телепорт всех живых игроков синей команды на точку
function teleportBlue() {
    const blue = Teams.Get('Blue');
    for (const p of blue) {
        if (p.IsAlive) p.SetPositionAndRotation(new Vector3(10, 20, 10), new Vector3(0, 90, 0));
    }
}
```

## Подводные камни

- `IsAlive` каждое устройство считает само по сетевым сообщениям. В редких случаях у разных игроков мнение расходится на мгновение.
- Игроки, которые уже были в комнате, когда вы стали хозяином, не дают `OnPlayerConnected`. Для начальной настройки пройдитесь по `Players.All` при старте режима.
- В `OnPlayerDisconnected` объект игрока уже закрыт: читайте только `Id` и `IdInRoom`, ничего не записывайте.
- Чтение `Position` до первого движения игрока может вернуть `0, 0, 0`.

## См. также

- [Teams](teams.md), [Spawns](spawns.md), [Properties](properties.md), [Damage](damage.md), [Inventory](inventory.md), [contextedProperties](contexted-properties.md)
- [Базовые типы](basic-types.md) (`Vector3`, `Index`), [Всплывающие окна](popups.md)
- [Известные ошибки](../known-issues.md)
