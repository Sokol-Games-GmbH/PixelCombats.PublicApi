# Room

Служба `Room` закрывает комнату и выводит из неё всех игроков. На этой же странице — объект комнаты `room` (с маленькой буквы): включатель всплывающих окон и доступ к службам.

| | |
|---|---|
| **Импорт** | `import { Room, room } from 'pixel_combats/room';` |
| **Что это** | служба `Room`; объект `room` |
| **Запись** | только у хозяина комнаты; `Room.Close()` у остальных бросает исключение |
| **C#-интерфейс** | [`IRoomService.cs`](../../Api/RoomServer/Services/Room/IRoomService.cs), [`IRoomAPI.cs`](../../Api/RoomServer/IRoomAPI.cs) (объект `room`) |

## Коротко

- `Room.Close()` закрывает комнату: все игроки выходят из неё.
- `Room.IsHost` — `true` у хозяина комнаты (готовится, есть не во всех клиентах). `Room.IsMasterClient` — то же значение под старым именем: устарело, оставлено для совместимости, в новых режимах используйте `IsHost`.
- Работает, только если режим разрешил это в `client/room/permissions.json` (`"CloseRoom": true`). Подробнее — в [Permissions](permissions.md).
- Вызывайте `Room.Close()` только у хозяина комнаты: у остальных игроков вызов бросает исключение.
- Не путайте `Room` (служба) и `room` (объект комнаты со свойством `PopupsEnable`).

## Содержание

- [Служба `Room`](#служба-room): [`IsHost`](#ishost) · [`IsMasterClient`](#ismasterclient) · [`Close()`](#close)
- [Объект комнаты `room`](#объект-комнаты-room): [`PopupsEnable`](#popupsenable) · [`PopUp(text)`](#popuptext) · [`Properties`, `Players`, `Teams` и другие службы](#properties-players-teams-и-другие-службы) · [`Timers`](#timers) · [`Spawns`](#spawns) · [`Inventory`](#inventory) · [`TeamsBalancer`](#teamsbalancer) · [`Game`](#game) · [`LeaderBoard`](#leaderboard) · [`Ui`](#ui)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Room`

### Свойства

#### `IsHost`

```ts
readonly IsHost: boolean
```

`true` у хозяина комнаты, `false` у остальных игроков. Только у хозяина действуют записи в сеть и идут таймеры режима.

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех

- При смене хозяина значение меняется само: читайте его в момент решения, а не один раз при запуске.
- Удобно перед вызовами, которые у остальных бросают исключение, например `Room.Close()`.

> [!WARNING]
> В клиентах до выхода этого свойства его нет: `Room.IsHost` даёт `undefined`. Проверяйте `Room.IsHost !== undefined`; `undefined` не значит «не хозяин».

#### `IsMasterClient`

```ts
readonly IsMasterClient: boolean
```

Устарело. То же, что [`IsHost`](#ishost); оставлено для совместимости, в новых режимах используйте `IsHost`.

**С версии:** после 1.802 (готовится, ещё не в клиенте) · **Где работает:** у всех

- По коду клиента даёт то же значение, что [`IsHost`](#ishost): оба читают, хозяин ли этот клиент, и появились в одной версии клиента.
- Режимы, которые уже читают `Room.IsMasterClient`, продолжают работать; удаление имени — только отдельным решением с записью в журнале.

> [!NOTE]
> Устарело, используйте [`IsHost`](#ishost).

> [!WARNING]
> В клиентах до выхода этого свойства его нет: `Room.IsMasterClient` даёт `undefined`. Проверяйте `Room.IsMasterClient !== undefined`; `undefined` не значит «не хозяин».

### Методы

#### `Close()`

```ts
Close(): void
```

Закрывает комнату: каждый игрок выходит из неё.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Нужно разрешение `"CloseRoom": true` в `client/room/permissions.json`. Без него ошибка пишется в лог клиента, а комната не закрывается.

> [!WARNING]
> Если разрешение `CloseRoom` есть, у игроков, кроме хозяина, вызов бросает исключение и прерывает обработчик. Вызывайте `Close()` из `OnTimer` (он работает только у хозяина) или оберните в `try/catch`.

## Объект комнаты `room`

Импорт: `import { room } from 'pixel_combats/room';`.

### Свойства

#### `PopupsEnable`

```ts
PopupsEnable: boolean
```

Включает всплывающие окна в режиме. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Задаётся только при запуске скрипта, на верхнем уровне `gamemode.js`.

> [!CAUTION]
> Запись после запуска скрипта бросает исключение. Подробно — в [Всплывающие окна](popups.md#roompopupsenable).

#### `Properties`, `Players`, `Teams` и другие службы

```ts
readonly Properties: IPropertiesService
readonly Players: IPlayersService
readonly Teams: ITeamsService
readonly Timers: ITimersService
readonly Spawns: ISpawnsService
readonly Inventory: IInventoryService
readonly TeamsBalancer: ITeamsBalancerService
readonly Game: IGameService
readonly LeaderBoard: ILeaderBoardService
readonly Ui: IUiService
```

Те же службы, что и одноимённые импорты из `pixel_combats/room`: `room.Timers` — это [`Timers`](timers.md), `room.Ui` — это [`Ui`](ui.md) и так далее.

**С версии:** ≤1.733 · **Где работает:** у всех

- В новом коде импортируйте службы напрямую: `import { Timers } from 'pixel_combats/room';`. Свойства `room` оставлены для старых режимов.

#### `Timers`

```ts
readonly Timers: ITimersService
```

Служба [`Timers`](timers.md) (таймеры) — тот же объект, что `import { Timers } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Spawns`

```ts
readonly Spawns: ISpawnsService
```

Служба [`Spawns`](spawns.md) (появление игроков) — тот же объект, что `import { Spawns } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Inventory`

```ts
readonly Inventory: IInventoryService
```

Служба [`Inventory`](inventory.md) (оружие и патроны) — тот же объект, что `import { Inventory } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `TeamsBalancer`

```ts
readonly TeamsBalancer: ITeamsBalancerService
```

Служба [`TeamsBalancer`](teams-balancer.md) (автобаланс команд) — тот же объект, что `import { TeamsBalancer } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Game`

```ts
readonly Game: IGameService
```

Служба [`Game`](game.md) (конец матча) — тот же объект, что `import { Game } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `LeaderBoard`

```ts
readonly LeaderBoard: ILeaderBoardService
```

Служба [`LeaderBoard`](leaderboard.md) (таблица лидеров) — тот же объект, что `import { LeaderBoard } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Ui`

```ts
readonly Ui: IUiService
```

Служба [`Ui`](ui.md) (интерфейс игрока) — тот же объект, что `import { Ui } from 'pixel_combats/room';`.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `PopUp(text)`

```ts
PopUp(text: string): void
```

Показывает всплывающее окно всем игрокам.

| Параметр | Тип | Что это |
|---|---|---|
| `text` | `string` | текст окна или ключ локализации |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!CAUTION]
> Без `room.PopupsEnable = true` бросает исключение. Подробно — в [Всплывающие окна](popups.md#roompopuptext).

## Примеры

Разрешение в `client/room/permissions.json`:

```json
{
	"CloseRoom": true
}
```

```js
// закрыть комнату через 10 секунд после конца одиночного режима
import { Room, Game, Timers } from 'pixel_combats/room';

const closeTimer = Timers.GetContext().Get('Close');

Game.OnGameOver.Add(function () {
	closeTimer.Restart(10); // у не-хозяев вызов игнорируется
});

// OnTimer вызывается только у хозяина, поэтому Close здесь не бросит исключение
closeTimer.OnTimer.Add(function () {
	Room.Close();
});
```

## Подводные камни

- **Исключение у не-хозяина.** Остальные методы API у не-хозяина молча ничего не делают, а `Room.Close()` бросает исключение и прерывает обработчик.
- **Без разрешения ничего не происходит.** Если в `permissions.json` нет `"CloseRoom": true` или в файле ошибка, комната не закроется. Скрипт об этом не узнает — проверяйте `Permissions.Value.CloseRoom` заранее.
  Учтите: по коду клиента поле `CloseRoom` из JS может читаться как `undefined` — подробнее в [Permissions](permissions.md#closeroom).
- **Игроки выходят, а не переходят в другой матч.** Закрытие подходит для обучения и одиночных сценариев. Для обычного матча нужен перезапуск — [NewGame](new-game.md).
- **`Room` и `room` — разные объекты.** `PopupsEnable` и `PopUp` есть только у `room`; `Close()` — только у `Room`.

## См. также

- [Permissions](permissions.md)
- [Всплывающие окна](popups.md) — `room.PopupsEnable` и `room.PopUp`
- [Game](game.md)
- [NewGame](new-game.md)
