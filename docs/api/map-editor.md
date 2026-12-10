# MapEditor

Ставить, стирать и читать блоки карты из скрипта, а также узнавать, кто и что поменял на карте.

| | |
|---|---|
| **Импорт** | `import { MapEditor } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты; остальным изменения приходят по сети |
| **C#-интерфейс** | [`IMapEditorService.cs`](../../Api/RoomServer/Services/MapEditor/IMapEditorService.cs), [`IMapChangeDetails.cs`](../../Api/RoomServer/Services/Build/IMapChangeDetails.cs), [`IMapChange.cs`](../../Api/Basic/IMapChange.cs), [`BlockArea.cs`](../../Api/Basic/Structures/Math/BlockArea.cs) |

## Коротко

- Ставит блоки только хозяин комнаты. Остальным изменения приходят по сети.
- Номер блока `0` стирает блоки. Неизвестный номер блока молча игнорируется.
- `SetBlockRange` и `SetBlockArea` не дают за раз больше 150 блоков по любой оси. У `SetBlock(range)` и `SetBlock(area)` такой проверки нет — следите за объёмом сами.
- `OnMapEdited` приходит только у хозяина комнаты и **до** того, как изменение попало в карту.
- `Index`, `IndexRange` и `BlockArea` импортируются из `pixel_combats/basic`.

## Содержание

- [Служба `MapEditor`](#служба-mapeditor): [`SetBlock(x, y, z, blockId)`](#setblockx-y-z-blockid) · [`SetBlock(index, blockId)`](#setblockindex-blockid) · [`SetBlock(range, blockId)`](#setblockrange-blockid) · [`SetBlock(area, blockId)`](#setblockarea-blockid) · [`SetBlockRange(...)`](#setblockrangexstart-ystart-zstart-xend-yend-zend-blockid) · [`SetBlockArea(blockArea)`](#setblockareablockarea) · [`GetBlockId(x, y, z)`](#getblockidx-y-z) · [`GetBlockId(index)`](#getblockidindex) · [`GetBlockAreas(range)`](#getblockareasrange) · [`OnMapEdited`](#onmapedited)
- [Детали изменения `IMapChangeDetails`](#детали-изменения-imapchangedetails): [`Player`](#player) · [`MapChange`](#mapchange) · [`OldMapData`](#oldmapdata)
- [Тип `IMapChange`](#тип-imapchange): [`BlockId`](#blockid) · [`Range`](#range)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `MapEditor`

### Методы

#### `SetBlock(x, y, z, blockId)`

```ts
SetBlock(x: number, y: number, z: number, blockId: number): void
```

Ставит блок в клетку.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y`, `z` | `number` | координаты клетки |
| `blockId` | `number` | номер блока; `0` стирает |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `SetBlock(index, blockId)`

```ts
SetBlock(index: Index, blockId: number): void
```

Ставит блок в клетку `Index`.

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `Index` | клетка |
| `blockId` | `number` | номер блока; `0` стирает |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `SetBlock(range, blockId)`

```ts
SetBlock(range: IndexRange, blockId: number): void
```

Заливает ящик `IndexRange`. Конец не включается.

| Параметр | Тип | Что это |
|---|---|---|
| `range` | `IndexRange` | ящик клеток |
| `blockId` | `number` | номер блока; `0` стирает |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Размер не ограничен. Держите объём не больше 150 по оси, как у `SetBlockRange`.

#### `SetBlock(area, blockId)`

```ts
SetBlock(area: IArea, blockId: number): void
```

Заливает все ящики зоны.

| Параметр | Тип | Что это |
|---|---|---|
| `area` | `IArea` | зона из [AreaService](areas.md) |
| `blockId` | `number` | номер блока; `0` стирает |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- На каждый ящик зоны — отдельное изменение.

> [!WARNING]
> Размер не ограничен. Держите объём не больше 150 по оси, как у `SetBlockRange`.

#### `SetBlockRange(xStart, yStart, zStart, xEnd, yEnd, zEnd, blockId)`

```ts
SetBlockRange(xStart: number, yStart: number, zStart: number, xEnd: number, yEnd: number, zEnd: number, blockId: number): void
```

Заливает область. **Оба конца включаются.**

| Параметр | Тип | Что это |
|---|---|---|
| `xStart`, `yStart`, `zStart` | `number` | один угол области |
| `xEnd`, `yEnd`, `zEnd` | `number` | другой угол, включительно |
| `blockId` | `number` | номер блока; `0` стирает |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Концы можно давать в любом порядке.
- Больше 150 блоков по любой оси — ошибка в журнале, ничего не меняется.

#### `SetBlockArea(blockArea)`

```ts
SetBlockArea(blockArea: BlockArea): void
```

Заливает `BlockArea`: блок `BlockId` в области `Range`.

| Параметр | Тип | Что это |
|---|---|---|
| `blockArea` | `BlockArea` | `BlockId` + `Range` |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Больше 150 блоков по любой оси — ничего не меняется.

#### `GetBlockId(x, y, z)`

```ts
GetBlockId(x: number, y: number, z: number): number
```

Читает номер блока в клетке.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y`, `z` | `number` | координаты клетки |

**Возвращает:** номер блока; `0` — пусто.

**С версии:** ≤1.733 · **Где работает:** у всех

- Читает карту у того, кто вызвал. У не-хозяина может отставать.

#### `GetBlockId(index)`

```ts
GetBlockId(index: Index): number
```

То же, что `GetBlockId(x, y, z)`, по `Index`.

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `Index` | клетка |

**Возвращает:** номер блока; `0` — пусто.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetBlockAreas(range)`

```ts
GetBlockAreas(range: IndexRange): BlockArea[]
```

Блоки в ящике, сгруппированные в прямоугольные области.

| Параметр | Тип | Что это |
|---|---|---|
| `range` | `IndexRange` | ящик клеток |

**Возвращает:** массив `BlockArea`; области обрезаны по `range`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Это быстрее, чем перебор по клеткам. Для больших областей используйте этот метод.

### События

#### `OnMapEdited`

```ts
OnMapEdited.Add((player: IPlayerApi, details: IMapChangeDetails) => void)
```

Кто-то поменял блоки.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Приходит **до** того, как изменение попало в карту.
- Приходит на каждый квад изменения.
- `details` — [`IMapChangeDetails`](#детали-изменения-imapchangedetails).

## Детали изменения `IMapChangeDetails`

Доступ: второй аргумент `details` в `OnMapEdited`.

### Свойства

#### `Player`

```ts
readonly Player: IPlayerApi | null
```

Кто поменял. То же, что первый аргумент события.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- `null`, если игрок уже вышел.

#### `MapChange`

```ts
readonly MapChange: IMapChange // { BlockId: number, Range: IndexRange }
```

Что ставится и куда.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- `BlockId = 0` — стирание.

#### `OldMapData`

```ts
readonly OldMapData: IMapChange[] // массив { BlockId, Range }
```

Что было в этой области до изменения.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Только чтение.

## Тип `IMapChange`

Изменение прямоугольной области карты: [`MapChange`](#mapchange) и элементы [`OldMapData`](#oldmapdata).

### Свойства

#### `BlockId`

```ts
readonly BlockId: number
```

ID блока. `0` — стирание.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Range`

```ts
readonly Range: IndexRange
```

Область изменения (для массового изменения). Конец `IndexRange` не включается.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

## Примеры

```js
// заложить проход блоком 93 в зоне «bd», потом открыть
import { MapEditor, AreaService } from 'pixel_combats/room';

MapEditor.SetBlock(AreaService.Get('bd'), 93);
// ...
MapEditor.SetBlock(AreaService.Get('bd'), 0);
```

```js
// стена 10×4×1, оба конца включаются
import { MapEditor } from 'pixel_combats/room';

MapEditor.SetBlockRange(0, 10, 0, 9, 13, 0, 1);
```

```js
// очки за постройку: новый блок на пустом месте
import { MapEditor, BreackGraph } from 'pixel_combats/room';

MapEditor.OnMapEdited.Add(function (player, details) {
	if (!player || !details || !details.MapChange) return;
	const change = details.MapChange;
	if (!change.BlockId) return;                       // стирание или поломка
	const old = details.OldMapData;
	if (old && old.length > 0 && old[0].BlockId) return; // было не пусто: смена стадии поломки
	const root = BreackGraph.BlockRoot(change.BlockId);
	// начислить игроку очки за блок root ...
});
```

## Подводные камни

- `OnMapEdited` вызывается **до** записи в карту. `GetBlockId` по только что поставленным клеткам внутри обработчика ещё вернёт старое значение.
- Поломка блоков тоже меняет блоки: стадии поломки, скорее всего, приходят в `OnMapEdited` как замена одного блока другим. Отличайте их по `OldMapData`, как в примере.
- Изменения, которые сделал сам скрипт через `SetBlock`, приходят в `OnMapEdited` от имени игрока-хозяина комнаты. Отличить их от его ручной стройки нельзя — если нужно, ставьте флаг в скрипте перед своим `SetBlock`.
- `SetBlock(range)` и `SetBlock(area)` не проверяют размер. Огромная заливка — большая нагрузка на сеть и телефоны игроков. Держите объём не больше 150 по оси, как у `SetBlockRange`.
- `SetBlockRange` включает оба конца, а `IndexRange` — нет. `SetBlockRange(0,0,0, 9,0,0, id)` и `SetBlock(new IndexRange(0,0,0, 10,1,1), id)` заливают одно и то же.
- Интерфейс `IBlockEditData` в API есть, но не используется и в скрипт не попадает. Используйте `IMapChangeDetails`.

## См. также

- [AreaService](areas.md)
- [BreackGraph](breack-graph.md)
- [Build](build.md)
- [Базовые типы](basic-types.md) — `Index`, `IndexRange`, `Vector3`, `Color`
