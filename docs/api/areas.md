# AreaService

Зоны на карте: именованные наборы ящиков и тэгов. По зонам работают [триггеры](area-triggers.md), [подсветка](area-view.md) и [редактор карты](map-editor.md).

| | |
|---|---|
| **Импорт** | `import { AreaService } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IAreaService.cs`](../../Api/RoomServer/Services/Areas/IAreaService.cs) (там же `IArea`), [`ITagsSet.cs`](../../Api/RoomServer/Services/Areas/ITagsSet.cs), [`IRangesSet.cs`](../../Api/RoomServer/Services/Areas/IRangesSet.cs) |

## Коротко

- Зона = имя + ящики `IndexRange` (`area.Ranges`) + тэги (`area.Tags`). Зоны хранятся в свойствах комнаты и видны всем.
- Менять ящики и тэги может только хозяин комнаты. У остальных запись молча ничего не делает.
- Каждое изменение ящиков или тэгов — полная перезапись зоны по сети. Как менять зоны дёшево — в [Зоны и триггеры](../concepts/areas-and-triggers.md).
- `area.Contains(index)` **не работает**. Проверяйте попадание точки сами ([пример](#примеры)).
- Зоны из файла карты приходят не сразу: повторите `GetByTag` в `Map.OnLoad`.

## Содержание

- [Служба `AreaService`](#служба-areaservice): [`All`](#all) · [`Get(name)`](#getname) · [`GetByTag(tag)`](#getbytagtag) · [`GetEnumerator()`](#getenumerator) · [`OnArea`](#onarea)
- [Зона `IArea`](#зона-iarea): [`Name`](#name) · [`Tags`](#tags) · [`Ranges`](#ranges) · [`IsEmpty`](#isempty) · [`Contains(index)`](#containsindex--не-работает) · [`OnEmpty`](#onempty) · [`OnData`](#ondata)
- [Тэги зоны `ITagsSet`](#тэги-зоны-itagsset): [`Count`](#count) · [`All`](#all-1) · [`Add(tag)`](#addtag) · [`Remove(tag)`](#removetag) · [`Contains(tag)`](#containstag) · [`Clear()`](#clear)
- [Ящики зоны `IRangesSet`](#ящики-зоны-irangesset): [`Area`](#area) · [`Count`](#count-1) · [`All`](#all-2) · [`Add(range)`](#addrange) · [`Remove(range)`](#removerange) · [`Contains(range)`](#containsrange) · [`Clear()`](#clear-1) · [`GetAveragePosition()`](#getaverageposition) · [тип `IndexRange`](#тип-ящика-indexrange)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `AreaService`

### Свойства

#### `All`

```ts
readonly All: IArea[]
```

Все зоны комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

- Новый массив на каждый вызов — берите один раз до цикла.
- Включает пустые зоны, созданные через `Get`.

### Методы

#### `Get(name)`

```ts
Get(name: string): IArea
```

Зона по имени. Если зоны нет, создаёт пустую и вызывает `OnArea`.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя зоны |

**Возвращает:** `IArea` — зону (существующую или новую пустую).

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Опечатка в имени не даёт ошибки — вы просто получите пустую зону.

#### `GetByTag(tag)`

```ts
GetByTag(tag: string): IArea[]
```

Все зоны с тэгом.

| Параметр | Тип | Что это |
|---|---|---|
| `tag` | `string` | тэг зон |

**Возвращает:** `IArea[]` — новый массив на каждый вызов.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> В начале скрипта может быть пустым, пока не загрузилась карта. Повторите вызов в `Map.OnLoad`.

#### `GetEnumerator()`

```ts
GetEnumerator(): IEnumerator<IArea>  // MoveNext() / Current
```

Перебор всех зон через `MoveNext()`/`Current`.

**Возвращает:** перечислитель `IArea`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Не создавайте зоны внутри перебора: поведение не проверено.

### События

#### `OnArea`

```ts
OnArea.Add((area: IArea, service: AreaService) => void)
```

Зона добавлена или изменилась.

**С версии:** ≤1.733 · **Где работает:** у всех

- У хозяина приходит дважды на одну запись.
- Приходит и на `Get` новой зоны.

## Зона `IArea`

### Свойства

#### `Name`

```ts
readonly Name: string
```

Имя зоны.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Tags`

```ts
readonly Tags: ITagsSet
```

Тэги зоны. Члены — в разделе [`ITagsSet`](#тэги-зоны-itagsset).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Ranges`

```ts
readonly Ranges: IRangesSet
```

Ящики зоны. Члены — в разделе [`IRangesSet`](#ящики-зоны-irangesset).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IsEmpty`

```ts
readonly IsEmpty: boolean
```

`true`, если в зоне нет ни ящиков, ни тэгов.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Пустая зона не хранится в комнате.

### Методы

#### `Contains(index)` — не работает

```ts
Contains(index: Index): boolean
```

Задуман как проверка «клетка внутри зоны».

| Параметр | Тип | Что это |
|---|---|---|
| `index` | `Index` | клетка карты |

**Возвращает:** по интерфейсу `boolean`, на деле выбрасывает ошибку.

**С версии:** ≤1.733 · **Где работает:** нигде (выбрасывает ошибку)

> [!CAUTION]
> **Не работает**: выбрасывает ошибку. Используйте свою проверку по `Ranges.All` — функция `areaHas` в [примерах](#примеры).

### События

#### `OnEmpty`

```ts
OnEmpty.Add((area: IArea) => void)
```

Изменилось `IsEmpty`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnData`

```ts
OnData.Add((area: IArea) => void)
```

Что-то изменилось в зоне.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> У хозяина приходит дважды на одну запись.

## Тэги зоны `ITagsSet`

Доступ: `area.Tags`.

### Свойства

#### `Count`

```ts
readonly Count: number
```

Сколько тэгов.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `All`

```ts
readonly All: string[]
```

Все тэги. Новый массив на каждый вызов.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `Add(tag)`

```ts
Add(tag: string): boolean
```

Добавляет тэг. Перезаписывает зону целиком.

| Параметр | Тип | Что это |
|---|---|---|
| `tag` | `string` | тэг |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Remove(tag)`

```ts
Remove(tag: string): boolean
```

Убирает тэг. Перезаписывает зону целиком.

| Параметр | Тип | Что это |
|---|---|---|
| `tag` | `string` | тэг |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Contains(tag)`

```ts
Contains(tag: string): boolean
```

Есть ли тэг.

| Параметр | Тип | Что это |
|---|---|---|
| `tag` | `string` | тэг |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Clear()`

```ts
Clear(): void
```

Убирает все тэги.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Пишет в сеть, если у зоны когда-либо были тэги (даже если сейчас их нет).

## Ящики зоны `IRangesSet`

Доступ: `area.Ranges`. Сам ящик — тип [`IndexRange`](#тип-ящика-indexrange).

### Свойства

#### `Area`

```ts
readonly Area: IArea
```

Зона, которой принадлежит набор.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Count`

```ts
readonly Count: number
```

Сколько ящиков.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `All`

```ts
readonly All: IndexRange[]
```

Все ящики.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Новый массив на каждый вызов — берите один раз до цикла.

### Методы

#### `Add(range)`

```ts
Add(range: IndexRange): boolean
```

Добавляет ящик. Перезаписывает зону целиком.

| Параметр | Тип | Что это |
|---|---|---|
| `range` | `IndexRange` | ящик |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Отклоняет только точный дубликат; пересекающиеся ящики не сливаются.

#### `Remove(range)`

```ts
Remove(range: IndexRange): boolean
```

Убирает ящик — только с точно такими же координатами.

| Параметр | Тип | Что это |
|---|---|---|
| `range` | `IndexRange` | ящик |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Contains(range)`

```ts
Contains(range: IndexRange): boolean
```

Есть ли в зоне **точно такой же** ящик.

| Параметр | Тип | Что это |
|---|---|---|
| `range` | `IndexRange` | ящик |

**Возвращает:** `boolean`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Это не «точка внутри зоны». Для проверки точки используйте свою функцию (`areaHas` в [примерах](#примеры)).

#### `Clear()`

```ts
Clear(): void
```

Убирает все ящики.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Пишет в сеть, даже если ящиков нет.

#### `GetAveragePosition()`

```ts
GetAveragePosition(): Index
```

Средняя точка центров ящиков.

**Возвращает:** `Index`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Без учёта объёма ящиков, целые числа.
- Пустая зона даёт (0,0,0).

### Тип ящика `IndexRange`

`IndexRange` и `Index` импортируются из `pixel_combats/basic`. `new IndexRange(x1, y1, z1, x2, y2, z2)` — ящик от `Start` (включительно) до `End` (не включительно). Ящик в одну клетку: `new IndexRange(x, y, z, x + 1, y + 1, z + 1)`. Подробно — в [базовых типах](basic-types.md).

## Примеры

```js
// найти зоны по тэгу и повторить поиск после загрузки карты
import { AreaService, Map } from 'pixel_combats/room';

let captureAreas = AreaService.GetByTag('capture');

// зоны из файла карты могли ещё не загрузиться — ищем повторно
Map.OnLoad.Add(function () {
	captureAreas = AreaService.GetByTag('capture');
	captureAreas.sort(function (a, b) { return a.Name < b.Name ? -1 : (a.Name > b.Name ? 1 : 0); });
});
```

```js
// создать зону из скрипта (выполнится только у хозяина комнаты)
import { AreaService } from 'pixel_combats/room';
import { IndexRange } from 'pixel_combats/basic';

const bombArea = AreaService.Get('bomb_site');
const r = new IndexRange(10, 5, 10, 16, 8, 16);
if (!bombArea.Ranges.Contains(r)) bombArea.Ranges.Add(r); // сначала добавляем новый ящик, старые удаляем потом через Remove
bombArea.Tags.Add('bomb');
```

```js
// замена area.Contains(index), который не работает
function areaHas(area, idx) {
	const ranges = area.Ranges.All;
	for (let i = 0; i < ranges.length; ++i) {
		const s = ranges[i].Start, e = ranges[i].End;
		if (idx.x >= s.x && idx.x < e.x &&
			idx.y >= s.y && idx.y < e.y &&
			idx.z >= s.z && idx.z < e.z) return true;
	}
	return false;
}
// areaHas(AreaService.Get('bomb_site'), player.PositionIndex)
```

## Подводные камни

- `area.Contains(index)` выбрасывает ошибку. `area.Ranges.Contains(range)` проверяет точное совпадение ящика. Ни то, ни другое не отвечает на вопрос «стоит ли игрок в зоне» — используйте `areaHas` выше.
- `Clear()` и потом `Add()` — две записи по сети: у игроков будет мгновение с пустой зоной. Сначала добавляйте новый ящик, потом удаляйте старый.
- Не используйте точку в имени зоны: зона `a.b` после синхронизации превратится в зону `a`. Пишите имена буквами, цифрами и `_`.
- Пустая зона (без ящиков и тэгов) удаляется из комнаты. Зона, у которой остались только тэги, продолжает храниться.
- Имена членов пишите точно как в заголовках, с большой буквы. Как ведут себя имена в другом регистре (`get`, `color`), не проверено — не рассчитывайте на них.
- У зоны нет свойства `Enable`. Включают и выключают [триггер](area-triggers.md) и [подсветку](area-view.md), а не саму зону.

## См. также

- [Как на самом деле работают зоны и триггеры](../concepts/areas-and-triggers.md)
- [AreaPlayerTriggerService](area-triggers.md)
- [AreaViewService](area-view.md)
- [MapEditor](map-editor.md) — залить зону блоками
- [Map](map.md) — событие загрузки карты
- [Базовые типы](basic-types.md) — `Index`, `IndexRange`, `Vector3`, `Color`
