# NewGame

Перезапуск игры в комнате: тот же матч заново или новая карта и список карт.

| | |
|---|---|
| **Импорт** | `import { NewGame, NewGameData } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; `NewGameData` — тип |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`INewGameService.cs`](../../Api/RoomServer/Services/NewGame/INewGameService.cs), [`NewGameData.cs`](../../Api/RoomServer/Services/NewGame/NewGameData.cs) |

## Коротко

- `NewGame.RestartGame()` перезапускает игру: всем игрокам перезагружается сцена матча, свойства комнаты очищаются.
- `NewGame.RestartGame(data)` сначала меняет карту и (или) список карт, потом перезапускает.
- Действует только у хозяина комнаты.
- Обычно `data` берут из результата голосования — [NewGameVote](new-game-vote.md).

## Содержание

- [Служба `NewGame`](#служба-newgame): [`RestartGame()`](#restartgame) · [`RestartGame(data)`](#restartgamedata)
- [Данные новой игры `NewGameData`](#данные-новой-игры-newgamedata): [`MapId`](#mapid) · [`MapListId`](#maplistid)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `NewGame`

### Методы

#### `RestartGame()`

```ts
RestartGame(): void
```

Перезапускает игру в комнате. То же, что [`Game.RestartGame()`](game.md#restartgame).

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `RestartGame(data)`

```ts
RestartGame(data: NewGameData): void
```

Перезапускает игру с другой картой и (или) списком карт.

| Параметр | Тип | Что это |
|---|---|---|
| `data` | `NewGameData` | карта и список карт новой игры |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Если `data` равен `null`, ничего не происходит.
- Данные карты загружаются с сервера игры, поэтому перезапуск происходит не мгновенно.

> [!WARNING]
> Если сервер игры не отдал карту, перезапуск не произойдёт, а скрипт об этом не узнает. Страховка — в [подводных камнях](#подводные-камни).

## Данные новой игры `NewGameData`

Создаётся через `new NewGameData()` или приходит из [`NewGameVote.Result`](new-game-vote.md#result).

### Свойства

#### `MapId`

```ts
MapId: number
```

Id карты. `0` — оставить текущую.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `MapListId`

```ts
MapListId: number
```

Id списка карт. `0` — оставить текущий.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// перезапуск по итогам голосования
import { NewGame, NewGameVote } from 'pixel_combats/room';

NewGameVote.OnResult.Add(function (vote) {
	if (vote.Result === null) return; // большинство выбрало «пропустить»
	NewGame.RestartGame(vote.Result);
});
```

```js
// перезапуск на конкретной карте со страховочным таймером
import { NewGame, NewGameData, Timers } from 'pixel_combats/room';

const fallbackTimer = Timers.GetContext().Get('RestartFallback');
fallbackTimer.OnTimer.Add(function () {
	NewGame.RestartGame(); // карта не загрузилась — перезапуск как есть
});

const data = new NewGameData();
data.MapId = 12345; // id карты
data.MapListId = 0; // список карт оставить
NewGame.RestartGame(data);
fallbackTimer.Restart(20);
```

## Подводные камни

- Ошибка загрузки карты не видна скрипту: комната останется на экране конца матча. Обход: после `RestartGame(data)` запустите страховочный таймер на 15–30 секунд и в нём вызовите `NewGame.RestartGame()` без параметров.
- Выбор «прилипает»: карта и список карт из `RestartGame(data)` сохраняются и для следующих обычных перезапусков. Чтобы вернуться к прежнему списку, передайте его `MapListId` явно.
- При смене списка карт параметры режима пересчитываются по правилам этого списка. Подробнее — в [GameMode](game-mode.md).
- Перезапуск сбрасывает всё: свойства комнаты, таймеры и состояние скрипта начинаются заново. Не рассчитывайте перенести что-то в следующий матч через свойства комнаты.

## См. также

- [NewGameVote](new-game-vote.md) — голосование за следующую карту
- [Game](game.md) — конец матча
- [GameMode](game-mode.md) — параметры режима
