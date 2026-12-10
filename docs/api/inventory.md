# Inventory

Какое оружие доступно игрокам, бесконечные патроны, пополнение боезапаса, выдача оружия, выбор слота, лечение и урон из скрипта.

| | |
|---|---|
| **Импорт** | `import { Inventory } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; контексты комнаты, команды и игрока |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IInventoryService`](../../Api/RoomServer/Services/Inventory/IInventoryService.cs), [`InventorySettings`](../../Api/RoomServer/Services/Inventory/InventorySettings.cs) |

## Коротко

- Настройки живут в трёх контекстах: комната `Inventory.GetContext()`, команда `team.Inventory`, игрок `player.Inventory`. Игрок берёт значение со своего уровня, если не задано — с команды, потом с комнаты.
- Флаги (`Main`, `Secondary`, `Melee`, `Explosive`, `Build` и `*Infinity`) — `IApiProp<bool>`: пишите `.Value`, сбрасывайте к значению уровня выше через `Reset()`, `IsChanged` — задано ли на этом уровне.
- **Любая смена флага заново собирает инвентарь игрока**: патроны возвращаются к стартовым, оружие, выданное через `TrySetFirstItem`, пропадает. Ставьте флаги при старте режима или между раундами.
- Методы действуют на всех игроков контекста: у комнаты — на всех, у команды — на её игроков, у игрока — на него. `Restore`, `RestoreMagazine`, `TrySetFirstItem`, `SelectSlot` применяет клиент игрока с живым аватаром: мёртвому они не доходят и потом не повторяются.
- Слоты нумеруются с 1: 1 — основное, 2 — пистолет, 3 — ближний бой, 4 — взрывчатка, 5 — блоки.

## Содержание

- [Служба `Inventory`](#служба-inventory): [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer)
- [Контекст инвентаря `IInventoryContext`](#контекст-инвентаря-iinventorycontext): [`Main`](#main) · [`Secondary`](#secondary) · [`Melee`](#melee) · [`Explosive`](#explosive) · [`Build`](#build) · [`MainInfinity`](#maininfinity) · [`SecondaryInfinity`](#secondaryinfinity) · [`ExplosiveInfinity`](#explosiveinfinity) · [`BuildInfinity`](#buildinfinity) · [`Restore()`](#restore) · [`Restore(...slots)`](#restoreslots) · [`RestoreMagazine()`](#restoremagazine) · [`RestoreMagazine(...slots)`](#restoremagazineslots) · [`TrySetFirstItem(...items)`](#trysetfirstitemitems) · [`SelectSlot(slot)`](#selectslotslot) · [`RestoreHealth(hp)`](#restorehealthhp) · [`Hurt(hp)`](#hurthp) · [`Hurt(hp, attacker)`](#hurthp-attacker)
- [Типы данных](#типы-данных): [`GetInventoryItemParams`](#getinventoryitemparams)
- [Тип `GetInventoryItemParams`](#тип-getinventoryitemparams): [`Id`](#id) · [`GetItemType`](#getitemtype) · [`AmmoCount`](#ammocount) · [`GetInventoryItemTypes`](#getinventoryitemtypes)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Inventory`

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomInventoryContext
```

Инвентарь на уровне комнаты.

**Возвращает:** контекст инвентаря комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeamApi): ITeamInventoryContext
```

Инвентарь команды. То же, что `team.Inventory`.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** контекст инвентаря команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerInventoryContext
```

Инвентарь игрока. То же, что `player.Inventory`.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** контекст инвентаря игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

## Контекст инвентаря `IInventoryContext`

Один и тот же набор членов у комнаты, команды и игрока.

### Свойства

#### `Main`

```ts
readonly Main: IApiProp<boolean>
```

Разрешает основное оружие. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

#### `Secondary`

```ts
readonly Secondary: IApiProp<boolean>
```

Разрешает пистолет. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

#### `Melee`

```ts
readonly Melee: IApiProp<boolean>
```

Разрешает оружие ближнего боя. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.
- Ближний бой бесконечен всегда, отдельного флага `*Infinity` для него нет.

#### `Explosive`

```ts
readonly Explosive: IApiProp<boolean>
```

Разрешает взрывчатку. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

#### `Build`

```ts
readonly Build: IApiProp<boolean>
```

Разрешает блоки для стройки. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

> [!NOTE]
> Нужен непустой набор блоков (служба `BuildBlocksSet`, см. [Build](build.md)), иначе блоков не будет.

#### `MainInfinity`

```ts
readonly MainInfinity: IApiProp<boolean>
```

Бесконечные патроны основного оружия. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

#### `SecondaryInfinity`

```ts
readonly SecondaryInfinity: IApiProp<boolean>
```

Бесконечные патроны пистолета. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

#### `ExplosiveInfinity`

```ts
readonly ExplosiveInfinity: IApiProp<boolean>
```

Бесконечная взрывчатка. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.

#### `BuildInfinity`

```ts
readonly BuildInfinity: IApiProp<boolean>
```

Бесконечные блоки. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Смена пересобирает инвентарь.
- Число блоков на старте — `StartBlocksCount` в [contextedProperties](contexted-properties.md).

### Методы

#### `Restore()`

```ts
Restore(): void
```

Полностью пополняет патроны всего оружия у игроков контекста.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Мёртвым не доходит.
- Пополняет до обычного максимума оружия — см. [Подводные камни](#подводные-камни).

#### `Restore(...slots)`

```ts
Restore(...slots: number[]): void
```

То же, что `Restore()`, но только для указанных слотов: `Restore(1, 2)`.

| Параметр | Тип | Что это |
|---|---|---|
| `slots` | `number[]` | номера слотов 1–5, через запятую или массивом |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Номер слота больше 5 вызывает ошибку у игрока.

#### `RestoreMagazine()`

```ts
RestoreMagazine(): void
```

Добавляет по одному магазину всему оружию.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Взрывчатке ничего не добавляет.
- Мёртвым не доходит.

#### `RestoreMagazine(...slots)`

```ts
RestoreMagazine(...slots: number[]): void
```

То же, что `RestoreMagazine()`, но только для указанных слотов.

| Параметр | Тип | Что это |
|---|---|---|
| `slots` | `number[]` | номера слотов 1–5 |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `TrySetFirstItem(...items)`

```ts
TrySetFirstItem(...items: GetInventoryItemParams[]): void
```

Выдаёт первое подходящее оружие из списка. Подходит оружие, чей слот разрешён и которое у игрока куплено или разрешено режиму в его настройках на сервере. Ничего не подошло — ничего не происходит.

| Параметр | Тип | Что это |
|---|---|---|
| `items` | `GetInventoryItemParams[]` | что выдать, по порядку предпочтения; см. [`GetInventoryItemParams`](#getinventoryitemparams) |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> На контексте **команды** выдаёт оружие всем игрокам комнаты, а не только команде. Выдавайте каждому игроку отдельно: `for (const p of team) p.Inventory.TrySetFirstItem(...)`.

- Мёртвым не доходит. Смена любого флага потом убирает выданное оружие.

#### `SelectSlot(slot)`

```ts
SelectSlot(slot: number): void
```

Берёт в руки оружие из слота. Пустой или запрещённый слот — ничего не происходит.

| Параметр | Тип | Что это |
|---|---|---|
| `slot` | `number` | номер слота 1–5 |

**С версии:** 1.742 · **Где работает:** только у хозяина

> [!WARNING]
> Есть только в новых клиентах. Проверяйте `typeof inv.SelectSlot === 'function'`. Игрок на старом клиенте вызов просто не получит, ошибки не будет.

#### `RestoreHealth(hp)`

```ts
RestoreHealth(hp: number): void
```

Лечит: прибавляет `hp` здоровья, но не выше `MaxHp`. Мёртвых не поднимает.

| Параметр | Тип | Что это |
|---|---|---|
| `hp` | `number` | сколько здоровья прибавить, больше 0 |

**С версии:** 1.800 · **Где работает:** только у хозяина

> [!WARNING]
> Есть только в новых клиентах. Проверяйте `typeof inv.RestoreHealth === 'function'`. Игрок на старом клиенте не вылечится, ошибки не будет.

#### `Hurt(hp)`

```ts
Hurt(hp: number): void
```

Наносит урон без автора, как от среды: смерть засчитывается как самоубийство.

| Параметр | Тип | Что это |
|---|---|---|
| `hp` | `number` | сколько урона нанести: больше 0; больше 1000 — урезается до 1000 |

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** только у хозяина

- Больше 1000 — урезается до 1000: урон наносится, а в журнал клиента хозяина пишется предупреждение `Hurt: урон 9999 урезан до 1000`.
- `0`, отрицательное число, `NaN` и бесконечность — урона нет, в журнал клиента пишется предупреждение (вызов не пропускается молча).
- Мёртвых и бессмертных (`Properties.Immortality`) не бьёт, учитывает `Damage.DamageIn` жертвы.
- У команды и комнаты — всем живым игрокам контекста. Урон применяет клиент самой жертвы.
- При смерти гарантированы `Damage.OnDeath` и `Damage.OnKill`. `Damage.OnDamage` и `Damage.OnHit` для этого урона не гарантированы.

> [!WARNING]
> Есть только в новых клиентах. Проверяйте `typeof inv.Hurt === 'function'`. Игрок на старом клиенте урона не получит.

#### `Hurt(hp, attacker)`

```ts
Hurt(hp: number, attacker: IPlayerApi | null): void
```

Наносит урон от имени игрока `attacker`: при смерти фраг засчитывается ему (`Damage.OnKill(attacker, victim)`, лента убийств).

| Параметр | Тип | Что это |
|---|---|---|
| `hp` | `number` | сколько урона нанести: больше 0; больше 1000 — урезается до 1000 |
| `attacker` | `IPlayerApi \| null` | от чьего имени урон; `null` — как `Hurt(hp)`, без автора |

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** только у хозяина

- Те же правила, что у [`Hurt(hp)`](#hurthp): пределы `hp`, мёртвые, бессмертие, `DamageIn`, события.
- Урон идёт мимо проверки урона по своим: автор из той же команды тоже ранит.

> [!WARNING]
> Есть только в новых клиентах. Проверяйте `typeof inv.Hurt === 'function'`. Как ведёт себя `attacker`, который вышел из комнаты до применения урона, не проверено в комнате.

## Типы данных

### Параметры выдачи

#### `GetInventoryItemParams`

```ts
{ Id: number; GetItemType?: number; AmmoCount?: number }
```

Что выдать через [`TrySetFirstItem`](#trysetfirstitemitems). Можно передать обычный объект с этими полями.

| Поле | Тип | Что это |
|---|---|---|
| [`Id`](#id) | `number` | ID оружия. |
| [`GetItemType`](#getitemtype) | `number` | Как выдать, см. ниже. По умолчанию `0`. |
| [`AmmoCount`](#ammocount) | `number` | Сколько патронов для типа `3`. |

Значения `GetItemType`:

- `0` — с полным боезапасом (по умолчанию);
- `1` — один магазин;
- `2` — без патронов;
- `3` — с числом патронов из `AmmoCount`. `0` и меньше — полный боезапас. Патроны прибавляются к имеющимся, но не больше максимума оружия.

**С версии:** ≤1.733 · **Где работает:** у всех

## Тип `GetInventoryItemParams`

Поля [`GetInventoryItemParams`](#getinventoryitemparams). Можно передать обычный объект с этими полями.

### Свойства

#### `Id`

```ts
Id: number
```

ID оружия (вещи), которое выдать.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetItemType`

```ts
GetItemType: number
```

Как выдать: `0` — с полным боезапасом, `1` — один магазин, `2` — без патронов, `3` — с числом патронов из [`AmmoCount`](#ammocount). По умолчанию `0`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `AmmoCount`

```ts
AmmoCount: number
```

Сколько патронов выдать при `GetItemType` = `3`. `0` и меньше — полный боезапас.

**С версии:** ≤1.733 · **Где работает:** у всех

- Патроны прибавляются к имеющимся, но не больше максимума оружия.

### Перечисление

#### `GetInventoryItemTypes`

```ts
enum GetInventoryItemTypes { Default = 0, OneMagazine = 1, HasNoAmmo = 2, WithAmmoCount = 3 }
```

Как выдать вещь — значения поля [`GetItemType`](#getitemtype): полным комплектом с патронами, только один магазин, без боекомплекта, с числом патронов из [`AmmoCount`](#ammocount). В режиме пишите число.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// режим «только ножи», бесконечные блоки у синих, выдача набора и аптечка
import { Inventory, Teams } from 'pixel_combats/room';

// настраиваем один раз при старте
const room = Inventory.GetContext();
room.Main.Value = false;
room.Secondary.Value = false;
room.Explosive.Value = false;
room.Build.Value = false;

// строители: бесконечные блоки только у синей команды
Teams.Get('Blue').Inventory.BuildInfinity.Value = true;

// склад: пополнить патроны и выдать оружие одному игроку
const RIFLE_ID = 4; // ID оружия из каталога игры
function giveKit(player) {
    player.Inventory.Restore();
    player.Inventory.TrySetFirstItem({ Id: RIFLE_ID, GetItemType: 1 });
    if (typeof player.Inventory.SelectSlot === 'function') player.Inventory.SelectSlot(1);
}

// аптечка
function heal(player, hp) {
    if (typeof player.Inventory.RestoreHealth === 'function') player.Inventory.RestoreHealth(hp);
}
```

## Подводные камни

- **Смена любого флага посреди боя** сбрасывает патроны и убирает оружие, выданное через `TrySetFirstItem`. Если флаг всё же нужно сменить, после него заново вызовите `TrySetFirstItem`.
- **`TrySetFirstItem` на контексте команды выдаёт оружие всем игрокам комнаты.** Выдавайте каждому игроку отдельно.
- `Restore` пополняет до обычного максимума оружия. Если у игрока боезапас больше за счёт прокачки, он может получить меньше, чем было при спавне.
- Запись флага команде или игроку, когда то же значение и так приходит с комнаты, может не сохраниться на этом уровне. Если потом поменять комнату, команда поменяется вместе с ней. Настраивайте сначала комнату, потом команды и игроков.
- Задать точное число патронов уже имеющемуся оружию нельзя. Можно только выдать оружие с `AmmoCount` или пополнить через `Restore` / `RestoreMagazine`.
- `SelectSlot` и `RestoreHealth` есть только в новых клиентах. Проверка `typeof` видит API хозяина комнаты. Игрок на старом клиенте вызов просто не получит: не переключит слот и не вылечится, ошибки не будет.
- Стартовые наборы «зомби» задаются не здесь, а через `InventoryType` в [contextedProperties](contexted-properties.md). Его смена тоже пересобирает инвентарь.

## См. также

- [contextedProperties](contexted-properties.md), [Damage](damage.md), [Players](players.md), [Teams](teams.md), [Build](build.md)
- [Таблица версий](../version-table.md), [Известные ошибки](../known-issues.md)
