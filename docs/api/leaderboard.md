# LeaderBoard

Таблица игроков и команд: какие столбцы показывать и в каком порядке сортировать. Импорт: `import { LeaderBoard } from 'pixel_combats/room';`

## Коротко
- Столбцы таблицы — это свойства игрока. Вы задаёте список `DisplayValueHeader`, где `Value` — имя свойства игрока.
- Порядок строк задают функции веса: больше вес — выше строка. Сортировка идёт у каждого игрока на его устройстве.
- Столбцы задаёт хозяин комнаты. У остальных запись молча ничего не делает.
- Функции веса задавайте при запуске скрипта. Скрипт выполняется у всех, поэтому функция появится у каждого игрока.

## Члены
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `PlayerLeaderBoardValues` | свойство (чтение/запись) → массив `DisplayValueHeader` | Столбцы таблицы игроков по порядку. | ≤1.733 | Пишет только хозяин. Каждое присваивание отправляет весь массив по сети. |
| `TeamLeaderBoardValue` | свойство (чтение/запись) → `DisplayValueHeader` | Значение команды для таблицы. | ≤1.733 | Пишет только хозяин. В текущем клиенте мы не нашли места, где оно выводится. Поведение не проверено. |
| `PlayersWeightGetter` | функция `(player) → число` | Вес игрока для сортировки. | ≤1.733 | Задаётся через `.Set(fn)`, снимается `.Remove()`. |
| `TeamWeightGetter` | функция `(team) → число` | Вес команды для сортировки. | ≤1.733 | Задаётся через `.Set(fn)`. |
| `GetPlayers()` | метод → список `{ Player, Weight }` | Все игроки комнаты, по убыванию веса. | ≤1.733 | Официальные режимы передают список целиком в `Game.GameOver(...)`. Чтение полей `Player` и `Weight` элементов из JS не проверено — для поиска лучшего игрока надёжнее `GetPlayers(team)`. |
| `GetPlayers(team)` | метод → список игроков | Игроки команды, по убыванию веса. | ≤1.733 | |
| `GetTeams()` | метод → список `{ Team, Weight }` | Все команды, по убыванию веса. | ≤1.733 | |
| `Compare(a, b)` | метод → число | Сравнивает двух игроков по весу. | ≤1.733 | Служебный член. Не используйте в режиме. |

`DisplayValueHeader` описан в [Базовых типах](basic-types.md#displayvalueheader): `Value` — имя свойства, `DisplayName` — заголовок, `ShortDisplayName` — короткий заголовок. Таблица показывает короткий заголовок, если он задан.

## Примеры

```js
import { DisplayValueHeader } from 'pixel_combats/basic';
import { LeaderBoard } from 'pixel_combats/room';

LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort'),
	new DisplayValueHeader('Scores', 'Statistics/Scores', 'Statistics/ScoresShort')
];
LeaderBoard.TeamLeaderBoardValue = new DisplayValueHeader('Scores', 'Statistics/Scores', 'Statistics/Scores');

LeaderBoard.PlayersWeightGetter.Set(function (player) {
	const v = player.Properties.Get('Scores').Value;
	return typeof v === 'number' ? v : 0;
});
LeaderBoard.TeamWeightGetter.Set(function (team) {
	const v = team.Properties.Get('Scores').Value;
	return typeof v === 'number' ? v : 0;
});
```

Объект вместо конструктора тоже работает:

```js
LeaderBoard.PlayerLeaderBoardValues = [
	{ Value: 'Kills', DisplayName: 'Statistics/Kills', ShortDisplayName: 'Statistics/KillsShort' }
];
```

Лучший игрок команды:

```js
const list = LeaderBoard.GetPlayers(team);
const best = list.length > 0 ? list[0] : null;
```

## Подводные камни
- Функция веса должна быть быстрой. При сортировке её вызывают по два раза на каждое сравнение, у каждого игрока. Не делайте в ней циклов и запросов к другим службам.
- Функция веса должна вернуть число. Не число превращается в `0` без сообщения. `NaN`, `Infinity` и числа за пределами ±2 миллиардов дают ошибку. Держите веса в разумных пределах: сравнение вычитает один вес из другого.
- Дробный вес округляется до целого.
- Присваивайте `PlayerLeaderBoardValues` один раз при запуске. Каждое присваивание — новое сетевое сообщение, даже если массив тот же.
- Столбец показывает свойство игрока из `player.Properties`. Если свойство никто не записал, ячейка пустая.

## Связанные страницы
- [Базовые типы](basic-types.md)
- [Ui](ui.md)
- [Properties](properties.md)
- [Свойства и контексты](../concepts/properties-and-contexts.md)
