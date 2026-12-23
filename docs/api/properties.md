# Properties

Синхронизируемые свойства комнаты, команды и игрока: счёт, стадия режима, свои данные. Значение, которое записал хозяин комнаты, видят все игроки. Здесь же описан тип `IApiProp` — свойство с наследованием, из которого сделаны настройки других служб.

| | |
|---|---|
| **Импорт** | `import { Properties } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; контексты комнаты, команды и игрока |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IPropertiesService.cs`](../../Api/RoomServer/Services/Properties/IPropertiesService.cs) (там же контексты и `IProperty`), [`IContextedService.cs`](../../Api/RoomServer/Interfaces/IContextedService.cs), [`IApiProp.cs`](../../Api/RoomServer/Basic/IApiProp.cs), [`IReadOnlyApiProp.cs`](../../Api/RoomServer/Basic/IReadOnlyApiProp.cs) |

## Коротко

- Три контекста: комната `Properties.GetContext()`, команда `team.Properties`, игрок `player.Properties`. Значения здесь **не наследуются**: свойство команды и свойство комнаты с тем же именем — разные свойства.
- `ctx.Get('Имя')` возвращает свойство, а если его ещё нет — создаёт. Читайте и пишите `.Value`.
- Храните числа, строки, логические значения и [массивы](#массивы-в-свойстве) из них. Объект JS превратите в строку через `JSON.stringify` и обратно через `JSON.parse`.
- У игрока есть готовые свойства: `Kills`, `Deaths`, `Spawns`, `Scores`, `Immortality` и только для чтения `Id`, `Lvl`, `TesterLvl`, `ClientVersion` (последнее — готовится).
- Настройки [contextedProperties](contexted-properties.md), [Damage](damage.md), [Inventory](inventory.md), [Spawns](spawns.md) и [Build](build.md) — другой тип, [`IApiProp`](#свойство-с-наследованием-iapiprop): он наследует значение «игрок → команда → комната».

## Содержание

- [Служба `Properties`](#служба-properties): [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer) · [`OnRoomProperty`](#onroomproperty) · [`OnTeamProperty`](#onteamproperty) · [`OnPlayerProperty`](#onplayerproperty)
- [Контекст свойств `IPropertiesContext`](#контекст-свойств-ipropertiescontext): [`Team`](#team) · [`Player`](#player) · [`Get(name)`](#getname) · [`GetReadOnly(name)`](#getreadonlyname) · [`TryGetProperty(name, property)`](#trygetpropertyname-property) · [`GetAllProperties()`](#getallproperties) · [`GetProperties()`](#getproperties) · [`OnProperty`](#onproperty)
- [Контекст комнаты `IRoomPropertiesContext`](#контекст-комнаты-iroompropertiescontext): [`GameModeName`](#gamemodename) · [`IsOpen`](#isopen--не-работает)
- [Контекст игрока `IPlayerPropertiesContext`](#контекст-игрока-iplayerpropertiescontext): [`Id`](#id) · [`Lvl`](#lvl) · [`TesterLvl`](#testerlvl) · [`ClientVersion`](#clientversion) · [`Immortality`](#immortality) · [`Kills`](#kills) · [`Deaths`](#deaths) · [`Spawns`](#spawns) · [`Scores`](#scores)
- [Свойство `IProperty`](#свойство-iproperty): [`Value`](#value) · [`Name`](#name) · [`Context`](#context) · [`ValueType`](#valuetype) · [`OnValue`](#onvalue)
- [Свойство с наследованием `IApiProp`](#свойство-с-наследованием-iapiprop): [`Value`](#value-1) · [`IsChanged`](#ischanged) · [`ValueType`](#valuetype-1) · [`Reset()`](#reset) · [`AddListener(action)`](#addlisteneraction) · [`RemoveListener(action)`](#removelisteneraction)
- [Только для чтения `IReadOnlyApiProp`](#только-для-чтения-ireadonlyapiprop): [`OnValue`](#onvalue-1)
- [Массивы в свойстве](#массивы-в-свойстве) · [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Properties`

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomPropertiesContext
```

Свойства комнаты.

**Возвращает:** [`IRoomPropertiesContext`](#контекст-комнаты-iroompropertiescontext) — контекст комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeamApi): ITeamPropertiesContext
```

Свойства команды. То же, что `team.Properties`.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** `ITeamPropertiesContext` — [контекст](#контекст-свойств-ipropertiescontext) команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerPropertiesContext
```

Свойства игрока. То же, что `player.Properties`.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** [`IPlayerPropertiesContext`](#контекст-игрока-iplayerpropertiescontext) — контекст игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnRoomProperty`

```ts
OnRoomProperty.Add((context: IPropertiesContext, property: IReadOnlyProperty) => void)
```

Изменилось любое свойство комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnTeamProperty`

```ts
OnTeamProperty.Add((context: ITeamPropertiesContext, property: IReadOnlyProperty) => void)
```

Изменилось свойство любой команды.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Может срабатывать не на каждое изменение. Надёжнее подписаться на [`OnValue`](#onvalue) нужного свойства.

#### `OnPlayerProperty`

```ts
OnPlayerProperty.Add((context: IPlayerPropertiesContext, property: IReadOnlyProperty) => void)
```

Изменилось свойство любого игрока.

**С версии:** ≤1.733 · **Где работает:** только у хозяина (надёжно)

> [!WARNING]
> Надёжно срабатывает у хозяина комнаты. На остальных устройствах может не приходить.

## Контекст свойств `IPropertiesContext`

Общие члены контекстов комнаты, команды и игрока. Доступ: `Properties.GetContext()`, `team.Properties`, `player.Properties`.

### Свойства

#### `Team`

```ts
readonly Team: ITeamApi
```

Команда, которой принадлежит контекст.

**С версии:** ≤1.733 · **Где работает:** у всех

- Есть только у контекста команды.

#### `Player`

```ts
readonly Player: IPlayerApi
```

Игрок, которому принадлежит контекст.

**С версии:** ≤1.733 · **Где работает:** у всех

- Есть только у контекста игрока.

### Методы

#### `Get(name)`

```ts
Get(name: string): IProperty | null
```

Свойство по имени. Если его нет, создаёт.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя свойства |

**Возвращает:** [`IProperty`](#свойство-iproperty) или `null`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Для пустого имени и для имён свойств только для чтения (`Id`, `Lvl`, `TesterLvl` у игрока) вернёт `null`.

> [!WARNING]
> Опечатка в имени не даёт ошибки: `Get` тихо создаёт новое пустое свойство. Храните имена в константах.

#### `GetReadOnly(name)`

```ts
GetReadOnly(name: string): IReadOnlyProperty
```

Свойство для чтения.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя свойства |

**Возвращает:** `IReadOnlyProperty` — свойство без записи `Value`.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Если свойства нет, создаёт обычное, записываемое.

#### `TryGetProperty(name, property)`

```ts
TryGetProperty(name: string, out property: IProperty): boolean  // out-параметр C#
```

Есть ли свойство с таким именем.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя свойства |
| `property` | `IProperty` | `out`: найденное свойство или `null` |

**Возвращает:** `boolean` — `true`, если свойство есть.

**С версии:** ≤1.733 · **Где работает:** у всех

- Из JS неудобен из-за `out`-параметра.
- Свойства только для чтения не находит.

#### `GetAllProperties()`

```ts
GetAllProperties(): IReadOnlyProperty[]
```

Все свойства контекста, включая свойства только для чтения.

**Возвращает:** `IReadOnlyProperty[]`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Только те свойства, которые уже созданы или пришли по сети.

#### `GetProperties()`

```ts
GetProperties(): IProperty[]
```

Все записываемые свойства контекста.

**Возвращает:** `IProperty[]`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Только те свойства, которые уже созданы или пришли по сети.

### События

#### `OnProperty`

```ts
OnProperty.Add((context: IRoomPropertiesContext | ITeamPropertiesContext | IPlayerPropertiesContext, property: IReadOnlyProperty) => void)
```

Изменилось любое свойство этого контекста. Первый аргумент — сам контекст.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> У команды может срабатывать не на каждое изменение. У игрока надёжно срабатывает только у хозяина комнаты.

## Контекст комнаты `IRoomPropertiesContext`

Доступ: `Properties.GetContext()`. Кроме общих членов [контекста](#контекст-свойств-ipropertiescontext) есть два готовых свойства.

### Свойства

#### `GameModeName`

```ts
readonly GameModeName: IProperty<string>  // пишите .Value
```

Название режима как метка.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Сам клиент это свойство не показывает.

#### `IsOpen` — не работает

```ts
readonly IsOpen: IProperty<boolean>  // пишите .Value
```

Задумано как «комната открыта».

**С версии:** ≤1.733 · **Где работает:** нигде (обычное свойство без эффекта)

> [!CAUTION]
> **Не работает** как задумано: комнату не открывает и не закрывает. Это обычное свойство с таким именем.

## Контекст игрока `IPlayerPropertiesContext`

Доступ: `player.Properties` или `Properties.GetContext(player)`. Кроме общих членов [контекста](#контекст-свойств-ipropertiescontext) есть готовые свойства.

### Свойства

#### `Id`

```ts
readonly Id: IReadOnlyProperty<string>
```

ID игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Lvl`

```ts
readonly Lvl: IReadOnlyProperty<number>
```

Уровень игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `TesterLvl`

```ts
readonly TesterLvl: IReadOnlyProperty<number>
```

Уровень тестировщика.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ClientVersion`

```ts
readonly ClientVersion: IReadOnlyProperty<number>
```

Версия клиента этого игрока числом после точки: 1.741 → `741`. `0`, если версия неизвестна или пришла не числом.

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех

- Значение сообщает сам клиент игрока при входе в комнату (так делают все клиенты с 2022 года). Режим его не меняет: свойство только для чтения.
- Нужно, чтобы понять, есть ли у **этого** игрока новая функция API: скрипт режима выполняется у каждого игрока на его версии клиента.
- Число сравнивается так же, как `StartClientVersion` в `gamemode.json`.

> [!WARNING]
> В клиентах до выхода этого свойства его нет: `player.Properties.ClientVersion` даёт `undefined`. Проверяйте `player.Properties.ClientVersion !== undefined` перед чтением `.Value`.

> [!CAUTION]
> Версию пишет сам клиент игрока. Не используйте её для защиты и наказаний: изменённый клиент может прислать любое число.

#### `Immortality`

```ts
readonly Immortality: IProperty<boolean>  // пишите .Value
```

`true` — игрок неуязвим.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!TIP]
> Часто включают на несколько секунд после спавна — см. [примеры](#примеры).

#### `Kills`

```ts
readonly Kills: IProperty<number>  // пишите .Value
```

Убийства.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Режим ведёт счёт сам: игра не прибавляет.

#### `Deaths`

```ts
readonly Deaths: IProperty<number>  // пишите .Value
```

Смерти.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Режим ведёт счёт сам.

#### `Spawns`

```ts
readonly Spawns: IProperty<number>  // пишите .Value
```

Спавны.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Режим ведёт счёт сам.

#### `Scores`

```ts
readonly Scores: IProperty<number>  // пишите .Value
```

Очки.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Режим ведёт счёт сам.

## Свойство `IProperty`

То, что возвращает `ctx.Get(name)`. У свойства только для чтения (`IReadOnlyProperty`) те же члены, но `Value` записать нельзя.

### Свойства

#### `Value`

```ts
Value: any  // number, string, boolean или массив из них
```

Значение свойства.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Новое значение приходит другим игрокам не мгновенно. Реагируйте через [`OnValue`](#onvalue).

#### `Name`

```ts
readonly Name: string
```

Имя свойства.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Context`

```ts
readonly Context: IPropertiesContext
```

Контекст, в котором лежит свойство.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ValueType`

```ts
readonly ValueType: Type | null  // тип C#
```

Тип значения или `null`, если свойство хранит значение любого типа.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnValue`

```ts
OnValue.Add((property: IProperty) => void)
```

Значение изменилось.

**С версии:** ≤1.733 · **Где работает:** у всех

- Срабатывает только при настоящей смене значения. Исключение — [массивы](#массивы-в-свойстве) в клиентах до 1.806: у хозяина приходит дважды.

## Свойство с наследованием `IApiProp`

Так устроены свойства [contextedProperties](contexted-properties.md), правила [Damage](damage.md), флаги [Inventory](inventory.md), `RespawnTime` в [Spawns](spawns.md) и настройки [Build](build.md). Игрок берёт значение со своего уровня, если не задано — с команды, потом с комнаты, потом значение по умолчанию.

### Свойства

#### `Value`

```ts
Value: T  // тип значения конкретного свойства
```

Итоговое значение с учётом верхних уровней. Запись задаёт значение этого уровня.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Значения перечислений передавайте числами: `SkinType.Value = 1`.

#### `IsChanged`

```ts
readonly IsChanged: boolean
```

Задано ли значение именно на этом уровне.

**С версии:** ≤1.733 · **Где работает:** у всех

- Смотрит только свой уровень, не верхние.

#### `ValueType`

```ts
readonly ValueType: Type  // тип C#
```

Тип значения.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `Reset()`

```ts
Reset(): void
```

Убирает значение этого уровня: дальше берётся значение сверху, `IsChanged` становится `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `AddListener(action)`

```ts
AddListener(action: Listener): void
type Listener = (a: any, b: any) => void  // в C#: Action<object, object>
```

Подписка на смену значения.

| Параметр | Тип | Что это |
|---|---|---|
| `action` | функция | обработчик смены значения |

**С версии:** ≤1.733 · **Где работает:** у всех

- Что именно приходит в аргументах, не проверено. Надёжнее заново прочитать `.Value` внутри обработчика.

> [!WARNING]
> У хозяина на одну запись может прийти два вызова. Не пишите в то же свойство из обработчика — получится цикл.

#### `RemoveListener(action)`

```ts
RemoveListener(action: Listener): void
type Listener = (a: any, b: any) => void  // в C#: Action<object, object>
```

Снимает подписку, добавленную через [`AddListener(action)`](#addlisteneraction).

| Параметр | Тип | Что это |
|---|---|---|
| `action` | функция | та же функция, что передавали в `AddListener` |

**С версии:** ≤1.733 · **Где работает:** у всех

## Только для чтения `IReadOnlyApiProp`

Базовая часть `IApiProp`: `Value` только для чтения и событие смены значения. Каждый `IApiProp` её включает.

### События

#### `OnValue`

```ts
OnValue  // событие C# (value, context), не ApiEvent
```

Сменилось итоговое значение или `IsChanged`.

**С версии:** ≤1.733 · **Где работает:** не проверено из JS

> [!WARNING]
> Это событие C#, а не `ApiEvent`: работа из JS не проверена. Используйте [`AddListener(action)`](#addlisteneraction).

## Массивы в свойстве

В `Value` можно записать массив чисел, строк или логических значений. Элемент читается по индексу, без `JSON.parse`.

```js
// список в свойстве: запись, чтение, изменение
import { Properties } from 'pixel_combats/room';

const prop = Properties.GetContext().Get('Points');
prop.Value = [10, 20, 30];
const second = prop.Value[1]; // 20

// нужно несколько элементов или правка: прочитайте Value один раз
const points = prop.Value;
points[1] = 25;
prop.Value = points; // записывается весь массив
```

> [!WARNING]
> Каждое чтение `prop.Value` создаёт копию всего массива. Поэтому `prop.Value[1] = 25` и `prop.Value.push(40)` ничего не меняют, а `prop.Value[i]` в цикле работает медленно.

- Пока значение не записано, `Value` равно `null`. Проверяйте это перед чтением по индексу.
- Каждое присваивание уходит в сеть, даже с тем же содержимым. Сравнение `prop.Value !== points` не поможет: копии всегда разные.
- В клиентах до 1.806 `OnValue` у хозяина срабатывает дважды на одну запись массива. С 1.806 — один раз.

### Сложные данные без JSON

Разложите записи с одинаковыми полями в один массив: у каждого поля — своё постоянное место.

```js
// несколько точек в одном массиве: поля X, Y, Z, HP подряд
import { Properties } from 'pixel_combats/room';

const X = 0, Y = 1, Z = 2, HP = 3, SIZE = 4;
const prop = Properties.GetContext().Get('Towers');
prop.Value = [
    10, 5, 20, 100, // точка 0
    40, 5, 60, 80   // точка 1
];
const hp = prop.Value[1 * SIZE + HP]; // 80
```

Как хранить длинный список чисел:

| Способ | Чтение | 100 чисел от 0 до 99 в сети |
|---|---|---|
| массив | `prop.Value[i]` | около 900 байт |
| строка `list.join(',')` | `prop.Value.split(',')` | около 290 байт |
| `new Uint8Array(list)` | `prop.Value[i]` | около 100 байт |

- После `split(',')` элементы — строки. Число получите через `Number(...)`.
- `Uint8Array` хранит только целые 0–255: число 300 молча превратится в 44.
- `prop.Value` возвращает обычный массив и для `Uint8Array`. После правки запишите `new Uint8Array(data)`, иначе данные уйдут в сеть как обычный массив.
- Если поля у записей разные или есть вложенные объекты, проще `JSON.stringify`.

## Примеры

```js
// состояние режима в свойстве комнаты
import { Properties } from 'pixel_combats/room';

const state = Properties.GetContext().Get('State');
state.Value = 'Waiting';
state.OnValue.Add(function (p) {
    // реагируем на смену стадии
});
```

```js
// счёт: используйте готовые свойства игрока
import { Damage } from 'pixel_combats/room';

Damage.OnKill.Add(function (killer, victim) {
    if (killer && victim && killer !== victim) killer.Properties.Kills.Value += 1;
});
Damage.OnDeath.Add(function (victim) {
    victim.Properties.Deaths.Value += 1;
});
```

```js
// 3 секунды неуязвимости после спавна
import { Spawns, Timers } from 'pixel_combats/room';

Spawns.GetContext().OnSpawn.Add(function (player) {
    player.Properties.Immortality.Value = true;
    const t = player.Timers.Get('immortality');
    t.Restart(3);
});
Timers.OnPlayerTimer.Add(function (timer) {
    if (timer.Id === 'immortality') timer.Player.Properties.Immortality.Value = false;
});
```

```js
// объект — только строкой
import { Properties } from 'pixel_combats/room';

const cfg = Properties.GetContext().Get('Config');
cfg.Value = JSON.stringify({ round: 1, limit: 30 });
const parsed = JSON.parse(cfg.Value);
```

## Подводные камни

- Значения команды и игрока не берутся из комнаты. Это обычные отдельные свойства. Наследование «игрок → команда → комната» есть только у [`IApiProp`](#свойство-с-наследованием-iapiprop): в [contextedProperties](contexted-properties.md), [Damage](damage.md), [Inventory](inventory.md) и [Spawns](spawns.md).
- Записывать может только хозяин комнаты. На других устройствах запись молча ничего не делает.
- Новое значение приходит другим игрокам не мгновенно. Реагируйте через `OnValue`.
- Счёт пишите через готовые свойства (`Kills`, `Scores`...). Запись числа через `Get('Kills')` может не сработать из-за типа значения (поведение не проверено).
- Объект JS в `Value` не сохранится — храните его строкой через `JSON.stringify`. Список чисел или строк можно записать [массивом](#массивы-в-свойстве).
- Свойства игрока живут, пока игрок в комнате. После выхода они пропадают.
- `ClientVersion` есть не во всех клиентах: проверяйте `player.Properties.ClientVersion !== undefined`.
- Некоторые имена свойств клиент читает сам и меняет по ним интерфейс. Список — в [свойствах, которые читает клиент](../client-properties.md). Не используйте эти имена для своих данных.

## См. также

- [Свойства и контексты](../concepts/properties-and-contexts.md) — как устроены контексты и наследование
- [contextedProperties](contexted-properties.md) — готовые свойства бойца с наследованием
- [Players](players.md), [Teams](teams.md), [Damage](damage.md)
- [Свойства, которые читает клиент](../client-properties.md)
- [Таблица версий](../version-table.md)
