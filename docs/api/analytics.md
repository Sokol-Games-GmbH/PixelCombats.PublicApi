# Analytics

Отправка аналитических событий режима в аналитику Pixel Combats.

| | |
|---|---|
| **Импорт** | `import { Analytics } from 'pixel_combats/room';` и `import { AnalyticsParameter } from 'pixel_combats/basic';` |
| **Что это** | служба комнаты; `AnalyticsParameter` — тип |
| **Запись** | везде: событие уходит от каждого игрока, у которого выполнился вызов |
| **C#-интерфейс** | [`IAnalyticsService.cs`](../../Api/RoomServer/Services/Analytics/IAnalyticsService.cs), [`AnalyticsParameter.cs`](../../Api/RoomServer/Services/Analytics/AnalyticsParameter.cs) |

## Коротко

- `Analytics.LogEvent(name, ...params)` отправляет событие с устройства того игрока, у которого выполнился вызов.
- Вызов **не ограничен хозяином комнаты**. Если код выполняется у всех игроков, событие уйдёт от каждого из них.
- Параметры создаются через `new AnalyticsParameter(имя, значение)`. Обычные JS-объекты не подходят.
- Данные попадают в аналитику Pixel Combats и доступны команде игры. Клиент добавляет к событию сведения о текущей игре.

## Содержание

- [Служба `Analytics`](#служба-analytics): [`LogEvent(eventName, ...parameters)`](#logeventeventname-parameters)
- [Параметр `AnalyticsParameter`](#параметр-analyticsparameter): [`new AnalyticsParameter(name, value)`](#new-analyticsparametername-value) · [`Name`](#name) · [`Value`](#value) · [`Type`](#type) · [`AnalyticsParameter.Types`](#analyticsparametertypes)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Analytics`

### Методы

#### `LogEvent(eventName, ...parameters)`

```ts
LogEvent(eventName: string, ...parameters: AnalyticsParameter[]): void
```

Отправляет событие `eventName` с параметрами.

| Параметр | Тип | Что это |
|---|---|---|
| `eventName` | `string` | имя события |
| `parameters` | `AnalyticsParameter[]` | параметры события через запятую |

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Событие уходит от каждого игрока, у которого выполнился вызов. Одно событие на матч — только из кода, который работает у хозяина (например, `OnTimer`).

## Параметр `AnalyticsParameter`

Импорт: `import { AnalyticsParameter } from 'pixel_combats/basic';`.

### Методы

#### `new AnalyticsParameter(name, value)`

```ts
new AnalyticsParameter(name: string, value: string | number)
```

Создаёт параметр события.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя параметра |
| `value` | `string \| number` | значение |

**Возвращает:** `AnalyticsParameter`.

**С версии:** ≤1.733 · **Где работает:** у всех

- В C# три варианта конструктора: строка, целое и дробное число. Какой выберется для числа из JS, не гарантируется: если важен тип, передавайте строку.

### Свойства

#### `Name`

```ts
readonly Name: string
```

Имя параметра.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Value`

```ts
Value: string | number
```

Значение параметра.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Type`

```ts
Type: AnalyticsParameter.Types  // STRING = 1, LONG = 2, DOUBLE = 3
```

Тип значения. Задаётся конструктором.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Не рассчитывайте на определённый вид этого перечисления в JS. Не меняйте `Value` и `Type` вручную — создавайте новый параметр.

### Перечисление

#### `AnalyticsParameter.Types`

```ts
enum Types { STRING = 1, LONG = 2, DOUBLE = 3 }  // AnalyticsParameter.Types
```

Тип значения параметра — значение поля [`Type`](#type). Его выбирает конструктор по типу `value`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// событие один раз за матч, только от хозяина комнаты
import { Analytics, Timers } from 'pixel_combats/room';
import { AnalyticsParameter } from 'pixel_combats/basic';

const mainTimer = Timers.GetContext().Get('Main');

// OnTimer выполняется только у хозяина, поэтому событие уйдёт один раз
mainTimer.OnTimer.Add(function () {
	Analytics.LogEvent('mode_round_end',
		new AnalyticsParameter('round', 3),
		new AnalyticsParameter('winner', 'Blue'));
});
```

## Подводные камни

- Вызов на верхнем уровне скрипта или в событии, которое приходит всем (например, `Game.OnGameOver`), отправит событие от каждого игрока в комнате.
- Ограничения Firebase: имя события и параметров — латиница, цифры и `_`, начинается с буквы, до 40 символов; не больше 25 параметров. События, нарушающие эти правила, могут не дойти.
- Целое число из JS может быть записано как дробное. Если важен тип, передавайте строку.
- Не отправляйте личные данные игроков (ники, переписку) в параметрах.

## См. также

- [Как работают таймеры](../concepts/timers.md) — где код выполняется только у хозяина
- [Модель выполнения](../concepts/execution-model.md) — скрипт идёт у каждого игрока
- [Базовые типы](basic-types.md)
