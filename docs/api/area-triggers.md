# AreaPlayerTriggerService

Триггеры игроков: события входа и выхода игроков из зон.

| | |
|---|---|
| **Импорт** | `import { AreaPlayerTriggerService } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IAreaPlayerTriggerService.cs`](../../Api/RoomServer/Services/Areas/Triggers/IAreaPlayerTriggerService.cs) (там же `IPlayerTrigger` и `IAreaTrigger`) |

## Коротко

- Триггер получают по имени: `AreaPlayerTriggerService.Get('имя')`. Зоны задают через `Area` (одна зона) и/или `Tags` (все зоны с тэгами) — работают оба сразу.
- **Вход ловится только при пересечении границы.** Кто уже стоит внутри при включении зоны или возродился в ней, `OnEnter` не получит. Подробно и с рецептом обхода — [Зоны и триггеры](../concepts/areas-and-triggers.md).
- `Enable = false` очищает список игроков **без** `OnExit`.
- Настройки (`Area`, `Tags`, `Enable`) меняет только хозяин комнаты. События приходят у всех игроков, но логику режима (очки, награды) ведите у хозяина — записи в свойства у остальных всё равно не действуют.

## Содержание

- [Служба `AreaPlayerTriggerService`](#служба-areaplayertriggerservice): [`All`](#all) · [`Get(name)`](#getname) · [`GetEnumerator()`](#getenumerator) · [`OnTrigger`](#ontrigger)
- [Триггер `IPlayerTrigger`](#триггер-iplayertrigger): [`Name`](#name) · [`Area`](#area) · [`Tags`](#tags) · [`Enable`](#enable) · [`Count`](#count) · [`GetAreas()`](#getareas) · [`Contains(player)`](#containsplayer) · [`GetPlayers()`](#getplayers) · [`OnEnter`](#onenter) · [`OnExit`](#onexit) · [`OnData`](#ondata) · [`OnArea`](#onarea)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `AreaPlayerTriggerService`

### Свойства

#### `All`

```ts
readonly All: IPlayerTrigger[]
```

Все триггеры.

**С версии:** ≤1.733 · **Где работает:** у всех

- Новый массив на каждый вызов.

### Методы

#### `Get(name)`

```ts
Get(name: string): IPlayerTrigger
```

Триггер по имени.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя триггера |

**Возвращает:** `IPlayerTrigger` — триггер с этим именем.

**С версии:** ≤1.733 · **Где работает:** у всех

- Если такого нет, создаёт его и вызывает `OnTrigger`.

#### `GetEnumerator()`

```ts
GetEnumerator(): IEnumerator<IPlayerTrigger>  // MoveNext() / Current
```

Перебор триггеров.

**Возвращает:** перечислитель `IPlayerTrigger`.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnTrigger`

```ts
OnTrigger.Add((trigger: IPlayerTrigger, service: AreaPlayerTriggerService) => void)
```

Изменился какой-либо триггер.

**С версии:** ≤1.733 · **Где работает:** у всех

## Триггер `IPlayerTrigger`

### Свойства

#### `Name`

```ts
readonly Name: string
```

Имя триггера.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Area`

```ts
Area: IArea
```

Зона триггера.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Запись только у хозяина.

#### `Tags`

```ts
Tags: string[]
```

Тэги зон триггера.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Запись только у хозяина.

> [!WARNING]
> **Каждое** присваивание массива пишет в сеть, даже с тем же содержимым.

#### `Enable`

```ts
Enable: boolean
```

Включён ли триггер.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Запись только у хозяина.
- `true` не находит тех, кто уже внутри.

> [!WARNING]
> У хозяина `false` очищает игроков без `OnExit`. У остальных список может остаться — ведите учёт у хозяина.

#### `Count`

```ts
readonly Count: number
```

Сколько игроков внутри.

**С версии:** ≤1.733 · **Где работает:** у всех

- Те же пропуски, что у `OnEnter`.

### Методы

#### `GetAreas()`

```ts
GetAreas(): IArea[]
```

Все зоны триггера (`Area` + зоны по `Tags`).

**Возвращает:** `IArea[]` — зоны триггера.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Contains(player)`

```ts
Contains(player: IPlayerApi): boolean
```

Стоит ли игрок внутри.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | проверяемый игрок |

**Возвращает:** `true`, если игрок внутри триггера.

**С версии:** ≤1.733 · **Где работает:** у всех

- Те же пропуски, что у `OnEnter`.

#### `GetPlayers()`

```ts
GetPlayers(): IPlayerApi[]
```

Копия списка игроков внутри.

**Возвращает:** `IPlayerApi[]` — копию списка.

**С версии:** ≤1.733 · **Где работает:** у всех

- Те же пропуски, что у `OnEnter`.

### События

#### `OnEnter`

```ts
OnEnter.Add((player: IPlayerApi, area: IArea, trigger: IPlayerTrigger) => void)
```

Игрок вошёл.

**С версии:** ≤1.733 · **Где работает:** у всех

- `area` — зона ящика, в который вошёл игрок.

> [!WARNING]
> Приходит только при пересечении границы.

#### `OnExit`

```ts
OnExit.Add((player: IPlayerApi, area: IArea, trigger: IPlayerTrigger) => void)
```

Игрок вышел.

**С версии:** ≤1.733 · **Где работает:** у всех

- Приходит и при смерти, исчезновении, выходе из комнаты.
- Не приходит при `Enable = false`.
- На стыке ящиков одной зоны может прийти ложно.

#### `OnData`

```ts
OnData.Add((trigger: IPlayerTrigger) => void)
```

Изменились настройки триггера.

**С версии:** ≤1.733 · **Где работает:** у всех

- У хозяина приходит дважды на одну запись.

#### `OnArea`

```ts
OnArea.Add((area: IArea, trigger: IPlayerTrigger) => void)
```

Изменилась одна из зон триггера.

**С версии:** ≤1.733 · **Где работает:** у всех

- Может прийти дважды на одно изменение.

## Примеры

```js
// триггер по тэгу: подсказка при входе и выходе
import { AreaPlayerTriggerService, Players } from 'pixel_combats/room';

const defTrigger = AreaPlayerTriggerService.Get('DefTrigger');
defTrigger.Tags = ['def'];   // присваиваем один раз, не в каждом тике
defTrigger.Enable = true;

defTrigger.OnEnter.Add(function (player, area) {
	// быстрый путь: подсказка игроку
	player.Ui.Hint.Value = 'Вы в зоне защиты';
});
defTrigger.OnExit.Add(function (player) {
	player.Ui.Hint.Reset();
});
```

```js
// не так: Tags каждый тик — лишняя запись в сеть и пересоздание коллайдеров
// timer.OnTimer.Add(function () { defTrigger.Tags = ['def']; });
```

Для «стой в зоне N секунд», складов и зон урона используйте опрос позиций хозяином — готовый код в [Зоны и триггеры](../concepts/areas-and-triggers.md#рецепт-хозяин-сам-опрашивает-позиции).

## Подводные камни

- Игрок, возродившийся внутри зоны, не попадёт в триггер, пока не выйдет за границу и не зайдёт снова.
- Включили триггер, а игроки уже стоят внутри — они не попадут в триггер. Сразу после `Enable = true` проверьте позиции сами.
- Выключение триггера не присылает `OnExit`. Если вы вели учёт в `OnExit`, обнулите его сами там же, где пишете `Enable = false`.
- Зона из нескольких соседних ящиков: при переходе из ящика в ящик может прийти `OnExit`, а следом `OnEnter` не придёт. Делайте зоны одним ящиком, где можно.
- Каждое изменение триггера или его зон пересоздаёт все коллайдеры у всех игроков. Не меняйте зоны и тэги в каждом тике.
- Повторный вход того же игрока без выхода игнорируется: двойного `OnEnter` не будет.
- Имена членов пишите точно как в заголовках: `Get`, а не `get`. Поведение имён в другом регистре не проверено.

## См. также

- [Как на самом деле работают зоны и триггеры](../concepts/areas-and-triggers.md)
- [AreaService](areas.md)
- [AreaViewService](area-view.md)
- [Игроки](players.md)
