# BreackGraph

Как ломаются блоки карты: можно ли ломать, какие блоки, насколько они прочные. Имя пишется с опечаткой `Breack` — так оно называется в API, менять его нельзя.

| | |
|---|---|
| **Импорт** | `import { BreackGraph } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; все настройки общие для комнаты |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IBreackGraphService.cs`](../../Api/RoomServer/Services/BreackGraph/IBreackGraphService.cs) |

## Коротко

- Все настройки общие для комнаты. Записывать может только хозяин комнаты.
- Настройки хранятся в комнате и **не сбрасываются сами** между играми. Задайте их явно в начале режима.
- `BlockRoot(id)` превращает сломанный блок в исходный — удобно, чтобы понять, чей это блок.

## Содержание

- [Служба `BreackGraph`](#служба-breackgraph): [`Damage`](#damage) · [`PlayerBlockDmg`](#playerblockdmg) · [`PlayerBlockBoost`](#playerblockboost) · [`WeakBlocks`](#weakblocks) · [`BreackAll`](#breackall) · [`OnlyPlayerBlocksDmg`](#onlyplayerblocksdmg) · [`BlockRoot(blockId)`](#blockrootblockid) · [`OnOptions`](#onoptions)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `BreackGraph`

### Свойства

#### `Damage`

```ts
Damage: boolean
```

Можно ли вообще ломать блоки. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `PlayerBlockDmg`

```ts
PlayerBlockDmg: boolean
```

Можно ли ломать блоки, поставленные игроками. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `PlayerBlockBoost`

```ts
PlayerBlockBoost: boolean
```

Блоки игроков прочнее.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `WeakBlocks`

```ts
WeakBlocks: boolean
```

Все блоки слабее.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `BreackAll`

```ts
BreackAll: boolean
```

Ломается любой блок, включая металл, лаву и т. п.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `OnlyPlayerBlocksDmg`

```ts
OnlyPlayerBlocksDmg: boolean
```

Ломаются только блоки игроков.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

### Методы

#### `BlockRoot(blockId)`

```ts
BlockRoot(blockId: number): number
```

Находит исходный (целый) блок для сломанного.

| Параметр | Тип | Что это |
|---|---|---|
| `blockId` | `number` | номер блока, возможно сломанного |

**Возвращает:** номер исходного блока. `0` даёт `0`; неизвестный номер возвращается как есть.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnOptions`

```ts
OnOptions.Add((service: IBreackGraphService) => void)
```

Изменились настройки.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> У хозяина комнаты событие приходит дважды на одну запись. Обработчик должен спокойно переживать повтор.

## Примеры

```js
// командный бой: карта цела, ломаются только постройки игроков, и они покрепче
import { BreackGraph } from 'pixel_combats/room';

BreackGraph.OnlyPlayerBlocksDmg = true;
BreackGraph.PlayerBlockBoost = true;
BreackGraph.WeakBlocks = false;
BreackGraph.BreackAll = false;
```

```js
// редактор: ломается всё и легко
import { BreackGraph } from 'pixel_combats/room';

BreackGraph.OnlyPlayerBlocksDmg = false;
BreackGraph.WeakBlocks = true;
BreackGraph.BreackAll = true;
```

```js
// чей блок стоит в точке, даже если он побит
import { BreackGraph, MapEditor } from 'pixel_combats/room';

const root = BreackGraph.BlockRoot(MapEditor.GetBlockId(10, 5, 10));
```

## Подводные камни

- Все флаги лежат в одном общем значении комнаты. Задавайте их подряд в начале скрипта, у хозяина комнаты.
- Значения остаются от прошлой игры в той же комнате. Не полагайтесь на «по умолчанию» — пишите все флаги, которые важны режиму.
- `OnOptions` у хозяина приходит дважды. Обработчик должен спокойно переживать повтор.

## См. также

- [Build](build.md)
- [MapEditor](map-editor.md) — событие `OnMapEdited` и поломка блоков
