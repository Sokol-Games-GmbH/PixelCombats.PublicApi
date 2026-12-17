# contextedProperties

Готовые свойства бойца с наследованием «игрок → команда → комната»: максимум здоровья, скин, стартовый набор оружия, скорость стройки, блоки на старте, кого видно сквозь стены, скорость бега и высота прыжка, вид и звуки зомби. Имя объекта пишется с маленькой буквы.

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
- Не все свойства проверяют диапазоны. Значение вне списка у `InventoryType` и `BuildSpeed` вызывает ошибки у игроков. Пишите только значения из таблиц ниже.
- Свойства `SeeThroughWalls*` есть только в клиенте 1.800 и новее. Перед записью проверяйте, что свойство есть.
- Готовится (клиент после 1.802): `MoveSpeedMul`, `JumpHeightMul`, `ZombieLook`, `PumpLevel`, `ZombieSounds`, наборы зомби-классов `InventoryType` 2–5 и `SeeThroughWalls = 3`. Проверяйте `(GameMode.ClientApiLevel | 0) >= 2` — см. [`ClientApiLevel`](game-mode.md#clientapilevel).
- С 1.802 (ещё не вышла): `SeeThroughWallsEnemyArea` — чужие видны красным контуром сквозь стены только внутри зоны (радар). Проверяйте `ctx.SeeThroughWallsEnemyArea !== undefined`.

## Содержание

- [Служба `contextedProperties`](#служба-contextedproperties): [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer)
- [Контекст `IContextedPropertiesContext`](#контекст-icontextedpropertiescontext): [`MaxHp`](#maxhp) · [`SkinType`](#skintype) · [`InventoryType`](#inventorytype) · [`BuildSpeed`](#buildspeed) · [`StartBlocksCount`](#startblockscount) · [`SeeThroughWalls`](#seethroughwalls) · [`SeeThroughWallsDistance`](#seethroughwallsdistance) · [`SeeThroughWallsOutline`](#seethroughwallsoutline) · [`SeeThroughWallsArrows`](#seethroughwallsarrows) · [`SeeThroughWallsEnemyArea`](#seethroughwallsenemyarea) · [`MoveSpeedMul`](#movespeedmul) · [`JumpHeightMul`](#jumpheightmul) · [`ZombieLook`](#zombielook) · [`PumpLevel`](#pumplevel) · [`ChatMaxLength`](#chatmaxlength) · [`ZombieSounds`](#zombiesounds)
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
| `2` | `ZombieBomber` | зомби-подрывник: подрыв цепью (`Main`), бросок блока (`Secondary`), руки (`Melee`), блоки (`Build`); готовится |
| `3` | `ZombieSpitter` | зомби-плевун: бросок блока (`Secondary`), руки (`Melee`), кислотный плевок (`Explosive`, 8 зарядов), блоки (`Build`); готовится |
| `4` | `ZombieJumper` | зомби-прыгун: бросок блока (`Secondary`), руки (`Melee`), блоки (`Build`); готовится |
| `5` | `ZombieBase` | базовый зомби Infection v2: как `Zombie`, но нож бьёт раз в 0,45 с (урон 75 тот же); готовится |

**С версии:** ≤1.733 (значения 2–5 — после 1.802, готовится) · **Где работает:** у всех (запись — только у хозяина)

- Смена пересобирает инвентарь, как смена флагов [Inventory](inventory.md): патроны возвращаются к стартовым.
- Какие слоты выдаются, решают ещё флаги [Inventory](inventory.md) (`Main`, `Secondary`, `Melee`, `Explosive`, `Build`).
- Высоту прыжка прыгуна режим задаёт сам через [`JumpHeightMul`](#jumpheightmul); облик класса — через [`ZombieLook`](#zombielook).
- `Zombie` (`1`) в других режимах не меняется.

> [!WARNING]
> Другие числа вызывают ошибку у игроков. Значения 2–5 пишите, только если `(GameMode.ClientApiLevel | 0) >= 2`. Игроки со старым клиентом этих значений не знают: у клиентов 1.740–1.802 незнакомое значение вызывает ошибку при сборке инвентаря, клиент после 1.802 выдаёт обычный набор. Не давайте эти значения игрокам со старой версией — её покажет [`player.Properties.ClientVersion`](properties.md#clientversion). В комнате это не проверено.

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
| `3` | `Enemies` | только чужих (красным), своих не подсвечивать; в комнате с одной командой — всех остальных; готовится |

**С версии:** 1.800 (значение `3` — после 1.802, готовится) · **Где работает:** у всех (запись — только у хозяина)

- Союзников видно, только если в комнате не меньше двух команд. Остальные подсвечиваются красным.

> [!WARNING]
> Клиенты, которые не знают значения `3`, примут его как `Allies` (видны только свои). Пишите `3`, только если `(GameMode.ClientApiLevel | 0) >= 2`.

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

#### `SeeThroughWallsEnemyArea`

```ts
readonly SeeThroughWallsEnemyArea: IApiProp<string>  // имя зоны, пишите .Value
```

Имя [зоны](areas.md), внутри которой игрок видит чужих сквозь стены. Это свойство **смотрящего**: задайте его тем, кто должен видеть, — комнате, команде или игроку. По умолчанию `""` — выключено, всё как раньше.

**С версии:** 1.802 (ещё не вышла) · **Где работает:** у всех (запись — только у хозяина)

- Чужой — не союзник по правилу [`SeeThroughWalls`](#seethroughwalls): боец другой команды; в комнате с одной командой — все остальные.
- Боец внутри зоны, если клетка его ног, тела или головы попадает в один из ящиков зоны ([`IndexRange`](basic-types.md#indexrange): `Start` включительно, `End` — нет). Выходит, когда отошёл от ящика больше чем на 0,5 м, — на границе контур не мигает.
- Вид: только красный контур сквозь стены, на любом расстоянии внутри зоны. Стрелки, оружия и ника над головой нет. [`SeeThroughWallsDistance`](#seethroughwallsdistance), [`SeeThroughWallsOutline`](#seethroughwallsoutline) и [`SeeThroughWallsArrows`](#seethroughwallsarrows) на таких бойцов не действуют.
- Союзников свойство не меняет. Если чужой и так виден по `SeeThroughWalls` `= 1` или `= 3`, действует прежнее правило.
- `""`, `null` и имя длиннее 64 символов — выключено. Зоны с таким именем нет или в ней нет ящиков — никого не видно.
- Кто внутри, проверяет клиент смотрящего (10 раз в секунду). Пока бойцы ходят, режим ничего не пишет: свойство задаётся один раз, ящики меняются только вместе с зоной.
- Новый ящик зоны (например, построен радар) клиент 5 с показывает тонкой рамкой цветом своей команды, затем плавно гасит. Рамку видят только те, у кого это свойство указывает на эту зону (своя команда).
- Выключить показ: `Reset()` свойства или убрать ящики зоны (`Ranges.Clear()` — работает у любого хозяина комнаты, `Ranges.Remove(range)`).

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.SeeThroughWallsEnemyArea !== undefined` перед записью — проверка видит API хозяина комнаты. Нет свойства — не заменяйте его на `SeeThroughWalls = 1`: так видны все чужие на всей карте, со стрелками и никами. Лучше объясните игрокам, что функция работает в новой версии игры.

> [!NOTE]
> Игрок со старым клиентом свойство не знает: ошибки у него нет, чужих в зоне он не видит. Готовится, в комнате ещё не проверено.

#### `MoveSpeedMul`

```ts
readonly MoveSpeedMul: IApiProp<number>  // пишите .Value
```

Множитель скорости ходьбы, бега и движения в воздухе. По умолчанию 1.

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех (запись — только у хозяина)

- Клиент ограничивает итог 0,1…3; `0`, меньше нуля и бесконечность — как 1.
- Действует сразу, не ждёт возрождения. Замедление [зон](area-effects.md#slowmul) и отравления умножается поверх.
- Применяет клиент самого игрока: у игрока со старым клиентом скорость обычная.

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.MoveSpeedMul !== undefined` перед записью.

#### `JumpHeightMul`

```ts
readonly JumpHeightMul: IApiProp<number>  // пишите .Value
```

Множитель высоты прыжка: `2` — вдвое выше. По умолчанию 1.

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех (запись — только у хозяина)

- Клиент ограничивает 0,25…4; `0`, меньше нуля и бесконечность — как 1.
- Клиент подбирает силу прыжка так, чтобы высота выросла во столько раз. Точность на разных картах и при задержке не проверена в комнате.
- Действует сразу, не ждёт возрождения. Применяет клиент самого игрока.

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.JumpHeightMul !== undefined` перед записью.

#### `ZombieLook`

```ts
readonly ZombieLook: IApiProp<number>  // пишите .Value
```

Какой облик зомби показать при `SkinType = 1`.

| Значение | Что это |
|---|---|
| `0` | базовый (по умолчанию) |
| `1` | подрывник |
| `2` | плевун |
| `3` | прыгун |

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех (запись — только у хозяина)

- Это свойство того, кто выглядит; видят все игроки.
- Другие числа и `SkinType` не `1` — облик по скину игрока, как раньше.

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.ZombieLook !== undefined` перед записью. Игрок со старым клиентом видит обычного зомби.

#### `PumpLevel`

```ts
readonly PumpLevel: IApiProp<number>  // пишите .Value
```

Уровень накачки зомби.

| Значение | Что это |
|---|---|
| `0` | нет (по умолчанию) |
| `1` | слабое зелёное пиксельное свечение |
| `2` | горящие зелёные глаза и зелёные квадратики |

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех (запись — только у хозяина)

- Это свойство того, кто выглядит; видят все игроки.
- Меньше 0 — как 0, больше 2 — как 2. У мёртвого свечения нет.
- Квадратики видны, только если зомби в кадре и не дальше 25 м.

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.PumpLevel !== undefined` перед записью.

#### `ChatMaxLength`

```ts
readonly ChatMaxLength: IApiProp<number>  // пишите .Value
```

Максимальная длина сообщения, которое игрок может отправить в чат комнаты. Клиент отправителя берёт настройку игрока, затем команды, затем комнаты. Если настройка не задана, предел — 50 знаков.

**С версии:** 1.805 (номер в ветке разработки; в выпущенной сборке 1.805 свойства нет) · **Где работает:** у всех (запись — только у хозяина)

- Допустимы целые значения от 20 до 140. Меньше 20 считается как 20, больше 140 — как 140.
- В ленте над боем сообщение занимает не больше двух строк вместе с ником. Если текст не помещается, в ленте появится «…», а в окне «Чат комнаты» сообщение видно целиком.
- Пауза между отправками остаётся прежней: 3 секунды.

> [!WARNING]
> У старых клиентов свойства нет, и они по-прежнему отправляют не больше 50 знаков. Проверяйте `ctx.ChatMaxLength !== undefined` перед записью.

#### `ZombieSounds`

```ts
readonly ZombieSounds: IApiProp<boolean>  // пишите .Value
```

Звуки зомби для других игроков: хрип при беге, редкие стоны, рык при атаке. По умолчанию `false`.

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех (запись — только у хозяина)

- Переход `false` → `true` у живого игрока — вой заражения, его слышат все.
- Если включить у мёртвого, вой прозвучит при его появлении, если оно будет в течение 20 с.
- Значение, которое клиент увидел первым (например, при входе в комнату), воя не даёт.

> [!WARNING]
> У старых клиентов свойства нет. Проверяйте `ctx.ZombieSounds !== undefined` перед записью.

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
enum InventoryTypes { Default = 0, Zombie = 1, ZombieBomber = 2, ZombieSpitter = 3, ZombieJumper = 4, ZombieBase = 5 }
```

Типы инвентаря — значения свойства [`InventoryType`](#inventorytype): стандартный инвентарь, зомби и зомби-классы Infection v2.

**С версии:** ≤1.733 (значения 2–5 — после 1.802, готовится) · **Где работает:** у всех

#### `BuildSpeedTypes`

```ts
enum BuildSpeedTypes { Default = 1, X2 = 2, X3 = 3 }
```

Скорость строительства — значения свойства [`BuildSpeed`](#buildspeed): по умолчанию, ×2, ×3. Значения `0` нет.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `SeeThroughWallsTypes`

```ts
enum SeeThroughWallsTypes { Allies = 0, AlliesAndEnemies = 1, Nobody = 2, Enemies = 3 }
```

Кого игрок видит сквозь стены — значения свойства [`SeeThroughWalls`](#seethroughwalls): только союзников, союзников и всех остальных, никого, только чужих.

**С версии:** 1.800 (`Enemies` — после 1.802, готовится) · **Где работает:** у всех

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
// радар команды: чужие в «туннеле» 30×11×11 перед радаром видны красным контуром сквозь стены.
// С 1.802: только у хозяина, у которого есть SeeThroughWallsEnemyArea.
import { AreaService } from 'pixel_combats/room';
import { IndexRange } from 'pixel_combats/basic';

// x, y, z — клетка центра радара; туннель идёт вдоль +z
function radarOn(team, x, y, z) {
    const cp = team.ContextedProperties;
    if (cp.SeeThroughWallsEnemyArea === undefined) return false; // старый хозяин: объясните игрокам, не включайте SeeThroughWalls = 1
    const area = AreaService.Get('radar_' + team.Id);
    area.Ranges.Clear();
    area.Ranges.Add(new IndexRange(x - 5, Math.max(0, y - 5), z + 1, x + 6, y + 6, z + 31));
    cp.SeeThroughWallsEnemyArea.Value = 'radar_' + team.Id;
    return true;
}

function radarOff(team) {
    AreaService.Get('radar_' + team.Id).Ranges.Clear(); // работает у хозяина любой версии
    const cp = team.ContextedProperties;
    if (cp.SeeThroughWallsEnemyArea !== undefined) cp.SeeThroughWallsEnemyArea.Reset();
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

```js
// зомби-прыгун Infection v2: свой набор, облик, прыжок вдвое выше и звуки — только у хозяина с уровнем API 2+
import { GameMode } from 'pixel_combats/room';

function makeJumper(player) {
    const cp = player.ContextedProperties;
    cp.SkinType.Value = 1;
    if ((GameMode.ClientApiLevel | 0) < 2) {
        cp.InventoryType.Value = 1; // старый хозяин: обычный зомби
        return;
    }
    cp.InventoryType.Value = 4;     // ZombieJumper
    cp.ZombieLook.Value = 3;        // облик прыгуна
    cp.JumpHeightMul.Value = 2;
    cp.MoveSpeedMul.Value = 1.1;
    cp.ZombieSounds.Value = true;   // вой заражения при переходе false → true
}
```

```js
// мирный режим-строитель: разрешить сообщения до 140 знаков во всей комнате
import { contextedProperties } from 'pixel_combats/room';

const props = contextedProperties.GetContext();
if (props.ChatMaxLength !== undefined) props.ChatMaxLength.Value = 140;
```

## Подводные камни

- Порядок настройки: сначала комната, потом команды, потом отдельные игроки.
- У флагов [Inventory](inventory.md) и `RespawnTime` в [Spawns](spawns.md) запись значения, которое и так приходит сверху, может не сохраниться на нижнем уровне. Если потом поменять верхний уровень, нижний поменяется вместе с ним. Меняете комнату посреди игры — задайте переопределения команд и игроков заново.
- Проверка `if (ctx.SeeThroughWalls)` видит API хозяина комнаты. Игрок на старом клиенте новое свойство просто не знает: подсветки у него не будет, ошибки тоже.
- `SeeThroughWallsEnemyArea` хранит только имя зоны. Какие клетки «внутри», задают ящики самой зоны: поменяли ящики — поменялся показ, свойство писать заново не нужно.
- Смена `InventoryType` пересобирает инвентарь: патроны возвращаются к стартовым.
- Множители скорости и прыжка (`MoveSpeedMul`, `JumpHeightMul`) готовятся в клиенте после 1.802. Множителей гравитации и урона в API нет.
- `ClientApiLevel` и проверки `!== undefined` говорят об API хозяина. Игрок со старым клиентом новые свойства не знает: у него обычная скорость, прыжок, облик и звуки.

## См. также

- [Properties](properties.md) — свои данные режима и тип [`IApiProp`](properties.md#свойство-с-наследованием-iapiprop)
- [Свойства и контексты](../concepts/properties-and-contexts.md) — как работает наследование
- [Совместимость](../concepts/compatibility.md) — проверка новых свойств на старых клиентах
- [Inventory](inventory.md), [Damage](damage.md), [Spawns](spawns.md), [Teams](teams.md)
- [Таблица версий](../version-table.md)
