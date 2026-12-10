# Базовые типы

Типы данных, которые режим создаёт сам: координаты, области, цвета, заголовки таблицы, сообщения об очках.

| | |
|---|---|
| **Импорт** | `import { Vector3, Index, IndexRange, Color } from 'pixel_combats/basic';` |
| **Что это** | типы-значения и объект `basic` |
| **Запись** | везде (это значения на устройстве, а не данные комнаты) |
| **C#-интерфейс** | [`Vector3.cs`](../../Api/Basic/Structures/Math/Vector3.cs), [`Vector2.cs`](../../Api/Basic/Structures/Math/Vector2.cs), [`Index.cs`](../../Api/Basic/Structures/Math/Index.cs), [`IndexRange.cs`](../../Api/Basic/Structures/Math/IndexRange.cs), [`BlockArea.cs`](../../Api/Basic/Structures/Math/BlockArea.cs), [`Color.cs`](../../Api/Basic/Structures/Math/Color.cs), [`DisplayValueHeader.cs`](../../Api/RoomServer/Services/LeaderBoard/DisplayValueHeader.cs), [`ScoreInformMessage.cs`](../../Api/RoomServer/Services/Ui/ScoreInformMessage.cs), [`IBasicAPI.cs`](../../Api/RoomServer/Basic/IBasicAPI.cs), [`ILogService.cs`](../../Api/Basic/ILogService.cs), [`IMessageService.cs`](../../Api/Client/IMessageService.cs) |

## Коротко

- Типы из `pixel_combats/basic` создаются через `new`: `new Color(1, 0, 0, 0)`.
- Почти везде вместо `new` можно передать обычный объект с теми же полями: `{ r: 1, g: 0, b: 0, a: 0 }`. Исключения отмечены ниже.
- Это значения, а не ссылки на объекты игры. Изменение поля у копии ничего в игре не меняет — присвойте значение заново.
- Операторы `+`, `-`, `==` из C# в JS не работают. Сравнивайте и складывайте по полям.

## Содержание

- [Модуль `pixel_combats/basic`](#модуль-pixel_combatsbasic)
- [`Vector3`](#vector3): [`new Vector3(x, y, z)`](#new-vector3x-y-z) · [`x`, `y`, `z`](#x-y-z) · [`ToIndex()`](#toindex)
- [`Vector2`](#vector2): [`new Vector2(x, y)`](#new-vector2x-y) · [`x`, `y`](#x-y)
- [`Index`](#index): [`new Index(x, y, z)`](#new-indexx-y-z) · [`x`, `y`, `z`](#x-y-z-1) · [`ToVector()`](#tovector) · [`CompareTo(other)`](#comparetoother)
- [`IndexRange`](#indexrange): [`new IndexRange(startX, startY, startZ, endX, endY, endZ)`](#new-indexrangestartx-starty-startz-endx-endy-endz) · [`new IndexRange(start, end)`](#new-indexrangestart-end) · [`Start`](#start) · [`End`](#end) · [`Size`](#size) · [`BlocksCount`](#blockscount) · [`Center`](#center) · [`IsCorrect`](#iscorrect)
- [`BlockArea`](#blockarea): [`BlockId`](#blockid) · [`Range`](#range)
- [`Color`](#color): [`new Color(r, g, b, a)`](#new-colorr-g-b-a) · [`new Color(r, g, b)`](#new-colorr-g-b) · [`r`, `g`, `b`, `a`](#r-g-b-a) · [`ToInt32()`](#toint32) · [`Color.FromInt32(color)`](#colorfromint32color)
- [`DisplayValueHeader`](#displayvalueheader): [`new DisplayValueHeader(value, displayName, shortDisplayName)`](#new-displayvalueheadervalue-displayname-shortdisplayname) · [`Value`](#value) · [`DisplayName`](#displayname) · [`ShortDisplayName`](#shortdisplayname)
- [`ScoreInformMessage`](#scoreinformmessage): [`Type`](#type) · [`WeaponId`](#weaponid) · [`Scores`](#scores) · [`IsHeadshot`](#isheadshot)
- [Объект `basic` и журнал](#объект-basic-и-журнал): [`basic.Log`](#basiclog) · [`basic.Msg`](#basicmsg) · [`basic.Log.Debug(obj)`](#basiclogdebugobj) · [`basic.Log.Warn(obj)`](#basiclogwarnobj) · [`basic.Log.Err(obj)`](#basiclogerrobj) · [`basic.Msg.Show(content[, caption])`](#basicmsgshowcontent-caption) · [`basic.Msg.ShowError(content[, caption])`](#basicmsgshowerrorcontent-caption) · [`msg`](#msg)
- [Модуль `pixel_combats/types/new_game_vote`](#модуль-pixel_combatstypesnew_game_vote)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Модуль `pixel_combats/basic`

Что есть в модуле. Все члены — с версии ≤1.733.

| Член | Что это |
|---|---|
| `Vector3` | тип: точка или направление в мире |
| `Vector2` | тип: пара чисел |
| `Index` | тип: координата блока на карте |
| `IndexRange` | тип: прямоугольная область блоков |
| `BlockArea` | тип: область, заполненная одним блоком |
| `Color` | тип: цвет |
| `DisplayValueHeader` | тип: столбец таблицы лидеров, см. [LeaderBoard](leaderboard.md) |
| `ScoreInformMessage` | тип: уведомление об очках, см. [Ui](ui.md#служба-scoreinfo) |
| `AnalyticsParameter` | тип: параметр события аналитики, описан на странице [аналитики](analytics.md) |
| `basic` | объект: `basic.Log` — журнал, `basic.Msg` — сообщение на экране; [см. ниже](#объект-basic-и-журнал) |

Ещё объект `msg` из `pixel_combats/room` — то же, что `basic.Msg` ([см. ниже](#msg)).

## `Vector3`

Точка или направление в мире. Дробные числа.

### Конструктор

#### `new Vector3(x, y, z)`

```ts
new Vector3(x: number, y: number, z: number)
```

Создаёт вектор. Дробные числа.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y`, `z` | `number` | координаты |

**С версии:** ≤1.733 · **Где работает:** у всех

### Свойства

#### `x`, `y`, `z`

```ts
x: number
y: number
z: number
```

Координаты (поля для чтения и записи).

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `ToIndex()`

```ts
ToIndex(): Index
```

Блок, в котором лежит точка.

**Возвращает:** `Index`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> На отрицательных координатах ошибается: `-0.5` даёт `0` вместо `-1`, а ровно `-1` даёт `-2`. Для отрицательных координат считайте сами через `Math.floor` (функция `blockAt` в [примерах](#примеры)).

## `Vector2`

Пара чисел.

### Конструктор

#### `new Vector2(x, y)`

```ts
new Vector2(x: number, y: number)
```

Создаёт пару чисел.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y` | `number` | значения |

**С версии:** ≤1.733 · **Где работает:** у всех

### Свойства

#### `x`, `y`

```ts
x: number
y: number
```

Значения (поля для чтения и записи).

**С версии:** ≤1.733 · **Где работает:** у всех

## `Index`

Координата блока на карте. Целые числа.

### Конструктор

#### `new Index(x, y, z)`

```ts
new Index(x: number, y: number, z: number)
```

Координата блока. Целые числа.

| Параметр | Тип | Что это |
|---|---|---|
| `x`, `y`, `z` | `number` (целое) | координаты блока |

**С версии:** ≤1.733 · **Где работает:** у всех

### Свойства

#### `x`, `y`, `z`

```ts
x: number  // целое
y: number  // целое
z: number  // целое
```

Координаты (поля для чтения и записи).

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `ToVector()`

```ts
ToVector(): Vector3
```

Угол блока как точка в мире.

**Возвращает:** `Vector3`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `CompareTo(other)`

```ts
CompareTo(other: Index): number
```

Сравнивает по `x`, потом `y`, потом `z`.

| Параметр | Тип | Что это |
|---|---|---|
| `other` | `Index` | с чем сравнить |

**Возвращает:** `number` — результат сравнения.

**С версии:** ≤1.733 · **Где работает:** у всех

## `IndexRange`

Прямоугольная область блоков: от `Start` включительно до `End` не включительно. Область `(0,0,0)–(2,1,1)` содержит два блока.

### Конструктор

#### `new IndexRange(startX, startY, startZ, endX, endY, endZ)`

```ts
new IndexRange(startX: number, startY: number, startZ: number, endX: number, endY: number, endZ: number)
```

Область по шести числам.

| Параметр | Тип | Что это |
|---|---|---|
| `startX`, `startY`, `startZ` | `number` (целое) | начало, включительно |
| `endX`, `endY`, `endZ` | `number` (целое) | конец, не включительно |

**С версии:** ≤1.733 · **Где работает:** у всех

#### `new IndexRange(start, end)`

```ts
new IndexRange(start: Index, end: Index)
```

Область по двум `Index`.

| Параметр | Тип | Что это |
|---|---|---|
| `start` | `Index` | начало, включительно |
| `end` | `Index` | конец, не включительно |

**С версии:** ≤1.733 · **Где работает:** у всех

### Свойства

#### `Start`

```ts
Start: Index
```

Начало, включительно (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `End`

```ts
End: Index
```

Конец, не включительно (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Size`

```ts
readonly Size: Index
```

Размер по осям.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `BlocksCount`

```ts
readonly BlocksCount: number  // целое
```

Сколько блоков в области.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> На огромных областях переполняется.

#### `Center`

```ts
readonly Center: Index
```

Середина области. Округляется к нулю.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IsCorrect`

```ts
readonly IsCorrect: boolean
```

`true`, если `Start` меньше `End` по всем осям.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Проверяйте перед передачей в API.

## `BlockArea`

Область, заполненная одним блоком.

### Свойства

#### `BlockId`

```ts
BlockId: number  // целое
```

Id блока. `0` — пустота.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Range`

```ts
Range: IndexRange
```

Область.

**С версии:** ≤1.733 · **Где работает:** у всех

## `Color`

Цвет. Каждая составляющая — от 0 до 1.

### Конструктор

#### `new Color(r, g, b, a)`

```ts
new Color(r: number, g: number, b: number, a: number)
```

Цвет с прозрачностью. Каждое значение от 0 до 1.

| Параметр | Тип | Что это |
|---|---|---|
| `r`, `g`, `b` | `number` | красный, зелёный, синий, 0–1 |
| `a` | `number` | прозрачность, 0–1 |

**С версии:** ≤1.733 · **Где работает:** у всех

#### `new Color(r, g, b)`

```ts
new Color(r: number, g: number, b: number)
```

Цвет без прозрачности.

| Параметр | Тип | Что это |
|---|---|---|
| `r`, `g`, `b` | `number` | красный, зелёный, синий, 0–1 |

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> `a` становится `0`, а не `1`. Где прозрачность учитывается, цвет станет невидимым — передавайте `a` явно.

### Свойства

#### `r`, `g`, `b`, `a`

```ts
r: number
g: number
b: number
a: number
```

Составляющие, 0–1 (поля для чтения и записи).

**С версии:** ≤1.733 · **Где работает:** у всех

- `a` учитывается не везде.

### Методы

#### `ToInt32()`

```ts
ToInt32(): number  // целое
```

Цвет одним числом.

**Возвращает:** `number` (целое).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Color.FromInt32(color)`

```ts
Color.FromInt32(color: number): Color  // статический метод типа Color
```

Обратное к [`ToInt32()`](#toint32): собирает цвет из одного целого числа. Старший байт — `r`, затем `g`, `b`, младший — `a`; каждый байт делится на 255.

| Параметр | Тип | Что это |
|---|---|---|
| `color` | `number` (целое) | цвет одним числом, например результат `ToInt32()` |

**Возвращает:** новый `Color` с составляющими 0–1.

**С версии:** ≤1.733 · **Где работает:** у всех

- Вызывается у самого типа, а не у значения: `Color.FromInt32(n)`, где `Color` импортирован из `pixel_combats/basic`.

## `DisplayValueHeader`

Столбец таблицы лидеров. Как пользоваться — в [LeaderBoard](leaderboard.md).

### Конструктор

#### `new DisplayValueHeader(value, displayName, shortDisplayName)`

```ts
new DisplayValueHeader(value: string, displayName: string, shortDisplayName: string)
new DisplayValueHeader()
```

Заголовок столбца. Есть и конструктор без аргументов.

| Параметр | Тип | Что это |
|---|---|---|
| `value` | `string` | имя свойства игрока |
| `displayName` | `string` | заголовок |
| `shortDisplayName` | `string` | короткий заголовок |

**С версии:** ≤1.733 · **Где работает:** у всех

### Свойства

#### `Value`

```ts
Value: string
```

Имя свойства игрока, которое показывает столбец (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `DisplayName`

```ts
DisplayName: string
```

Заголовок. Текст или ключ локализации (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ShortDisplayName`

```ts
ShortDisplayName: string
```

Короткий заголовок (поле). Таблица берёт его, если он не пустой.

**С версии:** ≤1.733 · **Где работает:** у всех

## `ScoreInformMessage`

Уведомление об очках. Как показать — в [Ui](ui.md#служба-scoreinfo).

### Свойства

#### `Type`

```ts
Type: number  // 1 помощь, 2 убийство, 3 постройка, 4 нейтральный блок, 5 блок врага
```

Вид уведомления (поле).

| Значение | Что это |
|---|---|
| `1` | помощь |
| `2` | убийство |
| `3` | постройка |
| `4` | нейтральный блок |
| `5` | блок врага |

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Названий в JS нет — только числа.

#### `WeaponId`

```ts
WeaponId: number  // целое
```

Оружие убийства или помощи (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Scores`

```ts
Scores: number  // целое
```

Очки (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IsHeadshot`

```ts
IsHeadshot: boolean
```

Убийство в голову (поле).

**С версии:** ≤1.733 · **Где работает:** у всех

## Объект `basic` и журнал

`basic.Log` — журнал, `basic.Msg` — сообщение на экране. Работает на устройстве, где выполняется код.

Тот же журнал доступен из отдельного модуля: `import { log } from 'pixel_combats/debug';`, затем `log.Debug(...)`.

> [!NOTE]
> Журнал и `basic` мы не проверяли запуском в комнате. Официальные режимы ими почти не пользуются: вызовы журнала в них закомментированы.

### Свойства

#### `basic.Log`

```ts
readonly Log: ILogService
```

Журнал устройства: методы [`Debug`](#basiclogdebugobj), [`Warn`](#basiclogwarnobj), [`Err`](#basiclogerrobj).

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

#### `basic.Msg`

```ts
readonly Msg: IMessageService
```

Окна с сообщением на экране: методы [`Show`](#basicmsgshowcontent-caption) и [`ShowError`](#basicmsgshowerrorcontent-caption). То же, что объект [`msg`](#msg).

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

### Методы

#### `basic.Log.Debug(obj)`

```ts
basic.Log.Debug(obj: any): void
```

Пишет строку в журнал устройства. Игрок её не видит.

| Параметр | Тип | Что это |
|---|---|---|
| `obj` | любой | что записать |

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

#### `basic.Log.Warn(obj)`

```ts
basic.Log.Warn(obj: any): void
```

Предупреждение в журнал.

| Параметр | Тип | Что это |
|---|---|---|
| `obj` | любой | что записать |

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

#### `basic.Log.Err(obj)`

```ts
basic.Log.Err(obj: any): void
```

Ошибка в журнал.

| Параметр | Тип | Что это |
|---|---|---|
| `obj` | любой | что записать |

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

#### `basic.Msg.Show(content[, caption])`

```ts
basic.Msg.Show(content: any, caption?: any): void
```

Окно с сообщением на экране этого устройства.

| Параметр | Тип | Что это |
|---|---|---|
| `content` | любой | текст сообщения |
| `caption` | любой, необязательный | заголовок окна |

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

> [!WARNING]
> Скрипт выполняется у всех, поэтому без проверки окно увидит каждый игрок.

#### `basic.Msg.ShowError(content[, caption])`

```ts
basic.Msg.ShowError(content: any, caption?: any): void
```

Окно с ошибкой.

| Параметр | Тип | Что это |
|---|---|---|
| `content` | любой | текст ошибки |
| `caption` | любой, необязательный | заголовок окна |

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

> [!WARNING]
> То же, что у `Show`: скрипт выполняется у всех, поэтому без проверки окно увидит каждый игрок.

#### `msg`

```ts
import { msg } from 'pixel_combats/room';
msg.Show(content: any, caption?: any): void
msg.ShowError(content: any, caption?: any): void
```

Объект из `pixel_combats/room` — то же, что `basic.Msg`: `msg.Show(content[, caption])`, `msg.ShowError(content[, caption])`.

**С версии:** ≤1.733 · **Где работает:** на устройстве, где выполняется код

## Модуль `pixel_combats/types/new_game_vote`

Типы вариантов голосования за следующую игру: `Variant`, `SameVariant`, `OnlyUniqueVariants`, `FromSameMapList`, `FromOfficialMapLists`. Они описаны на странице [NewGameVote](new-game-vote.md).

## Примеры

```js
// создание значений, блок под точкой и сравнение по полям
import { Vector3, Index, IndexRange, Color } from 'pixel_combats/basic';

const red = new Color(1, 0, 0, 0);
const spawnZone = new IndexRange(0, 0, 0, 10, 3, 10);
if (!spawnZone.IsCorrect) throw new Error('пустая зона');

// блок под точкой, верно и для отрицательных координат
function blockAt(v) {
	return new Index(Math.floor(v.x), Math.floor(v.y), Math.floor(v.z));
}

// сравнение по полям
function sameIndex(a, b) {
	return a.x === b.x && a.y === b.y && a.z === b.z;
}
```

```js
// запись в журнал устройства через модуль pixel_combats/debug
import { log } from 'pixel_combats/debug';

log.Debug('режим запущен');
```

## Подводные камни

- Не полагайтесь на `a == b` для двух `Index` или `Vector3`: это сравнение объектов JS, а не координат. Пишите свою функцию сравнения.
- `new Color(r, g, b)` даёт `a = 0`. Если где-то прозрачность учитывается, цвет станет невидимым. Передавайте `a` явно.
- `TeamPropertyBinding` (значение для `Ui.TeamProp1/2`) нельзя создать через `new`. Передавайте объект `{ Team, Prop }`.
- Журнал виден только в логе устройства. Отдельного окна ошибок для автора режима нет. См. [Как выполняется режим](../concepts/execution-model.md#ошибки).

## См. также

- [LeaderBoard](leaderboard.md)
- [Ui](ui.md)
- [Описание пакета режима](../mode-package.md#модули-pixel_combats)
- [События](../concepts/events.md) — `ApiEvent` и функции-обработчики
- [Свойства и контексты](../concepts/properties-and-contexts.md) — свойство-значение (`Value`, `Reset`)
