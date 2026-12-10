# Bots

Боты-люди: создать, поставить, повернуть, дать оружие, узнать о смерти.

| | |
|---|---|
| **Импорт** | `import { Bots } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает (`CreateHuman` возвращает `null`) |
| **C#-интерфейс** | [`IBotsService.cs`](../../Api/RoomServer/Services/Bots/IBotsService.cs) (там же `IBot`, `HumanBotSpawnData`, `IBotDeathData`) |

## Коротко

- Создаёт и управляет ботами только хозяин комнаты. `CreateHuman` у остальных возвращает `null`.
- Боты не считаются игроками: их нет в `Players`, они не входят в команды и в баланс.
- Ботов, которые нужны «надолго», запоминайте в `OnNewBot`, а не из результата `CreateHuman`: событие приходит у всех.
- `bot.Destroy()` **работает только у хозяина**: у остальных игроков бот остаётся. Убитые боты исчезают у всех сами примерно через 3 секунды.
- Заранее задайте `PoolSize` — тогда появление ботов не вызывает рывков.

## Содержание

- [Служба `Bots`](#служба-bots): [`Count`](#count) · [`PoolSize`](#poolsize) · [`All`](#all) · [`Alive`](#alive) · [`CreateHuman(data)`](#createhumandata) · [`Get(id)`](#getid) · [`OnNewBot`](#onnewbot) · [`OnBotDeath`](#onbotdeath) · [`OnBotRemove`](#onbotremove)
- [Данные для создания `HumanBotSpawnData`](#данные-для-создания-humanbotspawndata): [`Position`](#position) · [`Rotation`](#rotation) · [`WeaponId`](#weaponid) · [`SkinId`](#skinid) · [`LookAt`](#lookat)
- [Бот `IBot`](#бот-ibot): [`Id`](#id) · [`Position`](#position-1) · [`LookDirection`](#lookdirection) · [`Rotation`](#rotation-1) · [`WeaponId`](#weaponid-1) · [`SkinId`](#skinid-1) · [`Attack`](#attack) · [`Alive`](#alive-1) · [`LookAt(lookPoint)`](#lookatlookpoint) · [`SetPositionAndDirection(position, lookDirection)`](#setpositionanddirectionposition-lookdirection) · [`Destroy()`](#destroy--не-работает)
- [Данные смерти `IBotDeathData`](#данные-смерти-ibotdeathdata): [`Bot`](#bot) · [`Player`](#player)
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

## Примеры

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

## Подводные камни

### Как убрать бота у всех

Надёжного способа нет: `Destroy()` действует только у хозяина. Убитый бот удаляется у всех сам через ~3 секунды. Если бот должен «уйти» без смерти, перенесите его за пределы игровой зоны и выключите `Attack` — у всех игроков это сработает (обход, поведение не проверено в бою).

### Другие ловушки

- Не храните результат `CreateHuman` как единственную ссылку: у других игроков его нет, а после смены хозяина ваши переменные пропадут. Ищите ботов через `Bots.All`, `Bots.Get(id)` и `OnNewBot`.
- Обработчик `OnBotDeath` получает `IBotDeathData`. Бот — в `data.Bot`.
- Позиция бота не проверяется: бот может появиться в стене или в воздухе. Выбирайте точки сами.

## См. также

- [Players](players.md)
- [AreaService](areas.md) — зоны для точек появления ботов
- [Базовые типы](basic-types.md) — `Index`, `IndexRange`, `Vector3`, `Color`
