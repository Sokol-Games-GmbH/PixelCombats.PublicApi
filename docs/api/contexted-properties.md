# contextedProperties

Готовые свойства бойца с наследованием «игрок → команда → комната»: максимум здоровья, скин, стартовый набор оружия, скорость стройки, блоки на старте, кого видно сквозь стены. Имя объекта пишется с маленькой буквы.

| | |
|---|---|
| **Импорт** | `import { contextedProperties } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; контексты комнаты, команды и игрока |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IContextedPropertiesService.cs`](../../Api/RoomServer/Services/DefaultPropertiesContexted/IContextedPropertiesService.cs) (там же перечисления), [`IContextedService.cs`](../../Api/RoomServer/Interfaces/IContextedService.cs), внутренняя [`IPropertiesContextedService.cs`](../../Api/RoomServer/Services/PropertiesContexted/IPropertiesContextedService.cs) |

## Коротко

- Три контекста: комната `contextedProperties.GetContext()`, команда `team.ContextedProperties`, игрок `player.ContextedProperties`. Игрок берёт значение со своего уровня, если не задано — с команды, потом с комнаты, потом значение по умолчанию.
- Все свойства — [`IApiProp`](properties.md#свойство-с-наследованием-iapiprop): читайте и пишите `.Value`, сбрасывайте `Reset()`.
- Значения перечислений передавайте числами: `SkinType.Value = 1`.
- Диапазоны значений игра не проверяет. Значение вне списка у `InventoryType` и `BuildSpeed` вызывает ошибки у игроков. Пишите только значения из таблиц ниже.
- Свойства `SeeThroughWalls*` есть только в клиенте 1.800 и новее. Перед записью проверяйте, что свойство есть.

## Содержание

- [Служба `contextedProperties`](#служба-contextedproperties): [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer)
- [Контекст `IContextedPropertiesContext`](#контекст-icontextedpropertiescontext): [`MaxHp`](#maxhp) · [`SkinType`](#skintype) · [`InventoryType`](#inventorytype) · [`BuildSpeed`](#buildspeed) · [`StartBlocksCount`](#startblockscount) · [`SeeThroughWalls`](#seethroughwalls) · [`SeeThroughWallsDistance`](#seethroughwallsdistance) · [`SeeThroughWallsOutline`](#seethroughwallsoutline) · [`SeeThroughWallsArrows`](#seethroughwallsarrows)
- [Перечисления](#перечисления): [`SkinTypes`](#skintypes) · [`InventoryTypes`](#inventorytypes) · [`BuildSpeedTypes`](#buildspeedtypes) · [`SeeThroughWallsTypes`](#seethroughwallstypes)
- [Внутренняя служба `IPropertiesContextedService`](#внутренняя-служба-ipropertiescontextedservice): [`GetProperty(name)`](#getpropertyname)
- [Внутреннее свойство `IContextedProperty`](#внутреннее-свойство-icontextedproperty): [`Name`](#name) · [`Value`](#value) · [`HasValue`](#hasvalue) · [`Reset()`](#reset) · [`ResetUp()`](#resetup) · [`OnValue`](#onvalue)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `contextedProperties`

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomContextedPropertiesContext
```

Свойства на уровне комнаты.

**Возвращает:** [контекст](#контекст-icontextedpropertiescontext) комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeamApi): ITeamContextedPropertiesContext
```

Свойства на уровне команды. То же, что `team.ContextedProperties`.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** [контекст](#контекст-icontextedpropertiescontext) команды; у него есть ещё `Team`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerContextedPropertiesContext
```

Свойства на уровне игрока. То же, что `player.ContextedProperties`.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** [контекст](#контекст-icontextedpropertiescontext) игрока; у него есть ещё `Player`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Контекст `IContextedPropertiesContext`

Одинаковые члены у комнаты, команды и игрока. Каждое свойство — [`IApiProp`](properties.md#свойство-с-наследованием-iapiprop): `.Value`, `.IsChanged`, `.Reset()`, `.AddListener(action)`.

### Свойства

#### `MaxHp`

```ts
readonly MaxHp: IApiProp<number>  // пишите .Value
```

Максимум здоровья. По умолчанию 100.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Пределов нет. Пишите положительное разумное число.

> [!NOTE]
> Как смена влияет на здоровье живого игрока, не проверено. Надёжнее задать значение до спавна.

#### `SkinType`

```ts
readonly SkinType: IApiProp<SkinTypes>  // число, пишите .Value
```

Внешний вид бойца.

| Значение | Имя в C# | Что это |
|---|---|---|
| `0` | `Default` | обычный |
| `1` | `Zombie` | зомби |
| `2` | `Prizoner` | заключённый |

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- В коде значение `2` называется `Prizoner` (с опечаткой).

#### `InventoryType`

```ts
readonly InventoryType: IApiProp<InventoryTypes>  // число, пишите .Value
```

Стартовый набор оружия.

| Значение | Имя в C# | Что это |
|---|---|---|
| `0` | `Default` | обычный |
| `1` | `Zombie` | зомби |

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Смена пересобирает инвентарь, как смена флагов [Inventory](inventory.md): патроны возвращаются к стартовым.

> [!WARNING]
> Другие числа вызывают ошибку у игроков.

#### `BuildSpeed`

```ts
readonly BuildSpeed: IApiProp<BuildSpeedTypes>  // число, пишите .Value
```

Скорость стройки блоками. Это скорость стройки, а не бега.

| Значение | Имя в C# | Что это |
|---|---|---|
| `1` | `Default` | обычная |
| `2` | `X2` | ×2 |
| `3` | `X3` | ×3 |

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

> [!WARNING]
> `0` и числа больше 3 вызывают ошибку при стройке.

#### `StartBlocksCount`

```ts
readonly StartBlocksCount: IApiProp<number>  // пишите .Value
```

Сколько блоков даётся после спавна и пополнения. По умолчанию 60.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

- Меньше 0 считается как 0.
- При `BuildInfinity` не учитывается.

#### `SeeThroughWalls`

```ts
readonly SeeThroughWalls: IApiProp<SeeThroughWallsTypes>  // число, пишите .Value
```

Кого игрок видит сквозь стены. Это свойство **смотрящего**: задайте его тем, кто должен видеть.

| Значение | Имя в C# | Что это |
|---|---|---|
| `0` | `Allies` | союзников (по умолчанию) |
| `1` | `AlliesAndEnemies` | союзников и всех остальных |
| `2` | `Nobody` | никого |

**С версии:** 1.800 · **Где работает:** у всех (запись — только у хозяина)

- Союзников видно, только если в комнате не меньше двух команд. Остальные подсвечиваются красным.

> [!WARNING]
> На клиентах до 1.800 свойства нет. Проверяйте `if (ctx.SeeThroughWalls)` перед записью.

#### `SeeThroughWallsDistance`

```ts
readonly SeeThroughWallsDistance: IApiProp<number>  // метры, пишите .Value
```

До какого расстояния (м) бойцы сквозь стены обведены контуром; дальше — только стрелка. По умолчанию 15.

**С версии:** 1.800 · **Где работает:** у всех (запись — только у хозяина)

- Отрицательное значение считается как 0.

#### `SeeThroughWallsOutline`

```ts
readonly SeeThroughWallsOutline: IApiProp<boolean>  // пишите .Value
```

Контур бойцов сквозь стены. По умолчанию `true`.

**С версии:** 1.800 · **Где работает:** у всех (запись — только у хозяина)

- `false` — только стрелки и подписи.

#### `SeeThroughWallsArrows`

```ts
readonly SeeThroughWallsArrows: IApiProp<boolean>  // пишите .Value
```

Стрелка, оружие и ник над бойцами сквозь стены. По умолчанию `true`.

**С версии:** 1.800 · **Где работает:** у всех (запись — только у хозяина)

- `false` — только контур.

### Перечисления

Объявлены в [`IContextedPropertiesService.cs`](../../Api/RoomServer/Services/DefaultPropertiesContexted/IContextedPropertiesService.cs). В режиме пишите в `.Value` число из таблицы у свойства.

#### `SkinTypes`

```ts
enum SkinTypes { Default = 0, Zombie = 1, Prizoner = 2 }
```

Типы скинов — значения свойства [`SkinType`](#skintype): стандартный скин, зомби, заключённый.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `InventoryTypes`

```ts
enum InventoryTypes { Default = 0, Zombie = 1 }
```

Типы инвентаря — значения свойства [`InventoryType`](#inventorytype): стандартный инвентарь, зомби.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `BuildSpeedTypes`

```ts
enum BuildSpeedTypes { Default = 1, X2 = 2, X3 = 3 }
```

Скорость строительства — значения свойства [`BuildSpeed`](#buildspeed): по умолчанию, ×2, ×3. Значения `0` нет.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `SeeThroughWallsTypes`

```ts
enum SeeThroughWallsTypes { Allies = 0, AlliesAndEnemies = 1, Nobody = 2 }
```

Кого игрок видит сквозь стены — значения свойства [`SeeThroughWalls`](#seethroughwalls): только союзников, союзников и всех остальных, никого.

**С версии:** 1.800 · **Где работает:** у всех

## Внутренняя служба `IPropertiesContextedService`

Служба движка, на которой построены контекстные свойства. У неё нет `ScriptObject`: в `pixel_combats/room` её нет, и из режима к ней не обратиться. Члены описаны для полноты; в режиме пользуйтесь `contextedProperties` и [`IApiProp`](properties.md#свойство-с-наследованием-iapiprop).

### Методы

#### `GetProperty(name)`

```ts
GetProperty(name: string): IContextedProperty
GetProperty(name: string, team: ITeamApi): ITeamContextedProperty
GetProperty(name: string, player: IPlayerApi): IPlayerContextedProperty
```

Свойство по имени в контексте комнаты, команды или игрока.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя свойства |
| `team` | `ITeamApi` | команда (второй вариант) |
| `player` | `IPlayerApi` | игрок (третий вариант) |

**Возвращает:** `IContextedProperty` (у команды и игрока — с `Team` или `Player`).

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

## Внутреннее свойство `IContextedProperty`

То, что возвращает `GetProperty`. Из JS недоступно.

### Свойства

#### `Name`

```ts
readonly Name: string
```

Имя свойства.

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

#### `Value`

```ts
Value: any
```

Значение свойства.

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

#### `HasValue`

```ts
readonly HasValue: boolean
```

Есть ли у свойства значение на этом уровне.

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

### Методы

#### `Reset()`

```ts
Reset(): void
```

Сбрасывает значение этого уровня, если оно есть.

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

#### `ResetUp()`

```ts
ResetUp(): void
```

Сбрасывает значение этого уровня и всех уровней выше.

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

### События

#### `OnValue`

```ts
OnValue.Add((property: IContextedProperty) => void)
```

Сменилось `Value` или `HasValue` (в том числе при сбросе).

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

## Примеры

```js
// зомби: 300 HP, скин и набор зомби; остальным 100 HP
import { contextedProperties, Teams } from 'pixel_combats/room';

const zombies = Teams.Get('Infected');
contextedProperties.GetContext().MaxHp.Value = 100;
zombies.ContextedProperties.MaxHp.Value = 300;
zombies.ContextedProperties.SkinType.Value = 1;
zombies.ContextedProperties.InventoryType.Value = 1;
```

```js
// быстрая стройка и 120 блоков у людей
import { Teams } from 'pixel_combats/room';

const humans = Teams.Get('Survivors');
humans.ContextedProperties.BuildSpeed.Value = 2;
humans.ContextedProperties.StartBlocksCount.Value = 120;
```

```js
// зомби видят людей сквозь стены через всю карту — только на клиентах 1.800+
import { Teams } from 'pixel_combats/room';

const zp = Teams.Get('Infected').ContextedProperties;
if (zp.SeeThroughWalls) {
    zp.SeeThroughWalls.Value = 1;
    zp.SeeThroughWallsDistance.Value = 1000;
}
```

```js
// один игрок-«босс»: свой максимум здоровья поверх команды
function makeBoss(player) {
    player.ContextedProperties.MaxHp.Value = 1000;
}
function unmakeBoss(player) {
    player.ContextedProperties.MaxHp.Reset(); // снова как у команды
}
```

## Подводные камни

- Порядок настройки: сначала комната, потом команды, потом отдельные игроки.
- У флагов [Inventory](inventory.md) и `RespawnTime` в [Spawns](spawns.md) запись значения, которое и так приходит сверху, может не сохраниться на нижнем уровне. Если потом поменять верхний уровень, нижний поменяется вместе с ним. Меняете комнату посреди игры — задайте переопределения команд и игроков заново.
- Проверка `if (ctx.SeeThroughWalls)` видит API хозяина комнаты. Игрок на старом клиенте новое свойство просто не знает: подсветки у него не будет, ошибки тоже.
- Смена `InventoryType` пересобирает инвентарь: патроны возвращаются к стартовым.
- Множителей скорости бега, прыжка, гравитации и урона в API нет.

## См. также

- [Properties](properties.md) — свои данные режима и тип [`IApiProp`](properties.md#свойство-с-наследованием-iapiprop)
- [Свойства и контексты](../concepts/properties-and-contexts.md) — как работает наследование
- [Совместимость](../concepts/compatibility.md) — проверка новых свойств на старых клиентах
- [Inventory](inventory.md), [Damage](damage.md), [Spawns](spawns.md), [Teams](teams.md)
- [Таблица версий](../version-table.md)
