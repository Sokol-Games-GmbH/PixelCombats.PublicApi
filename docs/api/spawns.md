# Spawns

Появление игроков на карте: где, когда и можно ли вообще.

| | |
|---|---|
| **Импорт** | `import { Spawns } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; контексты спавна комнаты, команды (`team.Spawns`) и игрока (`player.Spawns`) |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`ISpawnsService.cs`](../../Api/RoomServer/Services/Spawn/ISpawnsService.cs) (там же контексты), [`ISpawnPointsGroupIndexSet.cs`](../../Api/RoomServer/Services/Spawn/ISpawnPointsGroupIndexSet.cs), [`ISpawnPointsData.cs`](../../Api/RoomServer/Services/Spawn/ISpawnPointsData.cs), [`ISpawnPointsGroup.cs`](../../Api/RoomServer/Services/Spawn/ISpawnPointsGroup.cs), [`SpawnPoint.cs`](../../Api/RoomServer/Services/Spawn/SpawnPoint.cs), [`SpawnArgs.cs`](../../Api/RoomServer/Services/Spawn/SpawnArgs.cs) |

## Коротко

- Настройки спавна живут в трёх контекстах: комната `Spawns.GetContext()`, команда `team.Spawns`, игрок `player.Spawns`. Игрок берёт значение со своего уровня, если не задано — с команды, потом с комнаты.
- Точки спавна берутся из групп, которые автор карты расставил в редакторе. Номер группы на карте: `0` — общие точки, `1` — синяя команда, `2` — красная. Команде указывают номера групп: `blue.Spawns.SpawnPointsGroups.Add(1)`, `red.Spawns.SpawnPointsGroups.Add(2)`. Так делают все официальные режимы.
- `player.Spawns.Spawn()` спавнит игрока. Живого игрока он спавнит заново: переносит на точку и даёт новую жизнь.
- После смерти, когда пройдёт `RespawnTime`, у игрока появляется кнопка возрождения; по нажатию хозяин комнаты вызывает для него `Spawn()` (с проверкой `Enable` и `TimeToSpawn`). Режиму можно ничего не делать. Если нужен мгновенный спавн без кнопки, вызовите `Spawn()` в `Damage.OnDeath`.
- Все записи и `Spawn()`/`Despawn()` работают только у хозяина комнаты.

## Содержание

- [Служба `Spawns`](#служба-spawns): [`DefaultNoTeamSpawnPointsGroupId`](#defaultnoteamspawnpointsgroupid) · [`DefaultRedTeamSpawnPointsGroupId`](#defaultredteamspawnpointsgroupid--имя-перепутано) · [`DefaultBlueTeamSpawnPointsGroupId`](#defaultblueteamspawnpointsgroupid--имя-перепутано) · [`SpawnPoints`](#spawnpoints) · [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer) · [`GetSpawnRotation(x, z, lookX, lookZ)`](#getspawnrotationx-z-lookx-lookz) · [`OnSpawn`](#onspawn) · [`OnDespawn`](#ondespawn)
- [Контекст спавна `ISpawnContext`](#контекст-спавна-ispawncontext): [`Enable`](#enable) · [`RespawnEnable`](#respawnenable) · [`RespawnTime`](#respawntime) · [`AutoRespawn`](#autorespawn) · [`SpawnPointsGroups`](#spawnpointsgroups) · [`CustomSpawnPoints`](#customspawnpoints) · [`DefaultSpawnArgs`](#defaultspawnargs--не-работает) · [`Spawn()`](#spawn) · [`Spawn(spawnPoint)`](#spawnspawnpoint) · [`Spawn(args)`](#spawnargs) · [`Spawn(spawnPoint, args)`](#spawnspawnpoint-args) · [`Despawn()`](#despawn) · [`OnSpawn`](#onspawn-1) · [`OnDespawn`](#ondespawn-1)
- [Контекст игрока `IPlayerSpawnContext`](#контекст-игрока-iplayerspawncontext): [`IsSpawned`](#isspawned) · [`TimeToSpawn`](#timetospawn)
- [Набор номеров групп `ISpawnPointsGroupIndexSet`](#набор-номеров-групп-ispawnpointsgroupindexset): [`Count`](#count) · [`All`](#all) · [`Add(index)`](#addindex) · [`Remove(index)`](#removeindex) · [`Clear()`](#clear) · [`Contains(index)`](#containsindex) · [`Random()`](#random) · [`OnAdd`](#onadd) · [`OnRemove`](#onremove--не-работает)
- [База групп `ISpawnPointsData`](#база-групп-ispawnpointsdata): [`All`](#all-1) · [`GetAllSpawnPointsGroups()`](#getallspawnpointsgroups) · [`GetGroup(id)`](#getgroupid)
- [Группа точек `ISpawnPointsGroup`](#группа-точек-ispawnpointsgroup): [`Id`](#id) · [`Count`](#count-1) · [`All`](#all-2) · [`GetRandomSpawnpoint()`](#getrandomspawnpoint) · [`Add(x, y, z, angle)`](#addx-y-z-angle) · [`Add(spawnPoint)`](#addspawnpoint) · [`Remove(x, y, z)`](#removex-y-z) · [`Remove(position)`](#removeposition) · [`Clear()`](#clear-1) · [`OnAdd`](#onadd-1) · [`OnRemove`](#onremove)
- [Типы](#типы): [`SpawnPoint`](#spawnpoint) · [`SpawnArgs`](#spawnargs-1)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Spawns`

### Свойства

#### `DefaultNoTeamSpawnPointsGroupId`

```ts
readonly DefaultNoTeamSpawnPointsGroupId: number
```

Номер группы общих точек: `0`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `DefaultRedTeamSpawnPointsGroupId` — имя перепутано

```ts
readonly DefaultRedTeamSpawnPointsGroupId: number
```

Возвращает `1`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> **Имя перепутано:** на картах группа `1` — точки **синей** команды. Пишите номера `1` и `2` сами.

#### `DefaultBlueTeamSpawnPointsGroupId` — имя перепутано

```ts
readonly DefaultBlueTeamSpawnPointsGroupId: number
```

Возвращает `2`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> **Имя перепутано:** на картах группа `2` — точки **красной** команды. Пишите номера `1` и `2` сами.

#### `SpawnPoints`

```ts
readonly SpawnPoints: ISpawnPointsData
```

Все группы точек спавна карты. Члены — в разделе [`ISpawnPointsData`](#база-групп-ispawnpointsdata).

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomSpawnContext
```

Контекст спавна комнаты. Члены — в разделе [`ISpawnContext`](#контекст-спавна-ispawncontext).

**Возвращает:** контекст спавна комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeam): ITeamSpawnContext
```

Контекст спавна команды. То же, что `team.Spawns`.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeam` | команда |

**Возвращает:** контекст спавна команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerSpawnContext
```

Контекст спавна игрока. То же, что `player.Spawns`.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** контекст спавна игрока; его дополнительные члены — в разделе [`IPlayerSpawnContext`](#контекст-игрока-iplayerspawncontext).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetSpawnRotation(x, z, lookX, lookZ)`

```ts
GetSpawnRotation(x: number, z: number, lookX: number, lookZ: number): number
```

Угол поворота (−180…180°), чтобы из точки `x, z` смотреть на `lookX, lookZ`.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `z` | `number` | точка спавна |
| `lookX`, `lookZ` | `number` | куда смотреть |

**Возвращает:** `number` — угол в градусах.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Удобно для `Angle` своей точки — см. `setPersonalPoint` в [примерах](#примеры).

### События

#### `OnSpawn`

```ts
OnSpawn.Add((player: IPlayerApi, spawnPoint: SpawnPoint, spawns: Spawns) => void)
```

Любой игрок заспавнился.

**С версии:** ≤1.733 · **Где работает:** у всех

- Приходит первым — раньше событий контекстов.

#### `OnDespawn`

```ts
OnDespawn.Add((player: IPlayerApi, spawns: Spawns) => void)
```

Игрок убран с карты.

**С версии:** ≤1.733 · **Где работает:** у всех

## Контекст спавна `ISpawnContext`

Доступ: `Spawns.GetContext()` (комната), `team.Spawns` (команда), `player.Spawns` (игрок). Члены ниже есть у всех трёх уровней.

### Свойства

#### `Enable`

```ts
Enable: boolean
```

Разрешён ли спавн. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Проверяется у игрока, его команды и комнаты: `false` на любом уровне запрещает спавн.

> [!WARNING]
> Уже живых **не** убирает — вызовите `Despawn()` сами.

#### `RespawnEnable`

```ts
RespawnEnable: boolean
```

Доступна ли игроку кнопка возрождения после смерти. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

> [!WARNING]
> Работает **только у комнаты**: `Spawns.GetContext().RespawnEnable`. У команды и игрока значение ни на что не влияет.

#### `RespawnTime`

```ts
readonly RespawnTime: IApiProp<number>  // .Value
```

Сколько секунд игрок ждёт после смерти, прежде чем сможет возродиться. По умолчанию 5.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Пишите `.Value`: `Spawns.GetContext().RespawnTime.Value = 10`.
- Работает на всех трёх уровнях.

#### `AutoRespawn`

```ts
readonly AutoRespawn: IApiProp<boolean>  // .Value
```

Автовозрождение: после смерти, когда истёк `RespawnTime`, клиент игрока сам шлёт запрос возрождения, без кнопки. По умолчанию `false`.

**С версии:** 1.805 · **Где работает:** у всех (запись — только у хозяина)

- Работает на всех трёх уровнях. Значение читается в момент, когда истёк таймер, из текущего контекста: игрок → его команда → комната. Переход мёртвого в другую команду учитывается.
- Запрос идёт тем же путём, что нажатие кнопки возрождения. При выключенном `RespawnEnable` запроса нет. Повтор — не чаще раза в 1,5 с.
- `RespawnTime` берётся в момент смерти: смена команды мёртвым таймер не сбрасывает.
- Первое появление при входе в комнату свойство не трогает: только возрождение после смерти.

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.AutoRespawn !== undefined` перед записью. Игрок со старым клиентом возрождается кнопкой, как раньше.

#### `SpawnPointsGroups`

```ts
readonly SpawnPointsGroups: ISpawnPointsGroupIndexSet
```

Из каких групп карты брать точки. Члены — в разделе [`ISpawnPointsGroupIndexSet`](#набор-номеров-групп-ispawnpointsgroupindexset).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `CustomSpawnPoints`

```ts
readonly CustomSpawnPoints: ISpawnPointsGroup
```

Свои точки этого контекста. Если в группе есть хотя бы одна точка, спавн берёт их, а не группы карты. Члены — в разделе [`ISpawnPointsGroup`](#группа-точек-ispawnpointsgroup).

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Порядок поиска точки: свои точки игрока → команды → комнаты, потом группы игрока → команды → комнаты.

#### `DefaultSpawnArgs` — не работает

```ts
DefaultSpawnArgs: SpawnArgs  // у игрока только чтение
```

Задуман как аргументы спавна по умолчанию (тип [`SpawnArgs`](#spawnargs-1)).

**С версии:** ≤1.733 · **Где работает:** нигде (ни на что не влияет)

> [!CAUTION]
> **Не работает:** `Spawn()` игрока всегда берёт стандартные аргументы, запись у комнаты или команды ни на что не влияет. Нужную логику (задержку, запрет) делайте через `Enable` и `TimeToSpawn`.

### Методы

#### `Spawn()`

```ts
Spawn(): void
```

Заспавнить. У комнаты — всех игроков, у команды — всех её игроков, у игрока — его.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Учитывает `Enable` и `TimeToSpawn`.
- Живого игрока спавнит заново: переносит на точку и даёт новую жизнь.

#### `Spawn(spawnPoint)`

```ts
Spawn(spawnPoint: SpawnPoint): void
```

Заспавнить в указанной точке.

| Параметр | Тип | Что это |
|---|---|---|
| `spawnPoint` | [`SpawnPoint`](#spawnpoint) | точка спавна |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Не рассчитывайте, что `SpawnPoint` удастся собрать в JS, — проще задать `CustomSpawnPoints`.

#### `Spawn(args)`

```ts
Spawn(args: SpawnArgs): void
```

Спавн с аргументами [`SpawnArgs`](#spawnargs-1).

| Параметр | Тип | Что это |
|---|---|---|
| `args` | `SpawnArgs` | аргументы спавна |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Не рассчитывайте, что `SpawnArgs` удастся собрать в JS. Надёжнее вызывать [`Spawn()`](#spawn) без аргументов.

#### `Spawn(spawnPoint, args)`

```ts
Spawn(spawnPoint: SpawnPoint, args: SpawnArgs): void
```

Спавн в указанной точке с аргументами [`SpawnArgs`](#spawnargs-1).

| Параметр | Тип | Что это |
|---|---|---|
| `spawnPoint` | `SpawnPoint` | точка спавна |
| `args` | `SpawnArgs` | аргументы спавна |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Не рассчитывайте, что `SpawnPoint` и `SpawnArgs` удастся собрать в JS. Надёжнее задать `CustomSpawnPoints` и вызвать [`Spawn()`](#spawn) без аргументов.

#### `Despawn()`

```ts
Despawn(): void
```

Убрать с карты игроков этого контекста.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

### События

#### `OnSpawn`

```ts
OnSpawn.Add((player: IPlayerApi, spawnPoint: SpawnPoint, context: ISpawnContext) => void)
```

Игрок этого контекста заспавнился. Третий аргумент — сам контекст (комнаты, команды или игрока).

**С версии:** ≤1.733 · **Где работает:** у всех

- Есть у всех трёх уровней. Порядок: служба → игрок → команда → комната.

#### `OnDespawn`

```ts
OnDespawn.Add((player: IPlayerApi, context: ISpawnContext) => void)
```

Игрок этого контекста убран.

**С версии:** ≤1.733 · **Где работает:** у всех

- Приходит и когда игрок остался без команды или вышел из комнаты. При уходе из команды `IsSpawned` не сбрасывается.
- Порядок: служба → комната → команда → игрок (обратный `OnSpawn`).

## Контекст игрока `IPlayerSpawnContext`

Доступ: `player.Spawns`. Кроме членов [`ISpawnContext`](#контекст-спавна-ispawncontext), у него есть:

### Свойства

#### `IsSpawned`

```ts
readonly IsSpawned: boolean
```

Был ли игрок заспавнен и не убран `Despawn()`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Смерть его **не** сбрасывает. Для «жив ли» используйте `player.IsAlive` (см. [Players](players.md)).

#### `TimeToSpawn`

```ts
TimeToSpawn: number
```

Сколько секунд игроку ещё нельзя спавниться через `Spawn()`.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- После смерти сама не ставится; задайте её в `Damage.OnDeath`, если нужна.

## Набор номеров групп `ISpawnPointsGroupIndexSet`

Доступ: `ctx.SpawnPointsGroups`. Набор номеров групп точек карты; его можно перебирать `for...of` без копии массива.

### Свойства

#### `Count`

```ts
readonly Count: number
```

Сколько номеров в наборе.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `All`

```ts
readonly All: number[]
```

Копия набора.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Новый массив на каждый вызов — берите один раз до цикла.

### Методы

#### `Add(index)`

```ts
Add(index: number): void
```

Добавляет номер группы.

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `number` | номер группы точек на карте |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Remove(index)`

```ts
Remove(index: number): void
```

Убирает номер группы.

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `number` | номер группы |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Удаление приходит событием `OnAdd`, а не `OnRemove` — см. [`OnRemove`](#onremove--не-работает).

#### `Clear()`

```ts
Clear(): void
```

Очищает набор.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Contains(index)`

```ts
Contains(index: number): boolean
```

Есть ли номер в наборе.

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `number` | номер группы |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Random()`

```ts
Random(): number
```

Случайный номер из набора.

**Возвращает:** `number`; для пустого набора — `0`.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnAdd`

```ts
OnAdd.Add((index: number) => void)
```

Номер добавлен.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Срабатывает и при удалении. После `OnAdd` проверяйте `Contains(index)`.

#### `OnRemove` — не работает

```ts
OnRemove.Add((index: number) => void)
```

Задуман как «номер удалён».

**С версии:** ≤1.733 · **Где работает:** нигде (никогда не срабатывает)

> [!CAUTION]
> **Не работает:** никогда не срабатывает, при удалении приходит `OnAdd`. Обход: в `OnAdd` проверяйте `Contains(index)` — `false` значит номер удалён.

## База групп `ISpawnPointsData`

Доступ: `Spawns.SpawnPoints`. Все группы точек карты; базу можно перебирать `for...of` без копии массива.

### Свойства

#### `All`

```ts
readonly All: ISpawnPointsGroup[]
```

Все группы.

**С версии:** ≤1.733 · **Где работает:** у всех

- Включает и пустые группы.
- Новый массив на каждый вызов — берите один раз до цикла.

### Методы

#### `GetAllSpawnPointsGroups()`

```ts
GetAllSpawnPointsGroups(): IEnumerator<ISpawnPointsGroup>  // MoveNext() / Current
```

Перебор групп карты через `MoveNext()`/`Current`.

**Возвращает:** перечислитель групп.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Комментарий в C#-интерфейсе обещает только непустые группы, но перебор включает и пустые.

#### `GetGroup(id)`

```ts
GetGroup(id: number): ISpawnPointsGroup
```

Группа по номеру.

| Параметр | Тип | Что это |
|---|---|---|
| `id` | `number` | номер группы |

**Возвращает:** группу; если её нет — новую пустую.

**С версии:** ≤1.733 · **Где работает:** у всех

## Группа точек `ISpawnPointsGroup`

Это группы из `Spawns.SpawnPoints` и `ctx.CustomSpawnPoints`. Группу можно перебирать `for...of` (элементы — [`SpawnPoint`](#spawnpoint)) без копии массива.

### Свойства

#### `Id`

```ts
readonly Id: number
```

Номер группы.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Count`

```ts
readonly Count: number
```

Сколько точек в группе.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `All`

```ts
readonly All: SpawnPoint[]
```

Копия точек группы.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Новый массив на каждый вызов — берите один раз до цикла.

### Методы

#### `GetRandomSpawnpoint()`

```ts
GetRandomSpawnpoint(): SpawnPoint
```

Случайная точка группы.

**Возвращает:** [`SpawnPoint`](#spawnpoint).

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> На пустой группе бросает исключение. Сначала проверьте `Count > 0`.

#### `Add(x, y, z, angle)`

```ts
Add(x: number, y: number, z: number, angle: number): void
```

Добавляет точку. Точка в той же позиции заменяется.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y`, `z` | `number` | клетка карты (целые) |
| `angle` | `number` | угол поворота в градусах |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Список обновится после сетевого эха.

#### `Add(spawnPoint)`

```ts
Add(spawnPoint: SpawnPoint): void
```

Добавляет точку. Точка в той же позиции заменяется.

| Параметр | Тип | Что это |
|---|---|---|
| `spawnPoint` | [`SpawnPoint`](#spawnpoint) | точка |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Список обновится после сетевого эха.

#### `Remove(x, y, z)`

```ts
Remove(x: number, y: number, z: number): void
```

Удаляет точку в этой клетке.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y`, `z` | `number` | клетка карты |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Remove(position)`

```ts
Remove(position: Index): void
```

Удаляет точку по позиции.

| Параметр | Тип | Что это |
|---|---|---|
| `position` | `Index` | клетка карты, см. [базовые типы](basic-types.md) |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Clear()`

```ts
Clear(): void
```

Удаляет все точки группы.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

### События

#### `OnAdd`

```ts
OnAdd.Add((spawnPoint: SpawnPoint) => void)
```

Точка добавлена.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnRemove`

```ts
OnRemove.Add((spawnPoint: SpawnPoint) => void)
```

Точка удалена.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Смена угла в той же точке = `OnRemove` + `OnAdd`.

## Типы

### Структуры

#### `SpawnPoint`

```ts
{ Position: Index, Angle: number }
```

Точка спавна: клетка карты и угол поворота в градусах.

**С версии:** ≤1.733 · **Где работает:** у всех

- `Index` — см. [базовые типы](basic-types.md).
- Не рассчитывайте, что `SpawnPoint` удастся создать в JS; точки, которые возвращает API, читать можно.

#### `SpawnArgs`

```ts
{ Enable: boolean, TimeToSpawn: boolean, AddSpawns: boolean, DefaultSpawnPoint: boolean, Player: boolean, Team: boolean, Room: boolean }
```

Аргументы спавна. По умолчанию все флаги `true`.

| Поле | Что значит |
|---|---|
| `Enable` | учитывать `Enable` контекста |
| `TimeToSpawn` | учитывать `TimeToSpawn` игрока |
| `AddSpawns` | прибавлять счётчик спавнов — не работает |
| `DefaultSpawnPoint` | нет точки — спавн в запасном месте |
| `Player`, `Team`, `Room` | какие уровни настроек учитывать |

**С версии:** ≤1.733 · **Где работает:** только у хозяина (в `Spawn(args)`)

> [!CAUTION]
> `AddSpawns` ничего не делает. Счётчик спавнов ведите сами: `player.Properties.Spawns.Value += 1` в `OnSpawn`. Не рассчитывайте, что `SpawnArgs` удастся собрать в JS: тип устарел, и его могут убрать.

## Примеры

```js
// точки команд, время возрождения, своя точка и мгновенный спавн
import { Spawns, Teams, Damage } from 'pixel_combats/room';

const blue = Teams.Get('Blue');
const red = Teams.Get('Red');
// на картах группа 1 — точки синих, группа 2 — точки красных
blue.Spawns.SpawnPointsGroups.Add(1);
red.Spawns.SpawnPointsGroups.Add(2);

// возрождение через 10 секунд для всех
Spawns.GetContext().RespawnTime.Value = 10;

// своя точка для одного игрока: смотрит на центр карты
function setPersonalPoint(player, x, y, z) {
    const angle = Spawns.GetSpawnRotation(x, z, 0, 0);
    player.Spawns.CustomSpawnPoints.Clear();
    player.Spawns.CustomSpawnPoints.Add(x, y, z, angle);
}

// мгновенный спавн после смерти
Damage.OnDeath.Add(function (player) {
    player.Spawns.Spawn();
});
```

## Подводные камни

- `Enable = false` запрещает новые спавны, но не убирает живых. Для «стоп, все в лобби» вызовите ещё `Spawns.GetContext().Despawn()`.
- `Spawn()` на живом игроке — это телепорт с новой жизнью. Проверьте `player.IsAlive`, если так не задумано.
- Если подходящей точки нет нигде, игрок появится в запасном месте на поверхности карты.
- Если точка спавна оказалась внутри блоков, игра освобождает место под игрока.
- Повторный спавн того же игрока быстрее чем через секунду может не дать `OnSpawn` для хозяина комнаты.
- `IsSpawned` остаётся `true` у мёртвого.
- Не берите номера групп из `DefaultRedTeamSpawnPointsGroupId` и `DefaultBlueTeamSpawnPointsGroupId`: их имена не совпадают с картами, и команды появятся на чужих точках. Синим — группа `1`, красным — `2`.
- `SpawnArgs.AddSpawns` ничего не делает. Счётчик спавнов ведите сами: `player.Properties.Spawns.Value += 1` в `OnSpawn`.

## См. также

- [Players](players.md) — `player.IsAlive`, `player.Spawns`
- [Teams](teams.md) — `team.Spawns`
- [Damage](damage.md) — `Damage.OnDeath`
- [Базовые типы](basic-types.md) — `Index`
