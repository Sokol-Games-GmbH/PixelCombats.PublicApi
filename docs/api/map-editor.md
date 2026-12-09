# MapEditor

Ставить, стирать и читать блоки карты из скрипта, а также узнавать, кто и что поменял на карте. Импорт: `import { MapEditor } from 'pixel_combats/room';`

## Коротко
- Ставит блоки только хозяин комнаты. Остальным изменения приходят по сети.
- Номер блока `0` стирает блоки. Неизвестный номер блока молча игнорируется.
- `SetBlockRange` и `SetBlockArea` не дают за раз больше 150 блоков по любой оси. У `SetBlock(range)` и `SetBlock(area)` такой проверки нет — следите за объёмом сами.
- `OnMapEdited` приходит только у хозяина комнаты и **до** того, как изменение попало в карту.

## Члены
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `SetBlock(x, y, z, blockId)` | метод | ставит блок в клетку | ≤1.733 | только у хозяина |
| `SetBlock(index, blockId)` | метод | ставит блок в клетку `Index` | ≤1.733 | только у хозяина |
| `SetBlock(range, blockId)` | метод | заливает ящик `IndexRange` (конец не включается) | ≤1.733 | только у хозяина; без ограничения размера |
| `SetBlock(area, blockId)` | метод | заливает все ящики зоны | ≤1.733 | только у хозяина; без ограничения размера; одно изменение на каждый ящик |
| `SetBlockRange(x1, y1, z1, x2, y2, z2, blockId)` | метод | заливает область, **оба конца включаются** | ≤1.733 | только у хозяина; концы можно давать в любом порядке; больше 150 по оси — ошибка в журнале, ничего не меняется |
| `SetBlockArea(blockArea)` | метод | заливает `BlockArea` (`BlockId` + `Range`) | ≤1.733 | только у хозяина; больше 150 по оси — ничего не меняется |
| `GetBlockId(x, y, z)` | метод → число | номер блока в клетке, `0` — пусто | ≤1.733 | читает карту у того, кто вызвал; у не-хозяина может отставать |
| `GetBlockId(index)` | метод → число | то же по `Index` | ≤1.733 | |
| `GetBlockAreas(range)` | метод → `BlockArea[]` | блоки в ящике, сгруппированные в прямоугольные области | ≤1.733 | быстрее, чем перебор по клеткам; области обрезаны по `range` |
| `OnMapEdited` | событие `(player, details)` | кто-то поменял блоки | ≤1.733 | только у хозяина; до применения; на каждый квад изменения |

### IMapChangeDetails (`details` в `OnMapEdited`)
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `Player` | свойство (чтение) → `IPlayerApi` | кто поменял | ≤1.733 | то же, что первый аргумент события; `null`, если игрок уже вышел |
| `MapChange` | свойство (чтение) → `{ BlockId, Range }` | что ставится и куда | ≤1.733 | `BlockId = 0` — стирание |
| `OldMapData` | свойство (чтение) → массив `{ BlockId, Range }` | что было в этой области до изменения | ≤1.733 | только чтение |

`Index`, `IndexRange` и `BlockArea` импортируются из `pixel_combats/basic`.

## Примеры
```js
import { MapEditor, AreaService } from 'pixel_combats/room';

// заложить проход блоком 93 в зоне «bd», потом открыть
MapEditor.SetBlock(AreaService.Get('bd'), 93);
// ...
MapEditor.SetBlock(AreaService.Get('bd'), 0);
```

```js
import { MapEditor } from 'pixel_combats/room';

// стена 10×4×1, оба конца включаются
MapEditor.SetBlockRange(0, 10, 0, 9, 13, 0, 1);
```

```js
import { MapEditor, BreackGraph } from 'pixel_combats/room';

// очки за постройку: новый блок на пустом месте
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

## Связанные страницы
- [AreaService](areas.md)
- [BreackGraph](breack-graph.md)
- [Build](build.md)
- [Базовые типы](basic-types.md) — `Index`, `IndexRange`, `Vector3`, `Color`
