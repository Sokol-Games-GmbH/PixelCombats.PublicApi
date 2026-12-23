# Build и BuildBlocksSet

`Build` — что игрокам разрешено строить и какими инструментами: набор блоков, полёт, режим строительства, заливка и т. п. `BuildBlocksSet` — готовые наборы блоков.

| | |
|---|---|
| **Импорт** | `import { Build, BuildBlocksSet } from 'pixel_combats/room';` |
| **Что это** | `Build` — служба комнаты; контексты комнаты, команды и игрока. `BuildBlocksSet` — служба комнаты, готовые наборы |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IBuildService.cs`](../../Api/RoomServer/Services/Build/IBuildService.cs) (там же `IBuildContext`), [`IBuildBlocksSetEnum.cs`](../../Api/RoomServer/Services/Build/IBuildBlocksSetEnum.cs), [`IBlocksSet.cs`](../../Api/RoomServer/Services/Build/IBlocksSet.cs) |

## Коротко

- Настройки задаются в контексте: `Build.GetContext()` — для всех, `team.Build` или `Build.GetContext(team)` — для команды, `player.Build` или `Build.GetContext(player)` — для игрока. Игрок берёт значение из своего контекста, если его нет — из команды, затем из комнаты.
- Каждая настройка — свойство с `.Value` (чтение и запись) и `.Reset()` (сбросить к значению уровня выше). Записывать может только хозяин комнаты.
- По умолчанию всё запрещено, а набор блоков пустой (`BuildBlocksSet.NullSet`).
- Ставить блоки из скрипта — через [MapEditor](map-editor.md), ломкость блоков — через [BreackGraph](breack-graph.md).

## Содержание

- [Служба `Build`](#служба-build): [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer)
- [Контекст строительства `IBuildContext`](#контекст-строительства-ibuildcontext): [`BlocksSet`](#blocksset) · [`BuildModeEnable`](#buildmodeenable) · [`FlyEnable`](#flyenable) · [`Pipette`](#pipette) · [`FloodFill`](#floodfill) · [`FillQuad`](#fillquad) · [`RemoveQuad`](#removequad) · [`QuadChangeEnable`](#quadchangeenable) · [`BuildRangeEnable`](#buildrangeenable) · [`BalkLenChange`](#balklenchange) · [`BalkLen`](#balklen--не-работает) · [`CollapseChangeEnable`](#collapsechangeenable) · [`SetSkyEnable`](#setskyenable) · [`GenMapEnable`](#genmapenable) · [`ChangeCameraPointsEnable`](#changecamerapointsenable) · [`RenameMapEnable`](#renamemapenable) · [`ChangeMapAuthorsEnable`](#changemapauthorsenable) · [`LoadMapEnable`](#loadmapenable) · [`ChangeSpawnsEnable`](#changespawnsenable) · [`BuildBlockId`](#buildblockid)
- [Служба `BuildBlocksSet`](#служба-buildblocksset): [`NullSet`](#nullset) · [`All`](#all) · [`AllClear`](#allclear) · [`Blue`](#blue) · [`Red`](#red) · [`Green`](#green) · [`Get(id)`](#getid)
- [Набор блоков `IBlocksSet`](#набор-блоков-iblocksset): [`Id`](#id) · [`Count`](#count) · [`Contains(id)`](#containsid) · [`GetByIndex(index)`](#getbyindexindex)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Build`

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomBuildContext
```

Настройки строительства для всех.

**Возвращает:** контекст строительства комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeamApi): ITeamBuildContext
```

Настройки строительства для команды. То же, что `team.Build`.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** контекст строительства команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerBuildContext
```

Настройки строительства для игрока. То же, что `player.Build`.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** контекст строительства игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

## Контекст строительства `IBuildContext`

Один и тот же набор членов у комнаты, команды и игрока. Все свойства — `IApiProp`: читайте и пишите `.Value`, сбрасывайте к уровню выше через `.Reset()`. Запись только у хозяина комнаты.

### Свойства

#### `BlocksSet`

```ts
readonly BlocksSet: IApiProp<IBlocksSet>
```

Какими блоками можно строить. По умолчанию `NullSet` — ничем.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Блок не из набора игрок поставить не сможет.

#### `BuildModeEnable`

```ts
readonly BuildModeEnable: IApiProp<boolean>
```

Режим строительства. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `FlyEnable`

```ts
readonly FlyEnable: IApiProp<boolean>
```

Полёт. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Pipette`

```ts
readonly Pipette: IApiProp<boolean>
```

Пипетка: взять блок с карты. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `FloodFill`

```ts
readonly FloodFill: IApiProp<boolean>
```

Инструмент заливки. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Комментарии в интерфейсе у `FloodFill` и `FillQuad` перепутаны. Точное поведение инструментов не гарантируется: проверьте их в своей комнате, прежде чем включать игрокам.

#### `FillQuad`

```ts
readonly FillQuad: IApiProp<boolean>
```

Инструмент заливки квада. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- См. оговорку у [`FloodFill`](#floodfill).

#### `RemoveQuad`

```ts
readonly RemoveQuad: IApiProp<boolean>
```

Удаление квадов. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `QuadChangeEnable`

```ts
readonly QuadChangeEnable: IApiProp<boolean>
```

Рисование квадами. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `BuildRangeEnable`

```ts
readonly BuildRangeEnable: IApiProp<boolean>
```

Строительство областями и правка зон на карте. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Также открывает редактор зон в игре.

#### `BalkLenChange`

```ts
readonly BalkLenChange: IApiProp<boolean>
```

Можно ли менять длину балки. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `BalkLen` — не работает

```ts
readonly BalkLen: IApiProp<number>
```

Длина балки. По умолчанию `10`.

**С версии:** ≤1.733 · **Где работает:** нигде (ни на что не влияет)

> [!CAUTION]
> Значение нигде не используется и ничего не меняет.

#### `CollapseChangeEnable`

```ts
readonly CollapseChangeEnable: IApiProp<boolean>
```

Можно ли менять, сколько блоков может обрушиться. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `SetSkyEnable`

```ts
readonly SetSkyEnable: IApiProp<boolean>
```

Можно ли менять небо. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `GenMapEnable`

```ts
readonly GenMapEnable: IApiProp<boolean>
```

Можно ли генерировать карту. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `ChangeCameraPointsEnable`

```ts
readonly ChangeCameraPointsEnable: IApiProp<boolean>
```

Можно ли менять точки обзора камеры. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `RenameMapEnable`

```ts
readonly RenameMapEnable: IApiProp<boolean>
```

Можно ли переименовывать карту. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `ChangeMapAuthorsEnable`

```ts
readonly ChangeMapAuthorsEnable: IApiProp<boolean>
```

Можно ли менять список авторов карты. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `LoadMapEnable`

```ts
readonly LoadMapEnable: IApiProp<boolean>
```

Можно ли загружать карту. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `ChangeSpawnsEnable`

```ts
readonly ChangeSpawnsEnable: IApiProp<boolean>
```

Можно ли менять точки возрождения. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `BuildBlockId`

```ts
readonly BuildBlockId: IApiProp<number>
```

Блок в руках игрока.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Есть только в контексте игрока (`IPlayerBuildContext`).

## Служба `BuildBlocksSet`

Готовые наборы блоков для `BlocksSet`.

### Свойства

#### `NullSet`

```ts
readonly NullSet: IBlocksSet
```

Пустой набор: строить нельзя.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `All`

```ts
readonly All: IBlocksSet
```

Все блоки.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `AllClear`

```ts
readonly AllClear: IBlocksSet
```

Все целые (не сломанные) блоки.

**С версии:** ≤1.733 · **Где работает:** у всех

- Так делают редакторские режимы.

#### `Blue`

```ts
readonly Blue: IBlocksSet
```

Набор синей команды.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> В комментарии интерфейса цвета `Blue` и `Red` перепутаны. Официальные режимы дают `Blue` синей команде.

#### `Red`

```ts
readonly Red: IBlocksSet
```

Набор красной команды.

**С версии:** ≤1.733 · **Где работает:** у всех

- См. оговорку у [`Blue`](#blue).

#### `Green`

```ts
readonly Green: IBlocksSet
```

Набор блоков для зомби: зелёный командный блок. ID набора 5: блок 600 и стадии разрушения 601–604.

**С версии:** 1.805 · **Где работает:** у всех

- Если на сцене нет зелёного набора, возвращается [`NullSet`](#nullset).

> [!WARNING]
> У старых клиентов свойства нет: `BuildBlocksSet.Green` даёт `undefined`. Что увидит игрок со старым клиентом, если режим даст ему набор 5, не гарантируется — не давайте этот набор таким игрокам.

### Методы

#### `Get(id)`

```ts
Get(id: number): IBlocksSet
```

Набор по номеру.

| Параметр | Тип | Что это |
|---|---|---|
| `id` | `number` | номер набора |

**Возвращает:** набор блоков. Неизвестный номер даёт пустой набор без ошибки.

**С версии:** ≤1.733 · **Где работает:** у всех

## Набор блоков `IBlocksSet`

Доступ: свойства и `Get(id)` службы `BuildBlocksSet`, значение `BlocksSet.Value`.

### Свойства

#### `Id`

```ts
readonly Id: number
```

Номер набора.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Count`

```ts
readonly Count: number
```

Сколько блоков в наборе.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `Contains(id)`

```ts
Contains(id: number): boolean
```

Проверяет, есть ли блок в наборе.

| Параметр | Тип | Что это |
|---|---|---|
| `id` | `number` | номер блока |

**Возвращает:** `true`, если блок есть в наборе.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetByIndex(index)`

```ts
GetByIndex(index: number): number
```

Номер блока по порядку в наборе.

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `number` | порядковый номер в наборе |

**Возвращает:** номер блока; за пределами набора — `0`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// командный бой со стройкой: каждой команде свои блоки
import { Build, BuildBlocksSet, Teams } from 'pixel_combats/room';

const blue = Teams.Get('Blue');
const red = Teams.Get('Red');
blue.Build.BlocksSet.Value = BuildBlocksSet.Blue;
red.Build.BlocksSet.Value = BuildBlocksSet.Red;
```

```js
// режим-редактор: всё разрешено всем
import { Build, BuildBlocksSet } from 'pixel_combats/room';

const b = Build.GetContext();
b.BlocksSet.Value = BuildBlocksSet.AllClear;
b.BuildModeEnable.Value = true;
b.FlyEnable.Value = true;
b.Pipette.Value = true;
b.FloodFill.Value = true;
b.FillQuad.Value = true;
b.RemoveQuad.Value = true;
b.BuildRangeEnable.Value = true;
```

```js
// одному игроку запретить полёт, остальным оставить
player.Build.FlyEnable.Value = false;
// вернуть как у команды/комнаты
player.Build.FlyEnable.Reset();
```

## Подводные камни

- Пока `BlocksSet` равен `NullSet`, строить нечем, даже если `BuildModeEnable = true`.
- Значение в контексте игрока перекрывает команду и комнату. Если правка в комнате «не действует» на игрока, проверьте, не записано ли что-то в его контексте, и вызовите `Reset()`.
- `BalkLen` ничего не меняет.
- На подписку на изменение свойства (`OnValue`) из скрипта не рассчитывайте — читайте `.Value`, когда нужно.

## См. также

- [Окна инструментов в комнате](../room-tools.md) — что видит строитель: консоль, преассеты, сохранение карты
- [MapEditor](map-editor.md) — ставить и читать блоки
- [BreackGraph](breack-graph.md) — ломкость блоков
- [Команды](teams.md)
- [Игроки](players.md)
