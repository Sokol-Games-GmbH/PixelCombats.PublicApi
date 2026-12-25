# Bots

Куклы для режима: создать, настроить готовое поведение и узнать о смерти.

| | |
|---|---|
| **Импорт** | `import { Bots } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты (`CreateHuman` у гостя возвращает `null`, `SetBehavior` вызывает ошибку) |
| **C#-интерфейс** | [`IBotsService.cs`](../../Api/RoomServer/Services/Bots/IBotsService.cs) (там же `IBot`, `HumanBotSpawnData`, `IBotDeathData`) |

## Коротко

- Создаёт и управляет ботами только хозяин комнаты. `CreateHuman` у остальных возвращает `null`.
- Боты не считаются игроками: их нет в `Players`, они не входят в команды и в баланс.
- Для появления без рывков задайте `PoolSize` заранее. Ботов, которые нужны надолго, запоминайте в `OnNewBot`, а не из результата `CreateHuman`: событие приходит у всех.
- `bot.Destroy()` **работает только у хозяина**: у остальных игроков бот остаётся. Убитые боты исчезают у всех сами примерно через 3 секунды.
- С 1.806 можно [включить готовое поведение](#как-ведут-себя-куклы): зомби, зомби с ножом, стрелок или мишень.

## Содержание

- [Служба `Bots`](#служба-bots): [`Count`](#count) · [`PoolSize`](#poolsize) · [`All`](#all) · [`Alive`](#alive) · [`CreateHuman(data)`](#createhumandata) · [`Get(id)`](#getid) · [`OnNewBot`](#onnewbot) · [`OnBotDeath`](#onbotdeath) · [`OnBotRemove`](#onbotremove) · [`MaxBehaviorBots`](#maxbehaviorbots) · [`CreateBehaviorData(behavior)`](#createbehaviordatabehavior) · [`SetBehavior(bot, data)`](#setbehaviorbot-data)
- [Данные для создания `HumanBotSpawnData`](#данные-для-создания-humanbotspawndata): [`Position`](#position) · [`Rotation`](#rotation) · [`WeaponId`](#weaponid) · [`SkinId`](#skinid) · [`LookAt`](#lookat)
- [Бот `IBot`](#бот-ibot): [`Id`](#id) · [`Position`](#position-1) · [`LookDirection`](#lookdirection) · [`Rotation`](#rotation-1) · [`WeaponId`](#weaponid-1) · [`SkinId`](#skinid-1) · [`Attack`](#attack) · [`Alive`](#alive-1) · [`LookAt(lookPoint)`](#lookatlookpoint) · [`SetPositionAndDirection(position, lookDirection)`](#setpositionanddirectionposition-lookdirection) · [`Destroy()`](#destroy--не-работает) · [`Behavior`](#behavior) · [`Health`](#health)
- [Данные смерти `IBotDeathData`](#данные-смерти-ibotdeathdata): [`Bot`](#bot) · [`Player`](#player)
- [Как ведут себя куклы](#как-ведут-себя-куклы) · [Наборы `BotBehavior`](#наборы-botbehavior) · [Движение `BotMove`](#движение-botmove) · [Настройки `BotBehaviorData`](#настройки-botbehaviordata) · [Таблица настроек](#значения-по-умолчанию-и-диапазоны)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Bots`

### Свойства

#### `Count`

```ts
readonly Count: number
```

Сколько ботов сейчас есть. Убитые считаются, пока не исчезнут.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `PoolSize`

```ts
PoolSize: number
```

Сколько ботов подготовить заранее, чтобы появление ботов не вызывало рывков.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!TIP]
> Действует у каждого игрока; верхнего предела нет — не ставьте больше, чем нужно.

#### `All`

```ts
readonly All: IBot[]
```

Все боты. Новый массив на каждый вызов — берите до цикла.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Alive`

```ts
readonly Alive: IBot[]
```

Живые боты. Новый массив на каждый вызов.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `MaxBehaviorBots`

```ts
readonly MaxBehaviorBots: number
```

Предельное число ботов с готовым поведением — 20. Погибшие занимают место до удаления. Боты без автоматического поведения в этот предел не входят.

**С версии:** 1.806 · **Где работает:** у всех

### Методы

#### `CreateHuman(data)`

```ts
CreateHuman(data: HumanBotSpawnData): IBot | null
```

Создаёт бота-человека.

| Параметр | Тип | Что это |
|---|---|---|
| `data` | [`HumanBotSpawnData`](#данные-для-создания-humanbotspawndata) или обычный объект JS | где и каким появится бот |

**Возвращает:** `IBot` у хозяина, `null` у остальных.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Лимита на число ботов и проверки места нет.

> [!WARNING]
> Не храните результат как единственную ссылку на бота: у других игроков его нет. Запоминайте ботов в `OnNewBot`.

#### `CreateBehaviorData(behavior)`

```ts
CreateBehaviorData(behavior: BotBehavior): BotBehaviorData
```

Возвращает новый объект с настройками выбранного набора. Вызов сам по себе не меняет бота.

| Параметр | Тип | Что это |
|---|---|---|
| `behavior` | [`BotBehavior`](#наборы-botbehavior) | готовый набор или `None` для выключения |

**Возвращает:** [`BotBehaviorData`](#настройки-botbehaviordata) со значениями по умолчанию.

**С версии:** 1.806 · **Где работает:** у всех

#### `SetBehavior(bot, data)`

```ts
SetBehavior(bot: IBot, data: BotBehaviorData): boolean
```

Включает или меняет поведение живого бота. `data.Behavior = BotBehavior.None` выключает поведение и освобождает место. Выбранный набор сам задаёт оружие; выключение не возвращает прежнее оружие.

| Параметр | Тип | Что это |
|---|---|---|
| `bot` | [`IBot`](#бот-ibot) | живой бот этой комнаты |
| `data` | [`BotBehaviorData`](#настройки-botbehaviordata) | настройки из `CreateBehaviorData` |

**Возвращает:** `true` при применении; `false`, если бот отсутствует, не зарегистрирован в комнате, погиб или для нового поведения нет места. У уже настроенного живого бота поведение можно менять и при заполненном лимите.

**С версии:** 1.806 · **Где работает:** только у хозяина

> [!WARNING]
> Вызывайте только при `Room.IsHost`: у гостя вызов бросает исключение. Не передавайте `null` вместо настроек. В клиентах до 1.806 проверяйте наличие методов через `typeof`.

#### `Get(id)`

```ts
Get(id: number): IBot | null
```

Бот по номеру.

| Параметр | Тип | Что это |
|---|---|---|
| `id` | `number` | номер бота (`bot.Id`) |

**Возвращает:** `IBot` или `null`, если такого бота нет.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnNewBot`

```ts
OnNewBot.Add((bot: IBot, service: Bots) => void)
```

Бот появился. Приходит у всех игроков.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnBotDeath`

```ts
OnBotDeath.Add((deathData: IBotDeathData, service: Bots) => void)
```

Бот умер.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Первый аргумент — [`IBotDeathData`](#данные-смерти-ibotdeathdata), а не сам бот. Бот — в `data.Bot`.

#### `OnBotRemove`

```ts
OnBotRemove.Add((bot: IBot, service: Bots) => void)
```

Бот удалён.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Не приходит после `bot.Destroy()`.

## Данные для создания `HumanBotSpawnData`

Аргумент `CreateHuman(data)`. Можно передать обычный объект JS с полями ниже или `new HumanBotSpawnData()` из `pixel_combats/room`. `Vector3` и `Vector2` импортируются из `pixel_combats/basic`.

### Свойства

#### `Position`

```ts
Position: Vector3
```

Где появится бот. По умолчанию не задано.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Rotation`

```ts
Rotation: Vector2
```

Поворот: x — наклон, y — разворот. По умолчанию (0, 0).

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `WeaponId`

```ts
WeaponId: number
```

Оружие, `0` — без оружия. По умолчанию `0`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `SkinId`

```ts
SkinId: number
```

Скин бота. По умолчанию `11`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `LookAt`

```ts
LookAt: Vector3 | null
// не путать с методом бота IBot.LookAt(lookPoint: Vector3): void
```

Точка, куда смотрит бот. По умолчанию не задана.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Если `LookAt` задана, `Rotation` не учитывается.

## Бот `IBot`

### Свойства

#### `Id`

```ts
readonly Id: number
```

Номер бота.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Position`

```ts
Position: Vector3
```

Позиция. Запись только у хозяина.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

#### `LookDirection`

```ts
LookDirection: Vector3
```

Направление взгляда. Запись только у хозяина.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

#### `Rotation`

```ts
Rotation: Vector2
```

Поворот. Запись только у хозяина.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

> [!WARNING]
> **Не передаётся другим игрокам** — они видят поворот по `LookDirection`. Используйте `LookAt` или `LookDirection`.

#### `WeaponId`

```ts
WeaponId: number
```

Оружие, `0` — нет. Запись только у хозяина.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

> [!WARNING]
> Каждая смена копится в истории комнаты — не меняйте часто.

#### `SkinId`

```ts
SkinId: number
```

Скин. Запись только у хозяина.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

> [!WARNING]
> Как у `WeaponId`: каждая смена копится в истории комнаты — не меняйте часто.

#### `Attack`

```ts
Attack: boolean
```

Стреляет ли бот. Запись только у хозяина.

**С версии:** ≤1.733 · **Где работает:** у всех (запись — только у хозяина)

#### `Alive`

```ts
readonly Alive: boolean
```

Жив ли бот.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Behavior`

```ts
readonly Behavior: BotBehavior
```

Текущий набор. У гостя возвращает `BotBehavior.None`, даже если бот движется и атакует.

**С версии:** 1.806 · **Где работает:** у всех

#### `Health`

```ts
readonly Health: number
```

Текущее здоровье; у погибшего бота — `0`. Для решений о здоровье и смерти ориентируйтесь на значение у хозяина.

**С версии:** 1.806 · **Где работает:** у всех

### Методы

#### `LookAt(lookPoint)`

```ts
LookAt(lookPoint: Vector3): void
```

Бот смотрит в точку.

| Параметр | Тип | Что это |
|---|---|---|
| `lookPoint` | `Vector3` | точка, куда смотреть |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `SetPositionAndDirection(position, lookDirection)`

```ts
SetPositionAndDirection(position: Vector3, lookDirection: Vector3): void
```

Позиция и взгляд за один вызов. Удобно для появления и телепорта.

| Параметр | Тип | Что это |
|---|---|---|
| `position` | `Vector3` | позиция бота |
| `lookDirection` | `Vector3` | направление взгляда |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `Destroy()` — не работает

```ts
Destroy(): void
```

Задуман, чтобы убрать бота.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!CAUTION]
> **Не работает как ожидается:** бот исчезает только у хозяина, у остальных остаётся, `OnBotRemove` не приходит, а у хозяина бот остаётся в `Bots.All` и `Count`. Не вызывайте; обход — в [«Как убрать бота у всех»](#как-убрать-бота-у-всех).

## Данные смерти `IBotDeathData`

Первый аргумент `OnBotDeath`.

### Свойства

#### `Bot`

```ts
readonly Bot: IBot
```

Умерший бот.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Player`

```ts
readonly Player: IPlayerApi | null
```

Кто убил. `null`, если убийца уже вышел.

**С версии:** ≤1.733 · **Где работает:** у всех

## Как ведут себя куклы

### Как бот замечает игрока

Зомби и стрелок с настройками по умолчанию стоят, пока не заметят живого врага. Они реагируют на видимого игрока, слышат выстрел в пределах `HearRange` даже за стеной, а попадание с уроном обращает внимание на стрелявшего. Дружественную команду можно исключить через `FriendlyTeam`.

### Движение и атака

- **Зомби** бежит прямо к цели и бьёт вблизи. **Зомби с ножом** делает то же, но быстрее и с более сильным ударом.
- **Стрелок** сближается с дальней целью, отходит от слишком близкой и стреляет очередями, пока цель видна. Если игрок скрылся, стрелок не продолжает стрелять сквозь стену; спустя примерно три секунды может пойти к месту, где заметил цель в последний раз.
- **Мишень** по умолчанию не атакует и стоит. С `BotMove.Strafe` она бегает поперёк начального взгляда, с `BotMove.Jump` — прыгает на месте. Если включить `Attack`, она стреляет как стрелок, но сохраняет выбранное движение.
- Кукла может подняться на ступеньку в одну клетку и спуститься с уступа до трёх клеток. При движении к цели она пробует шагнуть вбок у стены, но **не ищет путь** и может застрять. Ставьте кукол на открытых участках с проходимым подходом к игрокам.
- Если игрок погиб от атаки куклы, это смерть **без убийцы**: фраг игроку не засчитывается.

> [!TIP]
> Поведение рассчитывается на устройстве хозяина. При смене хозяина сохраняйте нужные настройки в свойствах комнаты; пусть новый хозяин заново применит их к живым ботам через `Bots.Get(id)` и `Bots.SetBehavior(bot, data)`. Не рассчитывайте, что настройки сами перейдут к нему.

## Наборы `BotBehavior`

В новых клиентах значения доступны как `BotBehavior` из `pixel_combats/room`. `None` не запускает автоматическое поведение.

### Значения

#### `None`

```ts
readonly None: BotBehavior // 0
```

Без автоматического поведения.

**С версии:** 1.806 · **Где работает:** у всех

#### `Zombie`

```ts
readonly Zombie: BotBehavior // 1
```

Зомби бьёт руками.

**С версии:** 1.806 · **Где работает:** у всех

#### `ZombieKnife`

```ts
readonly ZombieKnife: BotBehavior // 2
```

Зомби с ножом: быстрее, крепче и бьёт сильнее.

**С версии:** 1.806 · **Где работает:** у всех

#### `Shooter`

```ts
readonly Shooter: BotBehavior // 3
```

Стрелок с MP5.

**С версии:** 1.806 · **Где работает:** у всех

#### `Target`

```ts
readonly Target: BotBehavior // 4
```

Мишень: по умолчанию стоит и не стреляет.

**С версии:** 1.806 · **Где работает:** у всех

## Движение `BotMove`

Значения доступны как `BotMove` из `pixel_combats/room`. Движение задаётся полем `BotBehaviorData.Move`.

### Значения

#### `Auto`

```ts
readonly Auto: BotMove // 0
```

Движение по правилам набора. Мишень не перемещается по горизонтали.

**С версии:** 1.806 · **Где работает:** у всех

#### `Stand`

```ts
readonly Stand: BotMove // 1
```

Не перемещается по горизонтали.

**С версии:** 1.806 · **Где работает:** у всех

#### `Jump`

```ts
readonly Jump: BotMove // 2
```

Прыгает на месте, когда стоит на земле.

**С версии:** 1.806 · **Где работает:** у всех

#### `Strafe`

```ts
readonly Strafe: BotMove // 3
```

Бегает из стороны в сторону поперёк взгляда в момент включения поведения. У препятствия разворачивается раньше.

**С версии:** 1.806 · **Где работает:** у всех

## Настройки `BotBehaviorData`

Возьмите готовый набор через `Bots.CreateBehaviorData(behavior)`, измените нужные поля и передайте объект в `Bots.SetBehavior(bot, data)`. Настройки применяются в момент вызова; изменение объекта после вызова само по себе не меняет бота.

### Значения по умолчанию и диапазоны

| Поле | `Zombie` | `ZombieKnife` | `Shooter` | `Target` | Допустимые значения |
|---|---:|---:|---:|---:|---|
| `Health` | 100 | 200 | 100 | 100 | 1–1000 |
| `Speed`, клеток/с | 4 | 4,5 | 4 | 4 | 0,5–8 |
| `Damage` за попадание | 20 | 40 | 8 | 8 | 1–100 |
| `AttackPause`, с | 1 | 0,8 | 1 | 1 | 0,35–5 |
| `SightRange`, клеток | 20 | 20 | 30 | 30 | 0–40 |
| `HearRange`, клеток | 10 | 10 | 15 | 15 | 0–24 |
| `Difficulty` | 1 | 1 | 1 | 1 | целое 1–3 |
| `Move` | `Auto` | `Auto` | `Auto` | `Stand` | значения `BotMove` |
| `StrafeWidth`, клеток | 4 | 4 | 4 | 4 | 1–10 |
| `Attack` | `true` | `true` | `true` | `false` | `true` / `false` |
| `DealDamage` | `true` | `true` | `true` | `true` | `true` / `false` |
| `WakeOnSight`, `WakeOnNoise`, `WakeOnHit` | `true` | `true` | `true` | `true` | `true` / `false` |
| `FriendlyTeam` | `""` | `""` | `""` | `""` | до 32 символов |

`None` возвращает такие же настройки, как `Zombie`, кроме `Attack = false`; при применении этого набора остальные поля не используются. При `SetBehavior` числовые поля ограничиваются указанными пределами. Для дробных полей `NaN` и бесконечность заменяются значением набора. Неизвестное значение `Move` заменяется движением набора; неизвестное значение `Behavior` вызывает ошибку.

### Поля

#### `Behavior`

```ts
Behavior: BotBehavior
```

Выбранный набор. `BotBehavior.None` выключает поведение. Чтобы сменить набор вместе со значениями по умолчанию, вызовите `CreateBehaviorData` заново.

**С версии:** 1.806 · **Где работает:** у всех

#### `Health`

```ts
Health: number
```

Максимум здоровья. При первом включении бот начинает с полного здоровья; перенастройка не лечит и обрезает текущее здоровье до нового максимума.

**С версии:** 1.806 · **Где работает:** у всех

#### `Speed`

```ts
Speed: number
```

Скорость движения в клетках в секунду.

**С версии:** 1.806 · **Где работает:** у всех

#### `Damage`

```ts
Damage: number
```

Урон за попадание. Чтобы не наносить урон, установите `DealDamage = false`, а не `Damage = 0`.

**С версии:** 1.806 · **Где работает:** у всех

#### `AttackPause`

```ts
AttackPause: number
```

Пауза в секундах между ударами или от конца одной очереди до начала следующей.

**С версии:** 1.806 · **Где работает:** у всех

#### `SightRange`

```ts
SightRange: number
```

Дальность зрения в клетках. Стрелок не стреляет за этим пределом.

**С версии:** 1.806 · **Где работает:** у всех

#### `HearRange`

```ts
HearRange: number
```

Дальность слышимости выстрелов в клетках. Выстрел можно услышать за стеной.

**С версии:** 1.806 · **Где работает:** у всех

#### `WakeOnSight`

```ts
WakeOnSight: boolean
```

Бот выбирает видимого врага в пределах `SightRange`. Выключение не мешает ему видеть уже выбранную цель.

**С версии:** 1.806 · **Где работает:** у всех

#### `WakeOnNoise`

```ts
WakeOnNoise: boolean
```

Бот реагирует на начало стрельбы врага в пределах `HearRange`, а не на каждую пулю непрерывной очереди.

**С версии:** 1.806 · **Где работает:** у всех

#### `WakeOnHit`

```ts
WakeOnHit: boolean
```

Бот реагирует, когда попадание живого врага снимает ему здоровье.

**С версии:** 1.806 · **Где работает:** у всех

#### `Difficulty`

```ts
Difficulty: number
```

Сложность стрельбы: целое число от 1 до 3. Чем выше, тем быстрее первый выстрел после обнаружения цели и выше шанс попасть.

**С версии:** 1.806 · **Где работает:** у всех

#### `FriendlyTeam`

```ts
FriendlyTeam: string
```

ID дружественной команды (с учётом регистра), до 32 символов. Её игроков бот не выбирает целью. Пустая строка — дружественной команды нет.

**С версии:** 1.806 · **Где работает:** у всех

#### `Move`

```ts
Move: BotMove
```

Как двигается бот. Режим движения можно менять независимо от набора.

**С версии:** 1.806 · **Где работает:** у всех

#### `StrafeWidth`

```ts
StrafeWidth: number
```

Полный размах бега из стороны в сторону в клетках. Например, 6 — по 3 клетки от середины в каждую сторону.

**С версии:** 1.806 · **Где работает:** у всех

#### `Attack`

```ts
Attack: boolean
```

Разрешает боту бить или стрелять. Перемещение не выключает. Мишень с `Attack = false` не выбирает цель.

**С версии:** 1.806 · **Где работает:** у всех

#### `DealDamage`

```ts
DealDamage: boolean
```

Разрешает наносить урон. При `false` атака видна, но здоровье игрока не снимается.

**С версии:** 1.806 · **Где работает:** у всех

## Примеры

Готовые режимы с точками появления из зон карты: [тир](../../Examples/bot-range/README.md) и [волны зомби](../../Examples/zombie-waves/README.md).

```js
// пул ботов, учёт в OnNewBot, очки за убийство бота и создание бота у хозяина
import { Bots, Players } from 'pixel_combats/room';
import { Vector3 } from 'pixel_combats/basic';

Bots.PoolSize = 4;

const myBots = [];
Bots.OnNewBot.Add(function (bot) {
	myBots.push(bot.Id);
});

Bots.OnBotDeath.Add(function (data) {
	if (data.Player) {
		const kills = data.Player.Properties.Get('BotKills');
		kills.Value = (kills.Value || 0) + 1;
	}
	if (Bots.Alive.length === 0) {
		// все боты убиты — следующий этап
	}
});

function spawnBot(x, y, z) {
	const target = Players.All[0];
	const bot = Bots.CreateHuman({
		Position: new Vector3(x + 0.5, y, z + 0.5),
		LookAt: target ? target.Position : new Vector3(x, y, z + 10),
		SkinId: 11
	});
	if (bot !== null) bot.Attack = true; // null у всех, кроме хозяина
}
```

### Готовое поведение

Каждый пример — отдельный фрагмент. Передайте в функцию живую куклу из `Bots.CreateHuman(data)` или `Bots.Get(id)`. `false` означает, что поведение не применилось. Импорт всего модуля позволяет пропустить новые вызовы на старых клиентах, где нет `BotBehavior` и `BotMove`.

```js
// Зомби стоит, пока попадание не снимет ему здоровье
import * as room from 'pixel_combats/room';

function wakeOnHit(bot) {
    const { Bots, BotBehavior, Room } = room;
    if (!Room.IsHost || typeof BotBehavior === 'undefined' ||
        typeof Bots.CreateBehaviorData !== 'function' || typeof Bots.SetBehavior !== 'function') return false;
    const data = Bots.CreateBehaviorData(BotBehavior.Zombie);
    data.WakeOnSight = false;
    data.WakeOnNoise = false;
    return Bots.SetBehavior(bot, data);
}
```

```js
// Стрелок быстрее реагирует и чаще попадает
import * as room from 'pixel_combats/room';

function hardShooter(bot) {
    const { Bots, BotBehavior, Room } = room;
    if (!Room.IsHost || typeof BotBehavior === 'undefined' ||
        typeof Bots.CreateBehaviorData !== 'function' || typeof Bots.SetBehavior !== 'function') return false;
    const data = Bots.CreateBehaviorData(BotBehavior.Shooter);
    data.Difficulty = 3;
    return Bots.SetBehavior(bot, data);
}
```

```js
// Мишень бегает из стороны в сторону на открытом участке
import * as room from 'pixel_combats/room';

function movingTarget(bot) {
    const { Bots, BotBehavior, BotMove, Room } = room;
    if (!Room.IsHost || typeof BotBehavior === 'undefined' || typeof BotMove === 'undefined' ||
        typeof Bots.CreateBehaviorData !== 'function' || typeof Bots.SetBehavior !== 'function') return false;
    const data = Bots.CreateBehaviorData(BotBehavior.Target);
    data.Move = BotMove.Strafe;
    data.StrafeWidth = 6;
    return Bots.SetBehavior(bot, data);
}
```

```js
// Стрелок открывает огонь, но не ранит игроков
import * as room from 'pixel_combats/room';

function harmlessShooter(bot) {
    const { Bots, BotBehavior, Room } = room;
    if (!Room.IsHost || typeof BotBehavior === 'undefined' ||
        typeof Bots.CreateBehaviorData !== 'function' || typeof Bots.SetBehavior !== 'function') return false;
    const data = Bots.CreateBehaviorData(BotBehavior.Shooter);
    data.DealDamage = false;
    return Bots.SetBehavior(bot, data);
}
```

## Подводные камни

### Как убрать бота у всех

Надёжного способа нет: `Destroy()` действует только у хозяина. Убитый бот удаляется у всех сам через ~3 секунды. Если бот должен «уйти» без смерти, перенесите его за пределы игровой зоны и выключите `Attack`. Это обход для всех игроков, но его результат в бою не гарантируется.

### Другие ловушки

- Не храните результат `CreateHuman` как единственную ссылку: у других игроков его нет, а после смены хозяина ваши переменные пропадут. Ищите ботов через `Bots.All`, `Bots.Get(id)` и `OnNewBot`.
- Обработчик `OnBotDeath` получает `IBotDeathData`. Бот — в `data.Bot`.
- Позиция бота не проверяется: бот может появиться в стене или в воздухе. Выбирайте точки сами.

## См. также

- [Players](players.md)
- [AreaService](areas.md) — зоны для точек появления ботов
- [Базовые типы](basic-types.md) — `Index`, `IndexRange`, `Vector3`, `Color`
