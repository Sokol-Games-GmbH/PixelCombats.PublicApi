# События

Как подписаться на событие, в каком порядке приходят аргументы и на каких устройствах событие срабатывает.

## Коротко
- Подписка — `.Add(функция)`, отписка — `.Remove(та же функция)`.
- Порядок аргументов у разных событий разный. `Damage.OnKill` — `(killer, victim)`, а `Damage.OnKillReport` — `(victim, killer, report)`.
- Часть событий приходит только хозяину комнаты, часть — всем игрокам. Это отмечено на странице каждой службы.
- У хозяина некоторые события от свойств комнаты приходят дважды на одно изменение.
- Подписывайтесь при запуске скрипта, на верхнем уровне модуля.

## Подписка и отписка

```js
import { Damage } from 'pixel_combats/room';

function onDeath(player) {
	player.Properties.Deaths.Value += 1;
}

Damage.OnDeath.Add(onDeath);
// позже, если обработчик больше не нужен:
Damage.OnDeath.Remove(onDeath);
```

- `Remove` принимает ту же функцию, что передали в `Add`. Анонимную функцию отписать нельзя — сохраните её в переменную.
- Действительно ли `Remove` снимает обработчик, мы не проверяли. Надёжнее держать флаг и выходить из обработчика в начале: `if (!enabled) return;`.
- Один обработчик, добавленный дважды, вызовется дважды.
- Обработчики вызываются по очереди. Ошибка в одном может помешать вызвать следующие. См. [Как выполняется режим](execution-model.md#ошибки).
- Из режима пользуйтесь только `Add` и `Remove`; остальные члены событий служебные.

## Функции вместо событий
Некоторые члены — не события, а функции, которые служба вызывает сама, например `LeaderBoard.PlayersWeightGetter`. У них один обработчик:

```js
LeaderBoard.PlayersWeightGetter.Set(function (player) {
	return player.Properties.Scores.Value;
});
LeaderBoard.PlayersWeightGetter.Remove(); // снять
```

Функция должна вернуть число. Подробности — на странице [LeaderBoard](../api/leaderboard.md).

## Порядок аргументов
Смотрите порядок в таблице службы. Самая частая ошибка:

| Событие | Аргументы |
|---|---|
| `Damage.OnKill` | `(killer, victim)` |
| `Damage.OnKillReport` | `(victim, killer, report)` — жертва первая |
| `Damage.OnHit` | `(attacker, victim, hit)` |
| `Damage.OnDeath` | `(victim)` |
| `Teams.OnRequestJoinTeam` | `(player, team, teams)` |
| `Teams.OnPlayerChangeTeam` | `(player, teams)` |

```js
import { Damage } from 'pixel_combats/room';

Damage.OnKill.Add(function (killer, victim) {
	if (!killer || !victim || killer === victim) return; // самоубийство или неизвестный убийца
	killer.Properties.Kills.Value += 1;
});

Damage.OnKillReport.Add(function (victim, killer, report) {
	// здесь первым идёт жертва
	if (!victim || !killer || victim === killer) return;
});
```

Аргументы могут быть `null`: игрок уже вышел, причина смерти не игрок. Проверяйте их в начале обработчика.

## Где срабатывает событие
Скрипт выполняется у всех игроков, но события приходят по-разному.

| Вид | Примеры | Где |
|---|---|---|
| Срабатывание таймера | `timer.OnTimer`, `Timers.OnPlayerTimer`, `Timers.OnTeamTimer` | Только у хозяина |
| Запросы игроков к хозяину | `Teams.OnRequestJoinTeam` | Только у хозяина |
| Правка карты | `MapEditor.OnMapEdited` | Только у хозяина |
| Бой | `Damage.OnKill`, `OnDeath`, `OnHit`, `OnKillReport` | У всех |
| Изменение свойства, команды, игрока | `OnValue`, `Teams.OnPlayerChangeTeam`, `Players.OnPlayerConnected` | У всех |
| Таймер запущен или остановлен | `OnRestart`, `OnIsStarted` | У всех |

Главное правило: изменения игры в обработчике применятся, только если он выполнился у хозяина. Событие «у всех» у хозяина тоже срабатывает, поэтому код вида «при убийстве добавить очко» работает.

Если событие приходит всем и вы показываете что-то через `basic.Msg`, это увидит каждый игрок на своём устройстве.

## Двойные события у хозяина
Когда хозяин записывает свойство комнаты, его устройство применяет значение сразу, не дожидаясь сервера. Потом сервер присылает то же значение ещё раз. Некоторые события срабатывают на оба раза.

Так бывает, например, с:
- `OnRestart` и `OnIsStarted` у таймеров комнаты;
- событиями зон (`OnArea`, `OnData`);
- `BreackGraph.OnOptions`;
- `OnValue` у настроек служб;
- `Game.OnGameOver` и `Game.OnTeamsWin` — по нашей оценке, не проверено.

`OnValue` у `Properties` срабатывает только при настоящей смене значения, поэтому повтор не приходит.

Как жить с этим: делайте обработчики безопасными для повторного вызова. Не считайте вызовы, а сравнивайте состояние.

```js
import { Timers, Properties } from 'pixel_combats/room';

const mainTimer = Timers.GetContext().Get('Main');
const phase = Properties.GetContext().Get('Phase');
let lastSeenRestart = null;

mainTimer.OnRestart.Add(function (timer) {
	// пропускаем повтор, если фаза не изменилась
	if (lastSeenRestart === phase.Value) return;
	lastSeenRestart = phase.Value;
	// ... реакция на начало новой фазы
});
```

## Подводные камни
- Подписка внутри другого обработчика добавляет новый обработчик при каждом вызове. Подписывайтесь один раз при запуске.
- Игрок, вошедший позже, не получит события, которые были до его входа. Состояние матча читайте из свойств при запуске.
- `Teams.OnPlayerChangeTeam` срабатывает и когда игрок уходит из команды. Проверяйте `player.Team`.
- Обработчик, который пишет свойство, может вызвать событие того же свойства. Не пишите в обработчике `OnValue` то же свойство без проверки — получится цикл.

## Связанные страницы
- [Как выполняется режим](execution-model.md)
- [Свойства и контексты](properties-and-contexts.md)
- [Таймеры](timers.md)
- [Damage](../api/damage.md)
- [Teams](../api/teams.md)
