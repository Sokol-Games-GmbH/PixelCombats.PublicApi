# Game

Конец матча, победители и перезапуск игры в комнате.

| | |
|---|---|
| **Импорт** | `import { Game } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IGameService.cs`](../../Api/RoomServer/Services/Game/IGameService.cs) |

## Коротко

- `Game.GameOver(...)` завершает матч и объявляет победителя: команду, игрока или лидеров по лидерборду.
- Завершить матч может только хозяин комнаты. События конца матча приходят всем игрокам.
- `GameOver` не защищён от повторного вызова: каждый вызов заново объявляет конец матча.
- `Game.RestartGame()` перезапускает игру в комнате — то же, что `NewGame.RestartGame()`.

## Содержание

- [Служба `Game`](#служба-game): [`IsGameOver`](#isgameover) · [`GameOver(winner)` — команда](#gameoverwinner--команда) · [`GameOver(winner)` — игрок](#gameoverwinner--игрок) · [`GameOver(teamsLeaderBoard)`](#gameoverteamsleaderboard) · [`GameOver(playersLeaderBoard)`](#gameoverplayersleaderboard) · [`RestartGame()`](#restartgame) · [`OnGameOver`](#ongameover) · [`OnTeamsWin`](#onteamswin) · [`OnPlayersWin`](#onplayerswin)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Game`

### Свойства

#### `IsGameOver`

```ts
readonly IsGameOver: boolean
```

`true`, если матч окончен.

**С версии:** ≤1.733 · **Где работает:** у всех

- Сбрасывается при перезапуске игры.
- Игрок, который зашёл после конца матча, сразу видит `true` — проверяйте это свойство при входе.

### Методы

#### `GameOver(winner)` — команда

```ts
GameOver(winner: ITeamApi): void
```

Завершает матч, побеждает команда.

| Параметр | Тип | Что это |
|---|---|---|
| `winner` | `ITeamApi` | команда-победитель |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `GameOver(winner)` — игрок

```ts
GameOver(winner: IPlayerApi): void
```

Завершает матч, побеждает игрок.

| Параметр | Тип | Что это |
|---|---|---|
| `winner` | `IPlayerApi` | игрок-победитель |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `GameOver(teamsLeaderBoard)`

```ts
GameOver(teamsLeaderBoard: LeaderBoardTeamItem[]): void
```

Завершает матч по лидерборду команд. Побеждают все команды с тем же `Weight`, что у первой в списке.

| Параметр | Тип | Что это |
|---|---|---|
| `teamsLeaderBoard` | `LeaderBoardTeamItem[]` | лидерборд команд по убыванию `Weight` |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Пустой список бросает исключение. Несортированный список даст неверного победителя.

#### `GameOver(playersLeaderBoard)`

```ts
GameOver(playersLeaderBoard: LeaderBoardPlayerItem[]): void
```

То же для лидерборда игроков: побеждают все игроки с тем же `Weight`, что у первого.

| Параметр | Тип | Что это |
|---|---|---|
| `playersLeaderBoard` | `LeaderBoardPlayerItem[]` | лидерборд игроков по убыванию `Weight` |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Пустой список бросает исключение. Несортированный список даст неверного победителя.

#### `RestartGame()`

```ts
RestartGame(): void
```

Перезапускает игру в комнате: всем игрокам перезагружается сцена матча. То же, что [`NewGame.RestartGame()`](new-game.md#restartgame).

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Если раньше в матче вызывался `NewGame.RestartGame(data)`, обычный перезапуск может снова применить ту же карту и список карт. Подробнее — в [NewGame](new-game.md#подводные-камни).

### События

#### `OnGameOver`

```ts
OnGameOver.Add((game: Game) => void)
```

Матч окончен. Приходит раньше `OnTeamsWin` и `OnPlayersWin`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Игрок, который зашёл после конца матча, это событие не получит. Проверяйте `Game.IsGameOver`.

#### `OnTeamsWin`

```ts
OnTeamsWin.Add((teams: ITeamApi[], game: Game) => void)
```

Матч окончен, победили команды из списка. Больше одной команды — ничья.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnPlayersWin`

```ts
OnPlayersWin.Add((players: IPlayerApi[], game: Game) => void)
```

Матч окончен, победили игроки из списка. Больше одного игрока — ничья.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Если победивший игрок уже вышел, на его месте в списке может оказаться `null` (поведение не проверено). Проверяйте элементы перед использованием.

## Примеры

```js
// конец матча по очкам команд и перезапуск через 15 секунд
import { Game, LeaderBoard, Timers } from 'pixel_combats/room';

const endTimer = Timers.GetContext().Get('End');
let gameOverCalled = false;

function endMatch() {
	if (gameOverCalled) return; // GameOver не защищён от повторов
	gameOverCalled = true;
	// в режиме с командами список не пуст; пустой список бросит исключение
	Game.GameOver(LeaderBoard.GetTeams());
	endTimer.Restart(15);
}

endTimer.OnTimer.Add(function () {
	Game.RestartGame();
});

Game.OnTeamsWin.Add(function (teams) {
	for (const team of teams) {
		// например, начислить награду команде-победителю
	}
});
```

```js
// игрок зашёл после конца матча: OnGameOver он уже не получит
import { Game } from 'pixel_combats/room';

if (Game.IsGameOver) {
	// настройте экран конца матча сразу
}
```

## Подводные камни

- Повторный `GameOver` перезаписывает результат и заново рассылает `OnGameOver` и события победы. Вызывайте его один раз. Флаг в переменной JS не переживёт смену хозяина — надёжнее фаза матча в [Properties](properties.md).
- `GameOver` с пустым лидербордом бросает исключение. Если в комнате может не оказаться ни одной команды или игрока, используйте `GameOver(winner)` с командой или игроком или оберните вызов в `try/catch`.
- Победители по лидерборду — первые элементы списка с одинаковым `Weight`. Официальные режимы передают `LeaderBoard.GetTeams()` и `LeaderBoard.GetPlayers()` как есть.
- У хозяина `OnGameOver`, `OnTeamsWin` и `OnPlayersWin` могут прийти дважды на один `GameOver` (поведение не проверено). Не начисляйте в них награды без защиты от повтора.

## См. также

- [NewGame](new-game.md) — перезапуск с выбором карты
- [NewGameVote](new-game-vote.md) — голосование за следующую карту
- [LeaderBoard](leaderboard.md)
- [Как работают таймеры](../concepts/timers.md) — фаза конца матча на главном таймере
